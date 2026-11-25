# POST-001 — Kiểm tra trùng Focus Keyword và intent

## Kết quả

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Dòng Content Plan `POST-001` | PASS | Focus Keyword `eco enzyme fuwa3e`, danh mục `Eco Enzyme`, intent thông tin/giải thích thành phần. |
| Trùng Focus Keyword trong Content Plan | PASS | Đối chiếu `01_CONTENT_PLAN` và `03_KEYWORD_MAPPING`: không có Mã bài Agent 1 khác được phân cùng Focus Keyword. |
| Focus Keyword Rank Math trên WordPress | NOT_VERIFIED | GET xác thực được Post Draft 21115 nhưng Core REST chỉ expose `footnotes`; không expose `rank_math_focus_keyword`. Không cài Bridge, không suy đoán metadata. |
| Category trên WordPress | PASS | GET công khai xác minh `Eco Enzyme`, ID `679`, URL `https://fuwa.com.vn/eco-enzyme/`. |
| Draft theo slug/tựa đề dự kiến | PASS | GET xác thực tìm đúng một Draft ID `21115`, slug `eco-enzyme-fuwa3e-thanh-phan`, status `draft`, category `679`. Không tạo Post mới. |
| Intent overlap | WARNING | Các URL `https://fuwa.com.vn/eco-enzyme-la-gi/` và `https://fuwa.com.vn/enzyme-vo-dua-la-gi/` cùng trả lời định nghĩa/nền tảng Eco-Enzyme hoặc enzyme vỏ dứa. |
| Near-duplicate review | REVIEW | Hai URL trên có H2/H3 bao phủ định nghĩa, lên men, bromelain/cơ chế và lựa chọn sản phẩm. Bản mới chỉ khác ở góc kiểm chứng thành phần theo SKU; cần người phụ trách duyệt trước Publisher. |

## Quyết định

- Không có bằng chứng metadata đủ mạnh để đặt `BLOCKED_DUPLICATE_FOCUS_KEYWORD`.
- Bắt buộc gắn `NEEDS_FOCUS_KEYWORD_VERIFICATION` và `REVIEW_NEAR_DUPLICATE`.
- Có thể tạo bản thảo mới phục vụ kiểm thử Writer, nhưng **không được đặt `READY_FOR_PUBLISHER` hoặc cập nhật WordPress** khi hai cờ này chưa được duyệt.

## Internal link cùng danh mục đã xác minh

1. [Enzyme Là Gì? Ứng Dụng Của Enzyme Trong Đời Sống](https://fuwa.com.vn/enzyme/) — Post ID 19724, category 679.
2. [Công dụng bất ngờ của nước rửa chén Enzyme](https://fuwa.com.vn/cong-dung-bat-ngo-cua-nuoc-rua-chen-enzyme/) — Post ID 6017, category 679 (kèm category 559).

Các URL khác cùng chủ đề nhưng khác category không được dùng trong dòng `Xem thêm:` của bản thảo.
