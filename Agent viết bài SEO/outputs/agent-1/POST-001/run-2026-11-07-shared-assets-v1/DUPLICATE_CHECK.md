# POST-001 — Kiểm tra trùng Focus Keyword và nội dung

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Focus Keyword trong Content Plan khác | PASS | `01_CONTENT_PLAN` và `03_KEYWORD_MAPPING` không có Mã bài Agent 1 khác được gán `eco enzyme fuwa3e`. |
| Slug dự kiến | PASS | GET xác thực `status=any&slug=eco-enzyme-fuwa3e-doc-thanh-phan` sẽ được Publisher kiểm tra lại trước POST; slug cũ `eco-enzyme-fuwa3e-thanh-phan` hiện không có ứng viên. |
| Focus Keyword Rank Math ở URL hiện có | NOT_VERIFIED | Core WordPress REST không expose `rank_math_focus_keyword`; không có Bridge đã xác minh. |
| Intent overlap | WARNING | [Eco Enzyme Là Gì?](https://fuwa.com.vn/eco-enzyme-la-gi/) và [Enzyme Vỏ Dứa Là Gì?](https://fuwa.com.vn/enzyme-vo-dua-la-gi/) cùng giải thích định nghĩa/cơ chế. |
| Near duplicate | REVIEW | Hai bài trên đều có cấu trúc về Eco-Enzyme/enzyme vỏ dứa và đánh giá sản phẩm. Bản mới khác ở khung kiểm chứng thành phần theo SKU, nhưng cần người phụ trách duyệt trước Publish. |
| Danh mục | PASS | WordPress REST public xác nhận `Eco Enzyme`, ID `679`. |

## Quyết định

Không có bằng chứng đủ điều kiện để trả `BLOCKED_DUPLICATE_FOCUS_KEYWORD`. Giữ `NEEDS_FOCUS_KEYWORD_VERIFICATION` và `REVIEW_NEAR_DUPLICATE`. Hai cờ này không tự cấm một Draft preview đã được người dùng ủy quyền, nhưng cấm trạng thái `READY_FOR_PUBLISHER` và Publish công khai.

## Internal link đã xác minh cùng category 679

1. [Enzyme Là Gì? Ứng Dụng Của Enzyme Trong Đời Sống](https://fuwa.com.vn/enzyme/) — Post ID 19724.
2. [Công dụng bất ngờ của nước rửa chén Enzyme](https://fuwa.com.vn/cong-dung-bat-ngo-cua-nuoc-rua-chen-enzyme/) — Post ID 6017.
