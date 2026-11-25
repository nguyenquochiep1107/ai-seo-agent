# DUPLICATE_CHECK — POST-001

## Phạm vi đã kiểm tra

- Bài nguồn fuwa.com.vn: Post 21280, status `publish`.
- WordPress.com site ID `256101379`: GET public posts search với `eco enzyme fuwa3e` và `enzyme vỏ dứa`, trả về các bài public liên quan.
- Kiểm tra authenticated draft-read: HTTP 200, có 1 bản ghi draft đọc được; không có thao tác ghi.
- Kiểm tra authenticated site-specific Posts GET: HTTP 200, `found=456`, đọc 100 bản ghi metadata đầu tiên bằng token hiện có; token/secret không ghi ra log.

## Kết quả

Không tìm thấy bài WordPress.com có tiêu đề trùng chính xác với bản nháp này. Tuy nhiên, site đã có nhiều bài cùng vùng chủ đề, gồm “Ứng Dụng Enzyme Vỏ Dứa Trong Làm Sạch: Những Điều Cần Biết Trước Khi Chọn”, “Cách Đánh Giá Sản Phẩm Làm Sạch Ứng Dụng Eco Enzyme Trong Sinh Hoạt” và “Enzyme Là Gì Và Ứng Dụng Trong Đời Sống”.

Do chưa có corpus đầy đủ của toàn bộ 456 bài để so sánh từng đoạn, kết quả là **REVIEW_NEAR_DUPLICATE**: bản nháp được viết theo checklist đọc nhãn và giới hạn claim, nhưng cần người kiểm duyệt xác nhận không chồng lấn trước khi Publisher tạo Draft.
