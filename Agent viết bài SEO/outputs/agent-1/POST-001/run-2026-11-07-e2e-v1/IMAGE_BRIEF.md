# POST-001 — Image Brief

## Trạng thái

`IMAGE_NEEDS_REVIEW`

Run này không tìm được file ảnh thương hiệu đã có giấy phép trong workspace. Kết quả tìm kiếm web không được dùng làm nguồn tải ảnh vì không xác minh được quyền sử dụng/tệp gốc. Không tạo ảnh sản phẩm, logo, nhãn, chứng nhận hoặc cơ sở sản xuất giả.

## Asset cần cung cấp

| Placement | Nội dung ảnh thực cần có | Quy cách | ALT dự kiến | Caption dự kiến |
|---|---|---|---|---|
| Sau sapo | Vỏ dứa/nguyên liệu thật do thương hiệu sở hữu hoặc cấp quyền | 1:1, WebP ưu tiên, khoảng 1000×1000 px, mục tiêu ≤100 KB | Vỏ dứa làm nguyên liệu cho Eco-Enzyme FUWA3E | Ảnh nguyên liệu chỉ dùng khi Brand xác nhận quyền sử dụng. |
| H2.2 | Ảnh/quy trình Eco-Enzyme chính thức | 1:1; không tự minh họa quy trình chưa xác nhận | Hình ảnh quy trình Eco-Enzyme do FUWA3E công bố | Cần nguồn Brand và phạm vi sử dụng rõ ràng. |
| H2.3 | Nhãn thành phần SKU cụ thể, còn đọc được | 1:1; không cắt chữ trên nhãn | Nhãn thành phần của một SKU FUWA3E | Ghi đúng tên SKU, phiên bản nhãn và nguồn. |
| H2.4 | Ảnh mặt sau bao bì hoặc hướng dẫn đọc nhãn đã duyệt | 1:1 | Thông tin cần kiểm tra trên nhãn sản phẩm FUWA3E | Không suy diễn thành phần khi nhãn không hiển thị. |

## Điều kiện trước upload

Phải có tệp cục bộ hợp lệ, `source/license`, ALT, caption, placement, kích thước vuông và dung lượng được kiểm tra bằng Image Pipeline. Chưa có tài nguyên nào đạt điều kiện đó.
