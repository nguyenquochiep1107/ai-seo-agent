# QA report — POST-001 instance 002 backlink package

- **Visible word count:** `1941` (gate `1900–2100`, PASS)
- **Structure:** 5 H2, 15 H3, 4 figures.
- **Target link:** exactly one link to the published Agent 1 target URL, anchor `eco enzyme fuwa3e`, explicit `rel="nofollow"`.
- **Internal link:** exactly one link to the verified public WordPress.com routine article.
- **Target verification:** POST-001 target is GET-verified as `publish` on Site ID `256101379`.
- **Image gate:** four newly uploaded JPEG media IDs `2441–2444`; Featured Image `2441`; not reused in the recent Agent 2 package window.
- **Duplicate gate:** independent checklist angle from existing POST-001 backlink 2403.
- **Safety:** schedule runner requests `status=future`; no publish-now operation is present.
- **Result:** `QA PASS`, ready for schedule and readback.

## Rollback audit — 2026-11-16 10:07 +07:00

The prior PASS is invalidated. Visual inspection and dimension checks found all four media are not square 1:1 (`760×570`, `760×507`, `570×760`, `570×760`). WordPress Post `2449` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`; do not schedule until four compliant media and Featured Image are revalidated.
