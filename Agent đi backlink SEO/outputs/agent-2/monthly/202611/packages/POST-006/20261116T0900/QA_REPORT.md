# QA report — POST-006 backlink package

- **QA status:** `PASS`
- **Visible word count:** `1980` (gate `1900–2100`)
- **Angle:** So sánh chất tẩy rửa theo sáu lớp thông tin trước khi đổi sản phẩm.
- **Structure:** 4 topic H2, 8 H3, TOC anchors, CTA/internal-link paragraph and final conclusion.
- **Target link:** exactly 1; URL `https://fuwa.com.vn/fuwa3e-khac-gi/`; anchor `fuwa3e khác gì`; `rel="nofollow"`.
- **Internal link:** exactly 1 same-site link to the verified public WP.com routine article.
- **Media:** 4 figures, ALT/caption present; Featured Media ID `2411`.
- **Image diversity:** PASS; four new media IDs `2411–2414`, visually checked and distinct from the previous backlink post.
- **Target readback:** Agent 1 Post ID `21285`, status `future`, scheduled `2026-11-19T09:00:00+07:00`.
- **Duplicate gate:** exact title/slug preflight is delegated to the idempotent Publisher immediately before write.
- **Safety:** schedule only, no Publish status in body or payload; Agent 1 and `.env` unchanged.

## Rollback audit — 2026-11-16 10:07 +07:00

The prior PASS is invalidated. Two media are not 1:1 (`1536×2048`, `1600×1067`) and all four exceed the approximately 100 KB target. WordPress Post `2415` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`.
