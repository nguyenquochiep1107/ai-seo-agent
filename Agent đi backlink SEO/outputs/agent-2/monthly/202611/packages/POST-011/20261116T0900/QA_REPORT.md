# QA report — POST-011 backlink package

- **Visible word count:** `1912` (gate `1900–2100`, PASS)
- **Structure:** 5 H2, 12 H3, 4 figures.
- **Target link:** exactly one link to the Agent 1 target URL, anchor `fuwa3e thuần chay`, explicit `rel="nofollow"`.
- **Internal link:** exactly one link to the verified public WordPress.com routine article.
- **Target verification:** POST-011 target is GET-verified as `future` on Site ID `256101379`; no public-status claim is made.
- **Image gate:** four newly uploaded JPEG media IDs `2434–2437`; Featured Image `2434`; media is not reused from POST-005 through POST-010 or WP Post 2403.
- **Duplicate gate:** independent title, slug and angle; the article distinguishes product claims from general brand statements.
- **Safety:** schedule runner requests `status=future`; no publish-now operation is present.
- **Result:** `QA PASS`, ready for schedule and readback.

## Rollback audit — 2026-11-16 10:07 +07:00

The prior PASS is invalidated. None of the four media is square 1:1; one file is also 365 KB. WordPress Post `2440` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`.
