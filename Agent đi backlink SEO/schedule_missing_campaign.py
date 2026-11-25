"""Schedule all remaining QA-passed Agent 2 packages without duplicates.

This is intentionally sequential. Each package is handed to the existing
single-instance runner, which performs the authenticated WordPress.com write,
readback verification, and workbook/allocation sync before the next package
starts. The script never uses publish mode and never prints child stdout, so
credentials cannot be copied into the batch report by accident.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


AGENT_DIR = Path(__file__).resolve().parent
DEFAULT_ALLOCATION = AGENT_DIR / "outputs" / "agent-2" / "monthly" / "202611" / "MONTHLY_ALLOCATION.json"
DEFAULT_PACKAGES = AGENT_DIR / "outputs" / "agent-2" / "monthly" / "202611" / "packages"
DEFAULT_WORKBOOK = AGENT_DIR / "Quản lý backlink" / "Quản lý backlink WP.xlsx"
DEFAULT_RUNNER = AGENT_DIR / "run_campaign_instance.py"
DEFAULT_PYTHON = Path(r"D:\Codex\Project\AI SEO Agent\Agent viết bài SEO\.venv\Scripts\python.exe")


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def _package_index(packages_root: Path) -> dict[str, Path]:
    index: dict[str, Path] = {}
    for package_path in packages_root.rglob("article_package.json"):
        payload = _load_json(package_path)
        instance_id = str(payload.get("instance_id", ""))
        if not instance_id:
            continue
        if instance_id in index:
            raise RuntimeError(f"duplicate package for instance {instance_id}")
        index[instance_id] = package_path
    return index


def _planned_instances(allocation: dict[str, Any], *, limit: int | None) -> list[dict[str, Any]]:
    rows = [
        item
        for item in allocation.get("instances", [])
        if item.get("status") == "PLANNED" and not item.get("wp_post_id")
    ]
    rows.sort(key=lambda item: (str(item.get("planned_schedule_at", "")), str(item.get("instance_id", ""))))
    return rows[:limit] if limit is not None else rows


def _parse_child_result(stdout: str) -> dict[str, Any]:
    # The runner emits one JSON object. Parse from the end to tolerate a
    # harmless interpreter warning without ever echoing the raw output.
    for line in reversed(stdout.splitlines()):
        line = line.strip()
        if not line:
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    return {}


def _verified_readback(path: Path, instance_id: str) -> dict[str, Any]:
    payload = _load_json(path)
    readbacks = payload.get("readbacks")
    if not isinstance(readbacks, list) or len(readbacks) != 1 or not isinstance(readbacks[0], dict):
        raise RuntimeError("readback file does not contain exactly one row")
    row = readbacks[0]
    if row.get("instance_id") != instance_id:
        raise RuntimeError("readback instance does not match package instance")
    if row.get("status") != "future":
        raise RuntimeError(f"readback status is not future: {row.get('status')}")
    if not row.get("post_id"):
        raise RuntimeError("readback is missing the WordPress Post ID")
    if not row.get("permalink"):
        raise RuntimeError("readback is missing the WordPress permalink")
    return row


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Schedule all remaining Agent 2 WordPress.com packages")
    parser.add_argument("--allocation", type=Path, default=DEFAULT_ALLOCATION)
    parser.add_argument("--packages", type=Path, default=DEFAULT_PACKAGES)
    parser.add_argument("--workbook", type=Path, default=DEFAULT_WORKBOOK)
    parser.add_argument("--runner", type=Path, default=DEFAULT_RUNNER)
    parser.add_argument("--python", dest="python_executable", type=Path, default=DEFAULT_PYTHON)
    parser.add_argument("--batch-size", type=int, default=25)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--timeout-seconds", type=int, default=240)
    parser.add_argument("--audit-output", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.batch_size < 1 or args.timeout_seconds < 1:
        raise SystemExit("batch-size and timeout-seconds must be positive")
    allocation_path = args.allocation.resolve()
    packages_root = args.packages.resolve()
    workbook_path = args.workbook.resolve()
    runner_path = args.runner.resolve()
    python_executable = args.python_executable.resolve()
    audit_path = (args.audit_output or allocation_path.with_name("SCHEDULE_ALL_AUDIT.json")).resolve()

    allocation = _load_json(allocation_path)
    index = _package_index(packages_root)
    planned = _planned_instances(allocation, limit=args.limit)
    audit: dict[str, Any] = {
        "campaign_id": allocation.get("campaign_id"),
        "site_id": allocation.get("site_id"),
        "site_url": allocation.get("site_url"),
        "mode": "schedule_only",
        "started_at": datetime.now().astimezone().isoformat(),
        "requested": len(planned),
        "batch_size": args.batch_size,
        "verified": [],
        "failed": [],
        "stopped_after_failure": False,
        "token_or_secret_recorded": False,
    }
    _write_json(audit_path, audit)

    for offset, item in enumerate(planned):
        instance_id = str(item.get("instance_id", ""))
        package_path = index.get(instance_id)
        if package_path is None:
            audit["failed"].append({"instance_id": instance_id, "error": "package not found"})
            audit["stopped_after_failure"] = True
            break

        readback_path = audit_path.parent / "schedule_readbacks" / f"{offset + 1:03d}.json"
        command = [
            str(python_executable),
            str(runner_path),
            "--package",
            str(package_path),
            "--mode",
            "schedule",
            "--confirm-instance",
            instance_id,
            "--workbook",
            str(workbook_path),
            "--allocation",
            str(allocation_path),
            "--readback-output",
            str(readback_path),
        ]

        try:
            completed = subprocess.run(
                command,
                cwd=str(AGENT_DIR),
                capture_output=True,
                text=True,
                timeout=args.timeout_seconds,
                check=False,
            )
        except subprocess.TimeoutExpired:
            audit["failed"].append({"instance_id": instance_id, "error": "runner timeout; stopped to avoid duplicate writes"})
            audit["stopped_after_failure"] = True
            break
        except OSError as exc:
            audit["failed"].append({"instance_id": instance_id, "error": f"runner could not start: {exc}"})
            audit["stopped_after_failure"] = True
            break

        result = _parse_child_result(completed.stdout)
        if completed.returncode != 0 or not readback_path.exists():
            error = result.get("error") or "runner failed without a verified readback"
            audit["failed"].append({"instance_id": instance_id, "error": str(error)})
            audit["stopped_after_failure"] = True
            break

        try:
            row = _verified_readback(readback_path, instance_id)
        except (OSError, UnicodeError, ValueError, TypeError, RuntimeError) as exc:
            audit["failed"].append({"instance_id": instance_id, "error": str(exc)})
            audit["stopped_after_failure"] = True
            break

        # Keep only non-sensitive readback fields in the batch audit.
        audit["verified"].append(
            {
                "instance_id": instance_id,
                "post_code": item.get("post_code"),
                "wp_post_id": row.get("post_id"),
                "permalink": row.get("permalink"),
                "scheduled_at": row.get("scheduled_at"),
                "status": row.get("status"),
            }
        )
        audit["last_completed_instance"] = instance_id
        audit["last_completed_index"] = offset + 1
        _write_json(audit_path, audit)

    audit["finished_at"] = datetime.now().astimezone().isoformat()
    audit["completed"] = len(audit["verified"])
    audit["failed_count"] = len(audit["failed"])
    audit["complete"] = bool(
        audit["requested"] == audit["completed"]
        and audit["failed_count"] == 0
        and not audit["stopped_after_failure"]
    )
    _write_json(audit_path, audit)
    print(
        json.dumps(
            {
                "requested": audit["requested"],
                "verified_future": audit["completed"],
                "failed": audit["failed_count"],
                "complete": audit["complete"],
                "audit": str(audit_path),
                "token_or_secret_recorded": False,
            },
            ensure_ascii=False,
        )
    )
    return 0 if audit["complete"] else 1


if __name__ == "__main__":
    sys.exit(main())
