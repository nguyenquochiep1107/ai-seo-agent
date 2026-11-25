# QA report — POST-001 instance 003 backlink package

- **Visible word count:** `1900` (gate `1900–2100`, PASS)
- **Structure:** 5 H2, 14 H3, 4 figures.
- **Target link:** exactly one link to the published Agent 1 target URL, anchor `eco enzyme fuwa3e`, explicit `rel="nofollow"`.
- **Internal link:** exactly one link to the verified public WordPress.com routine article.
- **Target verification:** POST-001 target is GET-verified as `publish` on Site ID `256101379`.
- **Image gate:** 4 different media IDs `2421`, `2427`, `2428`, `2432`; Featured `2421`; `IMAGE_REUSE_ROTATION` recorded, no repeated 4-image set.
- **Duplicate gate:** routine-by-material angle is independent from WP Posts 2403 and 2449.
- **Safety:** schedule runner requests `status=future`; no publish-now operation is present.
- **Result:** `QA PASS`.

## Rollback audit — 2026-11-16 10:11 +07:00

The prior PASS is invalidated. The package reused media IDs `2421`, `2427`, `2428`, and `2432` from nearby campaign packages, including non-square assets, which violates the seven-day diversity and 1:1 gates. WordPress Post `2459` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`.
