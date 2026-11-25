# POST-001 — WordPress Draft Preview Report

## Kết quả đã xác minh

`WP_DRAFT_CREATED`

| Trường | Giá trị |
|---|---|
| Post ID | `21117` |
| Type | `post` |
| Status | `draft` |
| Title | `Eco Enzyme FUWA3E: hiểu đúng vỏ dứa, enzyme và công thức` |
| Slug | `eco-enzyme-fuwa3e-doc-thanh-phan` |
| Category | `Eco Enzyme` — ID `679` |
| HTML content readback | Khớp chính xác HTML Publisher đã chuyển từ `DRAFT.md` |
| POST attempts | `1` |
| Publish/Schedule | Không có |
| Rank Math request | Không có — `RANK_MATH_FOCUS_KEYWORD_NOT_REQUESTED` |
| Media request | Không có |

Link chỉnh sửa: <https://fuwa.com.vn/wp-admin/post.php?post=21117&action=edit>

## Kiểm soát đã áp dụng

- Preflight GET/OPTIONS xác minh site, role `author`, quyền `edit_posts`, category ID 679 và không có candidate trùng title/slug.
- `DRY_RUN=true` vẫn được giữ. Chỉ opt-in theo tiến trình cho `PRODUCTION_DRAFT_ONLY=true`, site chính xác, `POST-001`, allowlist 5 trường và giới hạn đúng một POST.
- Publisher GET lại Post sau response và xác nhận Post ID/type/status/title/slug/category/content đều khớp.
- Không retry POST, không sửa Post `21115`, không sửa Content Plan, không upload ảnh và không ghi metadata Rank Math.

## Cảnh báo phải giữ trước Publish

- `REVIEW_NEAR_DUPLICATE`
- `NEEDS_FOCUS_KEYWORD_VERIFICATION`
- `IMAGE_NEEDS_REVIEW` (Run text-only theo chỉ thị người dùng)
- `RANK_MATH_FOCUS_KEYWORD_NOT_REQUESTED`

Draft chỉ phục vụ xem trước, không phải trạng thái sẵn sàng Publish.
