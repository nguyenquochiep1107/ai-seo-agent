# QA report — POST-008 backlink package

- **Visible word count:** `2038` (gate `1900–2100`, PASS)
- **Structure:** 5 H2, 12 H3, 4 figures, readable paragraphs.
- **Target link:** exactly one link to the Agent 1 target URL, anchor `giá fuwa3e`, explicit `rel="nofollow"`.
- **Internal link:** exactly one link to the verified public WordPress.com routine article.
- **Target verification:** POST-008 target is GET-verified as `future` on Site ID `256101379`; this package does not claim the target is public.
- **Image gate:** four newly uploaded JPEG media IDs `2421–2424`; Featured Image `2421`; no media is reused from POST-005, POST-006, POST-007 or WP Post 2403.
- **Duplicate gate:** title, slug and angle are distinct from Agent 1 and the existing Agent 2 packages.
- **Safety:** schedule runner is the only write path and requests `status=future`; no publish-now operation is present.
- **Result:** `QA PASS`, ready for schedule preflight and authenticated GET readback.

## Rollback audit — 2026-11-16 10:07 +07:00

The prior PASS is invalidated. None of the four media is square 1:1, and the Featured candidate exceeds the approximately 100 KB target. WordPress Post `2425` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`.
