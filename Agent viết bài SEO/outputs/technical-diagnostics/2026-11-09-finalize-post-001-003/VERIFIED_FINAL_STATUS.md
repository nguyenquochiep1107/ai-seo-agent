# Xác minh trạng thái cuối — POST-001 đến POST-003

Thời điểm xác minh: 09/11/2026, sau các request Production đã được ủy quyền.

| Mã bài | Post ID | Trạng thái đã xác minh | Ngày/giờ WordPress | Category | Featured Image | URL Editor |
|---|---:|---|---|---:|---:|---|
| POST-001 | 21120 | `publish` | `2026-11-09T10:27:55` | 679 | 21121 | https://fuwa.com.vn/wp-admin/post.php?post=21120&action=edit |
| POST-002 | 21134 | `future` | `2026-11-10T09:00:00` | 681 | 21135 | https://fuwa.com.vn/wp-admin/post.php?post=21134&action=edit |
| POST-003 | 21144 | `future` | `2026-11-12T09:00:00` | 681 | 21145 | https://fuwa.com.vn/wp-admin/post.php?post=21144&action=edit |

GET readback cuối đã xác minh title, slug, category, Featured Image và nội dung có mặt cho cả ba Post.

Focus Keyword đã được Bridge readback xác minh trước chuyển trạng thái:

- POST-001: `eco enzyme fuwa3e`
- POST-002: `fuwa3e là gì`
- POST-003: `fuwa3e home care`

Lưu ý kỹ thuật: hai request Schedule đầu tiên nhận readback Draft cũ trong cửa sổ propagation của WordPress. Không có request POST retry. GET readback tiếp theo xác minh trạng thái thực tế là `future`. Scheduler đã được cập nhật để dùng tối đa 10 lần GET-only trong 18 giây sau một status transition.
