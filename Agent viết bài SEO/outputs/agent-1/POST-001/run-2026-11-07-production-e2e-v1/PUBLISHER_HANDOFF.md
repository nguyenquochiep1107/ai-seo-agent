# POST-001 — Publisher Handoff cho một Draft preview

## Mapping bất biến

| Trường | Giá trị |
|---|---|
| Mã bài | `POST-001` |
| Focus Keyword từ Content Plan | `eco enzyme fuwa3e` |
| Title WordPress | `Eco Enzyme FUWA3E: hiểu đúng vỏ dứa, enzyme và công thức` |
| Slug | `eco-enzyme-fuwa3e-doc-thanh-phan` |
| Category | `Eco Enzyme` — ID `679` đã xác minh bằng REST |
| Source | `DRAFT.md` của Run hiện tại |

## Preflight đã xác minh

- API root và `users/me` qua HTTPS: HTTP 200; role `author` có `edit_posts`.
- `OPTIONS /wp/v2/posts`: HTTP 200.
- Tìm theo slug và exact title: không có ứng viên Post/Draft hiện hữu.
- `DRY_RUN=true`, `WP_ENVIRONMENT=production`.
- Rank Math và Media production opt-in: tắt; không gọi các endpoint đó.

## Tác vụ được ủy quyền

Chỉ tạo **một** `POST /wp-json/wp/v2/posts` với các trường allowlist `title`, `content`, `slug`, `status`, `categories`; `status` bắt buộc là `draft`. Opt-in chỉ có hiệu lực trong tiến trình này, xác nhận `POST-001`, site `https://fuwa.com.vn`, giới hạn một request.

Sau response, Publisher bắt buộc GET Post ID để kiểm tra type `post`, `draft`, title, slug, category và HTML content. Không retry POST khi kết quả không rõ. Không Publish, Schedule, sửa Post khác, ghi Rank Math hoặc upload Media.

## Kết quả thực thi

- Status: `DRAFT_CREATED`
- Post ID: `21117`
- Số POST: `1`
- GET readback: `post_id`, `post_type`, `status`, `slug`, `title`, `category`, `content` đều `true`.
- Rank Math: `RANK_MATH_FOCUS_KEYWORD_NOT_REQUESTED`.
- Media: không có request; Image Pipeline giữ `IMAGE_NEEDS_REVIEW`.
