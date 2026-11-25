# WP_DUPLICATE_CHECK — POST-001 — đọc toàn văn

## Phạm vi và phương thức

Đã dùng OAuth token hiện có để GET site-specific với `context=edit`, đọc toàn văn 5 bài liên quan cao nhất trên Site ID `256101379`. Không dùng `/me/sites`, không ghi token ra log.

| ID | Status | Tiêu đề | Văn bản hiển thị | SHA-256 content |
|---:|---|---|---:|---|
| 2364 | publish | Ứng Dụng Enzyme Vỏ Dứa Trong Làm Sạch: Những Điều Cần Biết Trước Khi Chọn | 9.042 | c0356e0a833f823868fe43a904c54eb080ae28ce494ba3d9d72484033c6e6862 |
| 2361 | publish | Cách Đánh Giá Sản Phẩm Làm Sạch Ứng Dụng Eco Enzyme Trong Sinh Hoạt | 8.969 | 655fad285ae81b739e56cf071e605187cc26cbee2e0b11c2571ac157c29ba7b9 |
| 1712 | publish | Enzyme Là Gì Và Ứng Dụng Trong Đời Sống | 7.459 | 9a3652cf5ec36aadc770618c6c167123d5e2d34c9f12d579365088f9918b6a65 |
| 1441 | publish | Nước Rửa Chén Từ Vỏ Dứa: Biến Phế Phẩm Thành Giá Trị | 7.389 | 1587b671ccf90e1f561d7e594e0f0fc1751687856823d806dd6a194891ec7842 |
| 700 | publish | Cách Làm Nước Rửa Chén Từ Vỏ Dứa Thành Công Ngay Lần Đầu | 4.810 | 491b51acac89d8e8ff15b30b8d20689ca083566931fe316c948dcc8173f757b1 |

## Kết luận duplicate

Bản nháp vòng 1 bị `REVIEW_NEAR_DUPLICATE` vì lặp các chủ đề đọc nhãn, phân biệt nguyên liệu/công thức và đánh giá hiệu quả. Bản vòng 2 không dùng các luận điểm đó làm trục; chỉ cung cấp ma trận chọn theo khu vực và bốn trường thông tin thực hành. Không trùng title, slug, target URL hoặc cấu trúc chính với 5 bài đã đọc toàn văn.

**Kết luận QA duplicate:** PASS cho góc nhìn độc lập; vẫn giữ bằng chứng 5 bài đã đọc để tránh quay lại góc cũ.
