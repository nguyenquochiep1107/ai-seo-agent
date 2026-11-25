# POST-001 — Publisher handoff

## Không sẵn sàng xuất bản

`qa_status: REVIEW_NEAR_DUPLICATE`

Không tạo payload đăng WordPress trong lần kiểm thử này. Không thực hiện POST/PUT/PATCH/DELETE, không tạo draft WordPress, không upload media và không cập nhật Rank Math.

## Điều kiện cần xử lý trước khi xuất bản

- Xác minh Focus Keyword Rank Math/SEO metadata thực tế của các URL có thể cạnh tranh.
- Duyệt cảnh báo `REVIEW_NEAR_DUPLICATE` và quyết định tạo Post mới hay cập nhật/hợp nhất URL cũ.
- Xác nhận slug `eco-enzyme-fuwa3e-thanh-phan` không trùng và phù hợp taxonomy.
- Cung cấp/duyệt ảnh thương hiệu thật, manifest, quyền sử dụng, ALT và caption.
- Chạy lại QA sau mọi thay đổi; chỉ khi tất cả điều kiện đạt mới đổi trạng thái sang `READY_FOR_PUBLISHER`.
