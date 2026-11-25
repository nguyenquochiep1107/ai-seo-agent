# QA report — POST-009 backlink package

- **Visible word count:** `1900` (gate `1900–2100`, PASS)
- **Structure:** 5 H2, 10 H3, 4 figures.
- **Target link:** exactly one link to the Agent 1 target URL, anchor `trạm refill fuwa3e`, explicit `rel="nofollow"`.
- **Internal link:** exactly one link to the verified public WordPress.com routine article.
- **Target verification:** POST-009 target is GET-verified as `future` on Site ID `256101379`; no public-status claim is made.
- **Image gate:** four newly uploaded JPEG media IDs `2426–2429`; Featured Image `2426`; no media is reused from POST-005 through POST-008 or WP Post 2403.
- **Duplicate gate:** title, slug and angle are independent of the Agent 1 target and existing Agent 2 packages.
- **Safety:** schedule runner requests `status=future`; no publish-now operation is present.
- **Result:** `QA PASS`, ready for schedule and readback.

## Rollback audit — 2026-11-16 10:07 +07:00

The prior PASS is invalidated. All four media are non-square (`1200×800` or `800×1200`) and exceed the approximately 100 KB target. WordPress Post `2438` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`.
