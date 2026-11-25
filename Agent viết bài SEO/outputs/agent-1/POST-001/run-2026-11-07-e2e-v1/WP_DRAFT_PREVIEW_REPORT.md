# POST-001 — WordPress Draft Preview Report

## Trạng thái

`NO_WRITE_PERFORMED — PUBLISHER_PREVIEW_NOT_AUTHORIZED`

Run này chỉ dùng GET để kiểm tra hiện trạng. Không có ủy quyền hiện hành để cập nhật Draft đã tồn tại; Writer Workflow không cho phép suy diễn quyền ghi từ kết quả GET.

## Kết quả kiểm tra chỉ đọc

| Hạng mục | Kết quả |
|---|---|
| Site đích | `https://fuwa.com.vn` |
| API root | HTTP 200 sau khi quyền mạng chính thức được cấp cho tác vụ GET |
| Tài khoản | Xác thực thành công; role `author`; không log username/password/token |
| Danh mục | `Eco Enzyme`, ID `679`, đã xác minh từ REST public |
| Tìm theo slug | Một Draft: Post ID `21115` |
| Post ID | `21115` |
| Type / status | `post` / `draft` |
| Slug | `eco-enzyme-fuwa3e-thanh-phan` |
| Category | Có ID `679` |
| Rank Math Core REST | Không expose `rank_math_focus_keyword`; chỉ thấy metadata `footnotes` |

## Hiện trạng so với bản thảo Run này

Post `21115` chưa được cập nhật. Tiêu đề hiện lưu là `Eco Enzyme FUWA3E là gì? Hiểu đúng về vỏ dứa và thành phần làm sạch`, khác với tiêu đề mới của Run. Do không có request ghi, không khẳng định nội dung WordPress khớp `DRAFT.md`.

Link chỉnh sửa Draft hiện có: <https://fuwa.com.vn/wp-admin/post.php?post=21115&action=edit>

## Cảnh báo giữ nguyên

- `REVIEW_NEAR_DUPLICATE`
- `NEEDS_FOCUS_KEYWORD_VERIFICATION`
- `IMAGE_NEEDS_REVIEW`
- `RANK_MATH_FOCUS_KEYWORD_NOT_VERIFIED`

Không tạo bài mới, không sửa Post `21115`, không tạo/sửa Media, không Publish/Schedule và không thay đổi Content Plan.
