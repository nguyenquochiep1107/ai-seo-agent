# POST-001 — Quality Gate Report

## Trạng thái cuối

**REVIEW_NEAR_DUPLICATE**

Các cờ kèm theo: `NEEDS_FOCUS_KEYWORD_VERIFICATION`, `INTENT_OVERLAP_WARNING`, `IMAGE_NEEDS_REVIEW`.

Bản thảo đã được tạo theo quy tắc mới vì chưa xác minh được Focus Keyword Rank Math của các URL hiện có. Tuy nhiên, nội dung chưa được bàn giao `READY_FOR_PUBLISHER` do có chồng lấn mạnh với các bài hiện hữu và chưa xác minh được Focus Keyword thực tế.

## Quality gate

| Tiêu chí | Kết quả | Ghi chú |
|---|---|---|
| Skill mới nhất và quy trình v1.1 đã đọc | PASS | Đã đọc `Skills\FUWA3E_SEO_WRITER_SKILL.md` và quy trình v1.1 trước khi đọc brief. |
| Đúng workbook nguồn | PASS | Bảng từ khóa Agent 1 và Content Plan đúng tên, mỗi file chỉ có một bản trong workspace. |
| Đúng mã bài/brief | PASS | `POST-001`, ngày 07/11/2026, danh mục Eco Enzyme, keyword/GEO/outline đúng nguồn. |
| Trùng Focus Keyword với Mã bài khác trong Content Plan | PASS | Không phát hiện trùng. |
| Focus Keyword đã gán trên URL hiện có | NOT_VERIFIED | Không đọc được Rank Math/API metadata công khai; không dùng title/slug/nội dung làm bằng chứng gán keyword. |
| Trùng chủ đề/Search Intent | WARNING | Có các URL liên quan; đã ghi `INTENT_OVERLAP_WARNING`. Quy tắc mới không chặn viết chỉ vì điều này. |
| Gần như trùng nội dung | REVIEW | `eco-enzyme-fuwa3e`, `eco-enzyme-la-gi` và bài vỏ dứa 2026 có vùng nội dung gần; bản thảo đã tạo khác biệt bằng bảng vai trò thành phần và kiểm tra theo SKU. Cần người phụ trách duyệt. |
| SERP/TOP 1–5 | PARTIAL PASS | Đã ghi tối đa 5 URL truy cập được; công cụ không phải Google SERP UI nên không khẳng định thứ hạng phổ quát. |
| AI Overview | NOT_VERIFIED | Gắn `AI_OVERVIEW_NOT_VERIFIED`, không mô tả AIO như đã quan sát. |
| Nguồn claim thương hiệu/chuyên môn | PASS WITH LIMITATION | Đã dùng nguồn FUWA3E theo SKU và NCBI; ACI có URL và nội dung từ kết quả web nhưng trang bị công cụ mở trả 403. |
| Số từ nội dung chính | PASS | 3.943 từ, trong khoảng 3.000–4.000 từ. |
| Cấu trúc | PASS | Có Sapo, TOC, 4 H2 chính × 2 H3, đoạn dẫn sau từng H2, FAQ, kết luận và CTA. |
| Focus Keyword trong bài | PASS | Có trong SEO Title/H1/sapo và lần xuất hiện đầu trong nội dung chính được in đậm; không đặt mật độ cố định. |
| SEO Title | PASS | 52 ký tự, chứa Focus Keyword theo cách viết tự nhiên. |
| Meta description | PASS | 157 ký tự, chứa Focus Keyword và mô tả giá trị bài. |
| Slug | REVIEW | Đề xuất `eco-enzyme-fuwa3e-thanh-phan`; Publisher cần kiểm tra URL thực tế và tránh trùng. |
| Internal link | PASS | Hai URL Post thật trong danh mục Eco Enzyme, mỗi link ở dòng `Xem thêm:` riêng. |
| External link | PASS WITH LIMITATION | NCBI, ACI và các trang chính thức; ghi rõ giới hạn truy xuất trong nguồn. |
| Claim quá mức/không có chứng cứ | PASS | Không khẳng định toàn bộ sản phẩm “không hóa chất”, an toàn tuyệt đối, hiệu quả y tế hoặc công thức chung. |
| Hình ảnh | IMAGE_NEEDS_REVIEW | Không có asset thật/quyền sử dụng trong workspace; đã tạo brief và manifest thiếu ảnh, không tạo URL giả. |
| WordPress | PASS | Không có thao tác ghi, đăng, upload media hoặc Rank Math. |
| Content Plan | PASS | Không sửa workbook, không điền Title/Meta/ảnh/trạng thái vào Excel. |

## Các yêu cầu chưa đạt

1. Chưa thể xác minh Focus Keyword Rank Math/SEO metadata của các URL hiện có. Cần người phụ trách hoặc Publisher xác minh trước khi xuất bản.
2. Chưa được duyệt rủi ro `REVIEW_NEAR_DUPLICATE` với các URL hiện hữu.
3. Chưa có ảnh thật 1:1 khoảng 100 KB và quyền sử dụng tương ứng.
4. Chưa được đánh dấu `READY_FOR_PUBLISHER`; không có payload đăng bài.

## Quyết định bàn giao

Bàn giao để kiểm thử nội dung nội bộ, **không bàn giao xuất bản**. Chỉ chuyển sang `READY_FOR_PUBLISHER` sau khi Focus Keyword được xác minh, rủi ro gần trùng được duyệt và tài nguyên ảnh được bổ sung/duyệt.
