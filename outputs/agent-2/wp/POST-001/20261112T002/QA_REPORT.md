# QA_REPORT — POST-001 — vòng 2

## Kết luận

**Writer QA:** `READY_FOR_REVIEW`

Bản nháp vòng 1 đã bị loại khỏi Publisher vì near-duplicate. Bản vòng 2 đã đổi trục sang ma trận chọn sản phẩm theo khu vực và được kiểm tra lại trước khi tạo Draft thật.

| Check | Kết quả | Bằng chứng |
|---|---|---|
| SOURCE_PLAN | PASS | Đúng Content Plan, `POST-001`, keyword `eco enzyme fuwa3e`, intent thông tin/giải thích thành phần. |
| SOURCE_URL | PASS | GET Post 21280 trên `fuwa.com.vn`: HTTP 200, `publish`, canonical đúng. |
| DIFFERENT_ANGLE | PASS | Không giải thích lại enzyme/bromelain/lên men/công thức/kinh tế tuần hoàn; dùng ma trận khu vực–bề mặt–nhiệm vụ–hướng dẫn. |
| DUPLICATE_WP | PASS | Đã đọc toàn văn 5 bài liên quan cao nhất bằng OAuth, so sánh luận điểm; không trùng title/slug/target URL/cấu trúc chính. |
| CHAR_COUNT | PASS | 1.365 ký tự hiển thị sau NFC + collapse whitespace; 304 từ tham khảo; trong giới hạn 1.000–1.500. |
| ANCHOR | PASS | Một anchor exact `eco enzyme fuwa3e`, đúng URL đích, trong câu có ý nghĩa; `rel=nofollow`. |
| FACTS | PASS | Chỉ dùng hướng dẫn sử dụng có phạm vi; không bịa SKU, số liệu, chứng nhận, review hoặc claim sức khỏe. |
| LANGUAGE | PASS | Tiếng Việt có dấu, đoạn ngắn, 2 H2, không H1 trong body, không nhồi keyword. |
| LINK_SAFETY | PASS | Một link đích duy nhất; bài vẫn có giá trị khi bỏ link. |
| PUBLISHER_PRECHECK | PASS | OAuth đúng Site ID 256101379; chưa thấy Draft/Publish cùng title/slug/target URL; chỉ cho phép `status=draft`. |
| PUBLISHER | PASS | Đã tạo đúng một Draft thật qua API WordPress.com: Post ID `2394`, HTTP 200; GET readback HTTP 200 xác nhận `status=draft`, tiêu đề, nội dung, URL đích, anchor và `rel=nofollow`. |

## Self-correction

- Bản vòng 1: `REVIEW_NEAR_DUPLICATE`, không dùng để đăng.
- Bản vòng 2: thay toàn bộ góc, kiểm tra lại 1.365 ký tự, 1 anchor, 2 H2.

## Publish gate

`PUBLISH_ALLOWED = false`. Không có lệnh Publish trong Publisher module; Post ID `2394` đang dừng ở Draft. Không ghi `BACKLINK`/`THỜI GIAN` trước khi bài được công khai và xác minh.

## Draft readback

- Site ID: `256101379`
- Post ID: `2394`
- Draft URL: `https://fuwabiotech.wordpress.com/?p=2394`
- Edit URL: `https://wordpress.com/post/fuwabiotech.wordpress.com/2394`
- Target link count: `1`
- Content readback: `PASS`
- Evidence file: `WP_DRAFT_READBACK.json`
