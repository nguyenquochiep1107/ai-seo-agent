# QA_REPORT — POST-001

## Kết luận

**Trạng thái Writer:** `REVIEW_NEAR_DUPLICATE`

Bản nháp cục bộ đã đạt các kiểm tra kỹ thuật của Writer. Không chuyển thành `READY_FOR_REVIEW`/`DRAFT_APPROVED` vì WordPress.com đã có nhiều bài cùng vùng chủ đề và corpus toàn site chưa được so sánh đầy đủ theo từng đoạn. Đây là chốt kiểm duyệt nội dung, không phải lỗi ghi bài.

## Quality gate

| Kiểm tra | Kết quả | Bằng chứng |
|---|---|---|
| SOURCE_PLAN | PASS | Đọc đúng Content Plan `01_CONTENT_PLAN`, dòng `POST-001`; keyword `eco enzyme fuwa3e`, danh mục Eco Enzyme, intent thông tin/giải thích thành phần. |
| SOURCE_URL | PASS | GET Post ID 21280: status `publish`, URL canonical `https://fuwa.com.vn/eco-enzyme-fuwa3e-vai-tro-cong-thuc/`, title đúng. |
| DIFFERENT_ANGLE | PASS | Checklist 5 câu hỏi đọc nhãn; không dùng lại dàn ý 4 H2 của bài nguồn. |
| DUPLICATE_WP | REVIEW | Authenticated site-specific GET đọc 100/456 metadata; không trùng tiêu đề chính xác, nhưng có nhiều bài public về enzyme/Eco-Enzyme nên chưa đủ corpus để loại trừ near-duplicate từng đoạn. |
| CHAR_COUNT | PASS | 1.360 ký tự hiển thị sau NFC + collapse whitespace; trong giới hạn 1.000–1.500. 290 từ tham khảo. |
| ANCHOR | PASS | Chính xác 1 anchor `eco enzyme fuwa3e`, trỏ đúng URL nguồn, `rel=nofollow`. |
| FACTS | PASS | Claim về vỏ dứa/quá trình lên men và khác biệt theo SKU có nguồn chính thức; không thêm số liệu, chứng nhận, review hoặc claim sức khỏe. |
| LANGUAGE | PASS | Tiếng Việt có dấu, đoạn ngắn, 2 H2, danh sách 5 câu hỏi, không có H1 trong body. |
| LINK_SAFETY | PASS | Chỉ 1 link ngoài tới bài nguồn đã GET xác minh; không link nền tảng WordPress.com hay link không kiểm chứng. |
| PUBLISHER | BLOCKED_BY_SCOPE | Người dùng yêu cầu không ghi WordPress Production; Publisher không được chạy. |

## Kiểm tra tự sửa

- Lần kiểm tra đầu: 1.854 ký tự hiển thị, vượt giới hạn Agent 2.
- Đã rút gọn câu và danh sách, chạy lại: 1.360 ký tự, đạt.
- Đã bổ sung `rel="nofollow"` vào link duy nhất để khớp handoff và sổ quản lý.

## OAuth/read-only evidence

`verify-read` thực tế trả:

- site metadata GET HTTP 200;
- authenticated draft Posts GET HTTP 200, đọc được 1 bản ghi Draft;
- `WordPress.com CONNECTED_READ: PASS`;
- không có POST/PUT/PATCH/DELETE.

Token và Client Secret không được ghi vào báo cáo.
