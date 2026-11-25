# QA report — POST-007 backlink package

- **Visible word count:** `2097` (gate `1900–2100`, PASS)
- **Structure:** 5 H2, 10 H3, 4 figures, paragraphs readable on mobile.
- **Target link:** exactly one link to the Agent 1 target URL, anchor `mua fuwa3e ở đâu`, explicit `rel="nofollow"`.
- **Internal link:** exactly one link to the verified public WordPress.com routine article.
- **Target verification:** POST-007 target is GET-verified as `future` on Site ID `256101379`; the package does not claim that the target is public.
- **Image gate:** four newly uploaded JPEG media IDs `2416–2419`; Featured Image `2416`; no media is reused from POST-005, POST-006 or the public POST-001 backlink.
- **Duplicate gate:** new title/slug and angle are distinct from the Agent 1 target and the existing Agent 2 packages.
- **Safety:** package requests `status=future` only through the schedule runner; no publish-now operation is present.
- **Result:** `QA PASS`, ready for schedule preflight and authenticated GET readback.

## Rollback audit — 2026-11-16 10:07 +07:00

The prior PASS is invalidated. Three media are not 1:1 and three exceed the approximately 100 KB target. WordPress Post `2420` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`.
