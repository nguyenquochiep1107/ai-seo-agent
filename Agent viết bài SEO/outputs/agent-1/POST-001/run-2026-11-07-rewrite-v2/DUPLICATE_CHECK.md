# POST-001 — Kiểm tra trùng Focus Keyword và nội dung

**Thời điểm kiểm tra:** 07/11/2026, Asia/Saigon  
**Brief khóa:** `eco enzyme fuwa3e` · `Eco Enzyme` · thông tin/giải thích thành phần

| Hạng mục | Kết quả | Bằng chứng và quyết định |
|---|---|---|
| Focus Keyword trong Content Plan | PASS | `eco enzyme fuwa3e` chỉ được gán cho `POST-001` trong `01_CONTENT_PLAN` và `03_KEYWORD_MAPPING`. |
| Focus Keyword Rank Math ở URL cũ | NOT_VERIFIED | Core REST không trả metadata `rank_math_focus_keyword`; Writer không suy đoán từ title, slug hay nội dung. |
| Slug dự kiến | PASS | GET xác thực với quyền đọc, `status=any`, ngày 07/11/2026: không có Post cho `eco-enzyme-fuwa3e-doc-thanh-phan`. |
| Draft POST-001 cũ | PASS | GET tìm Post có “FUWA3E” trả lại chỉ Draft test `21109`; không còn Draft nội dung POST-001. |
| Intent overlap | WARNING | `https://fuwa.com.vn/eco-enzyme/`, `https://fuwa.com.vn/enzyme/` và `https://fuwa.com.vn/enzyme-vo-dua-la-gi/` cùng đề cập enzyme/vỏ dứa. |
| Nội dung gần trùng | REVIEW | Các URL cũ giải thích enzyme và ứng dụng. Bản này khác ở bảng đọc thành phần theo một SKU công khai, phân biệt dịch chiết lên men, enzyme, chất hoạt động bề mặt và chất bảo quản. |

## Phạm vi khác biệt bắt buộc

Bài không hứa “không hóa chất” hoặc suy diễn một công thức cho toàn bộ FUWA3E. Nội dung chỉ dùng thành phần công khai của Nước rửa chén FUWA3E làm ví dụ đọc nhãn, sau đó nhắc người đọc đối chiếu từng SKU.

## Quyết định

Không có `BLOCKED_DUPLICATE_FOCUS_KEYWORD` đã được xác minh. Writer tiếp tục tạo bản thảo, giữ `NEEDS_FOCUS_KEYWORD_VERIFICATION` và `REVIEW_NEAR_DUPLICATE` trước khi bàn giao Publisher.

## Internal Link đã xác minh cùng danh mục Eco Enzyme

1. [Enzyme Là Gì? Ứng Dụng Của Enzyme Trong Đời Sống](https://fuwa.com.vn/enzyme/) — Post ID 19724, category ID 679 đã được xác minh ở các lần Publisher trước.
2. [Công dụng bất ngờ của nước rửa chén Enzyme](https://fuwa.com.vn/cong-dung-bat-ngo-cua-nuoc-rua-chen-enzyme/) — URL cùng danh mục Eco Enzyme đã được xác minh ở các lần Publisher trước.
