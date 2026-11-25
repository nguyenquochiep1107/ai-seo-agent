# POST-001 — IMAGE_BRIEF

## Trạng thái

`IMAGE_NEEDS_REVIEW`

Trong dự án không có thư viện Media/asset được cấp quyền chứa ảnh vỏ dứa, nhãn thành phần hoặc sơ đồ chính thức. Không tạo URL, kích thước, dung lượng hay giấy phép giả. Cần Publisher/Brand cung cấp asset thật trước khi xuất bản.

## Brief đề xuất

| Placement | Nội dung cần có | Quy cách bắt buộc | ALT dự kiến | Caption dự kiến |
|---|---|---|---|---|
| Sau sapo | Vỏ dứa nguyên liệu thật, không chèn claim/nhãn giả | 1:1, khoảng 1000×1000 px, ưu tiên WebP ≤100 KB nếu vẫn rõ | Vỏ dứa được sử dụng làm nguyên liệu Eco-Enzyme FUWA3E | Vỏ dứa là nguyên liệu được FUWA3E giới thiệu cho quy trình Eco-Enzyme. |
| H2.1 | Ảnh quy trình lên men hoặc nguyên liệu được thương hiệu cấp quyền | 1:1; không tự vẽ quy trình sản xuất chưa được xác nhận | Nguyên liệu vỏ dứa trong quy trình lên men Eco-Enzyme | Cần dùng ảnh quy trình chính thức và ghi nguồn. |
| H2.2 | Ảnh tài liệu/quy trình chính thức của FUWA3E | 1:1; không cắt mất nhãn hoặc chi tiết kiểm chứng | Quy trình Eco-Enzyme FUWA3E được công bố | Chỉ sử dụng nếu Brand xác nhận quyền và nội dung. |
| H2.3 | Ảnh nhãn thành phần của SKU cụ thể | 1:1; chữ trên nhãn phải đọc được, không bóp méo | Nhãn thành phần sản phẩm FUWA3E theo từng SKU | Ghi rõ tên SKU, phiên bản nhãn và nguồn. |
| H2.4 | Sơ đồ đọc nhãn do Brand duyệt hoặc ảnh mặt sau bao bì | 1:1; không tự bịa công thức | Cách đọc nhãn thành phần sản phẩm FUWA3E | Không dùng sơ đồ nếu chưa có dữ liệu nhãn thật. |

## Chưa thể điền

`source/license`, `filename`, `width`, `height`, `bytes`, `URL/tệp` thực tế chưa có. `IMAGE_MANIFEST.md` chỉ ghi nhận thiếu tài nguyên, không xác nhận ảnh đã sẵn sàng.
