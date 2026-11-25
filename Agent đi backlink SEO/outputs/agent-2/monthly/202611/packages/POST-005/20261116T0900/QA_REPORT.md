# QA report — POST-005 backlink package

- **QA status:** `PASS`
- **Visible word count:** `2058` (gate `1900–2100`)
- **Angle:** Bộ tiêu chí đọc nhãn và thử nghiệm nhỏ trước khi chọn sản phẩm cho gia đình.
- **Structure:** 4 topic H2, 8 H3, TOC anchors, CTA/internal-link paragraph and final conclusion section.
- **Target link:** exactly 1; URL `https://fuwa.com.vn/fuwa3e-co-tot-khong/`; anchor `fuwa3e có tốt không`; `rel="nofollow"`.
- **Internal link:** exactly 1 same-site link to the verified public WP.com article about routine by material.
- **Media:** 4 figures, 4 distinct media URLs, ALT and caption present; Featured Media ID `2406`.
- **Image diversity:** PASS against WP Post `2403`; the four media were uploaded as new media IDs `2406–2409` and visually checked from the approved Agent 1 assets.
- **Target readback:** Agent 1 Post ID `21284`, status `future`, scheduled `2026-11-17T09:00:00+07:00`, verified by authenticated GET.
- **Duplicate gate:** exact title/slug preflight is delegated to the idempotent Publisher immediately before the write; no matching Agent 2 post has been observed in the current package inventory.
- **Safety:** no `publish` status in payload; schedule target is explicitly `future`; no Agent 1 file or `.env` changed.

## Rollback audit — 2026-11-16 10:07 +07:00

The prior PASS is invalidated because all four 1:1 images exceed the approximately 100 KB media target (`105–180 KB`). WordPress Post `2410` was reverted from `future` to `draft` and GET-verified. Current status: `IMAGE_NEEDS_REVIEW`.
