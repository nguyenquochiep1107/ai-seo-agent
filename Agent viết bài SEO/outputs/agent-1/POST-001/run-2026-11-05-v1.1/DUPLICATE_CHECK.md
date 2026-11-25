# POST-001 — Kiểm tra trùng Focus Keyword và chồng lấn

## Kết luận

- Focus Keyword của brief: `eco enzyme fuwa3e`.
- Focus Keyword của các Mã bài khác trong Content Plan: không trùng.
- Focus Keyword Rank Math/SEO metadata của các URL hiện có: **FOCUS_KEYWORD_NOT_VERIFIED**. Công cụ web chỉ đọc được nội dung công khai; REST/API Rank Math không mở được và shell bị chặn kết nối trực tiếp.
- Quyết định theo quy tắc v1.1: **không chặn viết chỉ vì trùng chủ đề hoặc Search Intent**. Tiếp tục viết bản thảo để kiểm thử, nhưng không được gắn `READY_FOR_PUBLISHER`.

Trạng thái QA liên quan: `NEEDS_FOCUS_KEYWORD_VERIFICATION` + `INTENT_OVERLAP_WARNING` + `REVIEW_NEAR_DUPLICATE`.

## Brief đã khóa

- Mã bài: `POST-001`
- Ngày đăng trong kế hoạch: 07/11/2026
- Danh mục: `Eco Enzyme`
- Focus Keyword: `eco enzyme fuwa3e`
- Search Intent: `Thông tin / giải thích thành phần`
- GEO trọng tâm: Eco-Enzyme từ vỏ dứa có vai trò gì trong công thức làm sạch FUWA3E?

## Đối chiếu Focus Keyword trong Content Plan

| Mã bài | Focus Keyword | Kết quả |
|---|---|---|
| POST-001 | `eco enzyme fuwa3e` | Mã bài đang xử lý |
| POST-002 đến POST-011 | Các cụm khác | Không trùng Focus Keyword với POST-001 |

## Đối chiếu URL hiện có

| URL | Bằng chứng quan sát được | Kết quả kiểm tra |
|---|---|---|
| https://fuwa.com.vn/eco-enzyme-fuwa3e/ | Tiêu đề “Eco-enzyme & Fuwa3e”; nội dung giải thích Eco-Enzyme, vỏ dứa và nền tảng sản phẩm FUWA3E. | `INTENT_OVERLAP_WARNING`; nội dung có độ gần cao với chủ đề POST-001. Không đủ bằng chứng để khẳng định Focus Keyword Rank Math. |
| https://fuwa.com.vn/eco-enzyme-la-gi/ | Bài giải thích Eco-Enzyme, lên men, khác biệt với enzyme sinh học và cơ chế làm sạch. | `INTENT_OVERLAP_WARNING`; chưa xác minh Focus Keyword. |
| https://fuwa.com.vn/fuwa3e-eco-enzyme-tu-vo-dua/ | Bài cập nhật năm 2026 về quy trình vỏ dứa, lên men và định hướng sản phẩm Eco-Enzyme. | `REVIEW_NEAR_DUPLICATE`; nhiều phần chủ đề gần với H2.1/H2.2 của brief. |
| https://fuwa.com.vn/eco-enzyme/ | Danh mục hiện có các bài về enzyme và nước rửa chén enzyme. | Xác minh danh mục `Eco Enzyme` tồn tại; có rủi ro chồng lấn nội dung. |

## Phạm vi khác biệt bắt buộc của bản thảo

Để không chỉ lặp lại bài cũ, bản thảo tập trung vào câu hỏi thành phần mà các URL hiện có chưa trình bày thành một hệ thống thống nhất:

1. Phân biệt nguyên liệu/dịch lên men Eco-Enzyme với enzyme tinh khiết.
2. Phân biệt vai trò Eco-Enzyme, chất hoạt động bề mặt, chất hỗ trợ công thức và chất bảo quản.
3. Đối chiếu công thức theo từng SKU đã được FUWA3E công bố, không suy diễn thành công thức chung.
4. Hướng dẫn đọc nhãn và trả lời có điều kiện câu hỏi “FUWA3E có hóa chất không?”.

## Quyết định

Được phép tiếp tục nghiên cứu và tạo bản thảo theo quy tắc v1.1. Bản thảo phải giữ trạng thái kiểm thử, không được bàn giao xuất bản trước khi người phụ trách xác minh Focus Keyword thực tế và duyệt rủi ro gần trùng.
