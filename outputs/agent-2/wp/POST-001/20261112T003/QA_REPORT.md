# QA_REPORT — POST-001 — run 20261112T003

## Kết quả

| Check | Kết quả | Bằng chứng |
|---|---|---|
| SOURCE_PLAN | PASS | Giữ đúng POST-001, keyword và target URL đã xác minh. |
| DIFFERENT_ANGLE | PASS | Trục nội dung là ma trận khu vực–bề mặt–nhiệm vụ–hướng dẫn, không lặp bài giải thích enzyme/lên men. |
| WORD_COUNT | PASS | 2.059 từ hiển thị; giới hạn mới 1.900–2.100; đoạn dài nhất 99 từ. |
| STRUCTURE | PASS | TOC, 4 H2 nội dung, 8 H3, bảng, CTA trước Kết luận; Kết luận cuối 99 từ. |
| ANCHOR | PASS | Một link đích exact anchor `eco enzyme fuwa3e`, `rel=nofollow`. |
| INTERNAL_LINKS | PASS | Một internal link same-site tới Post 2124 đã Publish, cùng danh mục `Eco Enzyme`, URL canonical đã xác minh. |
| CATEGORY | PASS | Category `Eco Enzyme`, ID 21754687, khớp Content Plan Agent 1 và bài SEO gốc. |
| FACTS/LANGUAGE | PASS | Tiếng Việt có dấu, 5C, không claim sản phẩm/diệt khuẩn/chứng nhận không có nguồn. |
| LOCAL_IMAGES | PASS | Đúng 4 ảnh vuông, đã xem trực quan, ALT/Caption/nguồn/placement; xem `IMAGE_MANIFEST.md`. |
| MEDIA_UPLOAD | PASS | 4 media upload HTTP 200, Media ID 2395–2398; ALT/Caption đã gửi theo manifest. |
| FEATURED_IMAGE | PASS | H2.1 Media ID 2395 được gán qua `featured_image`; GET readback phải xác nhận `featured_image`/`post_thumbnail`. |
| PRODUCTION_UPDATE | PASS | POST cập nhật đúng Draft 2394 với `status=draft`, HTTP 200; sau đó preflight đọc lại toàn bộ điều kiện trước Publish. |
| PUBLISH | PASS | Publish đúng Post 2394 bằng payload `status=publish`, HTTP 200; không tạo bài mới, không sửa/xóa bài khác. |
| PUBLIC_READBACK | PASS | API GET HTTP 200 xác nhận status `publish`, permalink, 2.059 từ, 4 media, Featured 2395, category 21754687, 1 internal link và 1 target link; GET không xác thực permalink cũng HTTP 200. |

## Quality Gate

Local Writer QA và Production readback đều đạt sau khi bổ sung internal link, category và Featured Image. Publish đúng Post 2394 đã hoàn tất và được GET xác minh công khai.

## Production readback

- Post ID: `2394`
- Status: `publish`
- Visible word count: `2059`
- H2/H3: `5/8` (5 H2 gồm Kết luận cuối)
- Figure/media: `4/4`
- Target link count: `1`
- Internal link: Post `2124`, `https://fuwabiotech.wordpress.com/2026/09/24/khi-nao-nen-uu-tien-giai-phap-lam-sach-tu-sinh-hoc/`
- Category: `Eco Enzyme` (ID `21754687`)
- Featured media: ID `2395`
- Exact anchor count: `1`
- Nofollow count: `1`
- Readback HTTP: `200`
- Public URL: `https://fuwabiotech.wordpress.com/2026/11/12/chon-san-pham-lam-sach-theo-khu-vuc-post-001/`
- Published/modified: `2026-11-12T16:53:37+07:00`
