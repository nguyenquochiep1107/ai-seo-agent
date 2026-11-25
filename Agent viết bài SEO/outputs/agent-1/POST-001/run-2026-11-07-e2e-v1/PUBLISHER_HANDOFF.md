# POST-001 — Publisher Handoff (giữ trạng thái HOLD)

## Mapping bắt buộc

| Trường | Giá trị | Trạng thái |
|---|---|---|
| Mã bài | `POST-001` | Đã khóa từ Content Plan |
| Focus Keyword | `eco enzyme fuwa3e` | Đã khóa từ Content Plan; chưa xác minh Rank Math thực tế |
| Danh mục | `Eco Enzyme` | WordPress GET công khai xác minh ID `679` |
| Tiêu đề mới đề xuất | `Eco Enzyme FUWA3E: hiểu đúng vỏ dứa và thành phần làm sạch` | Có trong `DRAFT.md` |
| Slug | `eco-enzyme-fuwa3e-thanh-phan` | Có trong `DRAFT.md`; WordPress đã có một Draft cùng slug |
| Draft WordPress hiện có | ID `21115` | Đọc chỉ-đọc xác minh là `draft`; **không cập nhật** |

## Điều đã xác minh bằng GET, không ghi dữ liệu

- `https://fuwa.com.vn/wp-json` trả HTTP 200 khi dùng quyền mạng được phê duyệt.
- Tài khoản xác thực có role `author`; không ghi username hoặc credential vào report.
- `GET /wp-json/wp/v2/posts?context=edit&status=any&slug=eco-enzyme-fuwa3e-thanh-phan` trả đúng một Post ID `21115`.
- `GET /wp-json/wp/v2/posts/21115?context=edit` cho Post type `post`, status `draft`, slug đúng, category chứa `679`.
- Tiêu đề hiện đang lưu ở WordPress là `Eco Enzyme FUWA3E là gì? Hiểu đúng về vỏ dứa và thành phần làm sạch`; nó **không** khớp tiêu đề mới của `DRAFT.md`. Vì vậy không thể coi Post 21115 là đã cập nhật theo Run này.

## Quyết định Publisher

`HOLD — NO_WRITE_PERFORMED`

Prompt hiện tại không cấp phép ghi/cập nhật một Post Draft cụ thể. Hơn nữa, Quality Gate tổng thể chưa đạt `READY_FOR_PUBLISHER`. Không gửi `POST`, `PUT`, `PATCH` hay `DELETE`; không thay đổi Post `21115`, không tạo Post mới và không upload Media.

## Điều kiện tối thiểu trước một lần cập nhật Draft được phê duyệt riêng

1. Người dùng cấp phép rõ cập nhật **Post ID 21115** cho `POST-001` trong một lần thực thi.
2. Cung cấp môi trường Python có `requests`, `openpyxl`, `python-dotenv` để entry point Publisher thực thi được; không tự coi việc cài package là đã được cấp quyền trong Run này.
3. Chấp thuận hoặc xử lý `REVIEW_NEAR_DUPLICATE`.
4. Xác minh Rank Math bằng Bridge đã cài/cho phép và GET readback khớp Focus Keyword từ Content Plan.
5. Cung cấp ảnh cục bộ đã được cấp quyền hoặc chấp thuận bản xem trước không ảnh; mọi cờ ảnh phải giữ nguyên.
6. Trước ghi, Publisher phải GET lại Post, xác minh ID/type/status `draft`/slug/title/category và giữ Safety opt-in một lần.

Không được Publish, Schedule, thay Content Plan hoặc tạo bản nháp thứ hai theo handoff này.
