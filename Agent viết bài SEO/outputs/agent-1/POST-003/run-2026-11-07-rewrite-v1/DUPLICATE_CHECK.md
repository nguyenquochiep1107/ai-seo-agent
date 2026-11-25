# POST-003 — Kiểm tra trùng Focus Keyword và nội dung

**Thời điểm kiểm tra:** 07/11/2026, Asia/Saigon  
**Brief khóa:** `fuwa3e home care` · `Sản Phẩm Tẩy Rửa` · commercial investigation/lựa chọn giải pháp

| Hạng mục | Kết quả | Bằng chứng và quyết định |
|---|---|---|
| Focus Keyword trong Content Plan | PASS | `fuwa3e home care` chỉ được gán cho `POST-003` trong Content Plan và mapping. |
| Focus Keyword Rank Math ở URL cũ | NOT_VERIFIED | Không có readback metadata Rank Math hợp lệ cho các URL hiện hữu. |
| Slug dự kiến | PASS | GET xác thực với quyền đọc, `status=any`, ngày 07/11/2026: không có Post cho `fuwa3e-home-care`. |
| Intent overlap | WARNING | [Danh mục FUWA3E Home Care](https://fuwa.com.vn/fuwa3e-home-care/) là landing page sản phẩm cùng intent thương mại. |
| Nội dung gần trùng | REVIEW | Landing page liệt kê SKU. Bài mới khác ở khung quyết định theo nhu cầu, bảng cách đọc hướng dẫn và giới hạn khi so sánh sản phẩm. |
| Danh mục | PASS | Mapping Publisher dùng `Sản Phẩm Tẩy Rửa` → category ID 681 do quản trị viên cung cấp ngày 07/11/2026. |

## Quyết định

Không có `BLOCKED_DUPLICATE_FOCUS_KEYWORD` đã xác minh. Writer tiếp tục tạo bài nhưng không đánh dấu `READY_FOR_PUBLISHER` trước khi Focus Keyword Rank Math của URL hiện có được xác minh và cảnh báo overlap được duyệt.

## Internal Link

GET theo category ID 681 trả các bài về sự kiện/chứng nhận, không có Post cùng category đủ liên quan trực tiếp với việc chọn SKU Home Care. Bản thảo không chèn `Xem thêm:` thiếu liên quan. Các link SKU xuất hiện trong bảng là link nguồn sản phẩm chính thức theo brief, không được trình bày như internal link bài viết.
