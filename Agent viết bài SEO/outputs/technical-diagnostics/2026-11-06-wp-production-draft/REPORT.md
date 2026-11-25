# Chẩn đoán AI SEO Agent 1 — WordPress Production Draft

**Ngày:** 06/11/2026, Asia/Saigon  
**Phạm vi:** chỉ đọc và phân tích; không gửi POST/PUT/PATCH/DELETE; không sửa `.env`, `safety.py` hoặc Content Plan.

## Kết luận ngắn

Có hai nguyên nhân độc lập:

1. **`connection failed` là lỗi môi trường thực thi sandbox**, không phải lỗi DNS, TLS hay credential WordPress. DNS phân giải được; TCP 443 bị chặn trong sandbox mặc định. Chạy cùng script GET với quyền mạng ngoài sandbox trả HTTP 200 và xác thực thành công.
2. **Safety gate đang chặn Production write đúng theo thiết kế hiện tại.** `safety.py` mặc định `DRY_RUN=true` và còn yêu cầu `WP_ENVIRONMENT=staging`, backup và confirmation. Vì vậy nó không có nhánh riêng cho Publisher Preview Draft trên Production.

Không có Post mới được tạo trong lần chẩn đoán này.

## 1. Đối chiếu lần test thành công với lần hiện tại

### Bằng chứng lần trước

`TECHNICAL_AUDIT.md` ghi nhận:

- `GET /wp-json/wp/v2/users/me?context=edit` trả HTTP 200.
- User ID `10095`, role `author`.
- `GET /wp-json/wp/v2/posts` trả HTTP 200.
- Post ID `21109` trả HTTP 200 và giữ trạng thái `draft`.
- Lần thử trước tạo Post 21109 trả HTTP 201.
- Capability đọc được gồm `edit_posts=true`, `publish_posts=true`, `upload_files=true`.

Script tạo test là `test_wp_create_draft.py`. Script này:

- Đọc credential từ `.env`.
- Kiểm tra slug trước khi tạo.
- Gọi `GET /users/me`.
- Gửi một POST với `status: "draft"`.
- GET lại Post để xác minh trạng thái/content.
- Không in credential và không tự retry khi POST lỗi.
- **Không import hoặc gọi `safety.py`; không có `DRY_RUN`/`PRODUCTION_DRAFT_ONLY` gate.** Nội dung, tiêu đề và slug của nó là dữ liệu test hard-coded.

Vì vậy thành công của Post 21109 chứng minh endpoint/credential/quyền từng hoạt động, nhưng không chứng minh script test cũ tuân thủ safety gate hiện tại.

### Môi trường hiện tại

- Python: 3.15.2.
- `requests`: 2.34.2.
- `python-dotenv`: import thành công.
- Host cấu hình: `fuwa.com.vn` qua HTTPS.
- Các biến proxy môi trường: không có `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY` hoặc `NO_PROXY`.
- Script GET hiện tại vẫn dùng `requests.get(..., timeout=15, auth=(username, application_password))`; không có thay đổi xác thực nhìn thấy trong script.

## 2. Kết quả kiểm tra kết nối

### Trong sandbox mặc định

| Kiểm tra | Kết quả |
|---|---|
| DNS `fuwa.com.vn` | PASS; nhận A record `104.21.17.114` và `172.67.175.198`. |
| TCP `fuwa.com.vn:443` | FAIL; cả IPv4/IPv6 không kết nối được, `TcpTestSucceeded=False`. |
| `curl https://fuwa.com.vn/wp-json/` | FAIL; không kết nối được port 443. |
| Python Requests, `trust_env=True` | FAIL `ConnectionError`. |
| Python Requests, `trust_env=False` | FAIL `ConnectionError`. |
| Proxy | Không có proxy được cấu hình. |

Kết luận: sandbox phân giải DNS được nhưng không có egress TCP 443 tới đích. Vì kết nối chưa tạo được socket, chưa có HTTP status và chưa thể kết luận lỗi xác thực từ lần chạy sandbox.

### Ngoài sandbox, chỉ đọc

Chạy lại đúng `test_wp_connection.py` với quyền mạng ngoài sandbox, không sửa script và không gửi request ghi:

- HTTP status: `200`.
- User ID: `10095`.
- Username: `fuwa_seo_bot`.
- Role: `author`.

Các GET/OPTIONS bổ sung cũng thành công:

| Request | Kết quả |
|---|---|
| `GET /wp-json/` | HTTP 200 |
| `GET /wp-json/wp/v2/users/me?context=edit` | HTTP 200 |
| `GET /wp-json/wp/v2/posts?context=edit&status=any&per_page=1` | HTTP 200; tổng số record nhìn thấy: 454 |
| `GET /wp-json/wp/v2/posts/21109?context=edit` | HTTP 200; `status=draft`, author `10095` |
| `OPTIONS /wp-json/wp/v2/posts` | HTTP 200; route quảng cáo GET/POST |
| `GET /wp-json/wp/v2/categories?search=Eco%20Enzyme` | HTTP 200; category ID `679`, slug `eco-enzyme`, count `2` |
| Kiểm tra slug `eco-enzyme-fuwa3e-thanh-phan` với `status=any` | HTTP 200; chưa có record |
| Tìm Post title `Eco Enzyme FUWA3E` với `status=any` | HTTP 200; không có record trả về |

Kết luận kỹ thuật: API, TLS, credential và quyền đọc hiện hoạt động khi luồng thực thi được phép egress. Lỗi trước đó là **network sandbox restriction**, không phải DNS/TLS/authentication failure.

## 3. Nguyên nhân Safety chặn Draft

### Cấu hình đã đọc, chỉ báo trạng thái

- `DRY_RUN=true`.
- `WP_ENVIRONMENT=production`.
- `BACKUP_CONFIRMED=false`.
- `WRITE_CONFIRMATION` chưa thiết lập.
- Credential tồn tại nhưng không được in hoặc ghi vào báo cáo.

### Logic trong `safety.py`

`SafetyConfig.assert_write_allowed()` từ chối theo thứ tự:

1. `DRY_RUN=true` → `SafetyError("DRY_RUN=true blocks all write requests")`.
2. Nếu vượt qua bước 1, `WP_ENVIRONMENT != staging` → từ chối.
3. Tiếp theo yêu cầu `BACKUP_CONFIRMED=true`.
4. Cuối cùng yêu cầu `WRITE_CONFIRMATION=YES` và allowlist field.

Đây là safety gate chung được thiết kế cho write test staging. Nó không có ngoại lệ Production Draft. Chỉ đổi `DRY_RUN=false` hoặc đổi môi trường sẽ làm yếu phạm vi bảo vệ chung và cũng không giải quyết đầy đủ điều kiện vì Production vẫn bị chặn ở bước `environment != staging`.

### Vì sao lần test 21109 vẫn thành công

`test_wp_create_draft.py` là script test cũ, không gọi `get_safety_config()` hoặc `assert_write_allowed()`. Nó thực hiện POST trực tiếp sau các GET preflight riêng. Vì vậy Post 21109 là bằng chứng endpoint hoạt động, nhưng script cũ đã nằm ngoài safety architecture hiện tại.

## 4. Phương án an toàn được đề xuất

Không sửa trong lần chẩn đoán này. Phương án nên triển khai sau khi được duyệt:

### Giữ nguyên safety gate chung

Giữ nguyên `SafetyConfig.assert_write_allowed()` cho mọi write thông thường, Product, Media, Rank Math, Publish, Schedule và các Post update. Không đổi ý nghĩa `DRY_RUN=true` cho các chức năng khác.

### Thêm một nhánh riêng `PRODUCTION_DRAFT_ONLY`

Trong `safety.py`, thêm một phương thức riêng, ví dụ `assert_production_draft_allowed()`, không thay đổi phương thức chung. Phương thức riêng chỉ đạt khi đồng thời:

- `PRODUCTION_DRAFT_ONLY=true`.
- Có xác nhận gắn đúng Mã bài, ví dụ `PRODUCTION_DRAFT_CONFIRMATION=POST-001`.
- Target tuyệt đối là `https://fuwa.com.vn`, không chấp nhận host/path khác.
- Chỉ post type `post`.
- Chỉ payload `status=draft`.
- Không có `date`, `status=publish`, `status=future`, `featured_media`, `meta`, `author` tùy ý hoặc field update.
- Một lần chạy chỉ cho phép một POST; không retry POST khi timeout.
- Các chức năng khác vẫn bị `DRY_RUN=true` chặn.

Biến nên thêm vào `.env.example`, không tự thêm vào `.env` trong lần này:

```text
PRODUCTION_DRAFT_ONLY=false
PRODUCTION_DRAFT_CONFIRMATION=
PRODUCTION_DRAFT_ALLOWED_SITE=https://fuwa.com.vn
PRODUCTION_DRAFT_MAX_PER_RUN=1
```

### Tạo Publisher Preview riêng

Nên tạo `publisher_preview_draft.py` riêng hoặc refactor script test cũ thành luồng Publisher có kiểm soát. Không dùng nguyên trạng `test_wp_create_draft.py` cho bài thật vì script hiện tại chứa nội dung test hard-coded và không gọi safety.

Luồng bắt buộc:

1. Đọc bản thảo đã duyệt nội bộ và Mã bài từ input cục bộ.
2. GET REST root, `users/me?context=edit`, `OPTIONS /posts` và category `Eco Enzyme`; xác minh HTTP 200, quyền `edit_posts=true`, category ID `679` và target đúng host.
3. GET kiểm tra slug chính xác với `status=any`; nếu tồn tại bất kỳ Post nào, dừng và không POST.
4. Dùng payload tối thiểu: `title`, `content`, `slug`, `status: "draft"`, `categories: [679]`.
5. Gửi đúng một `POST /wp-json/wp/v2/posts`; không gửi Rank Math, Media, Product hoặc update Post cũ.
6. GET `/posts/{id}?context=edit` và xác minh ID, title, slug, category, content và `status == "draft"`.
7. Nếu POST timeout hoặc response không chắc chắn, chỉ GET theo slug để phân giải trạng thái; tuyệt đối không POST lại tự động.
8. Ghi báo cáo sanitized gồm Post ID, status, edit URL và các cảnh báo QA; không sửa Content Plan.

### Các bảo vệ không được bỏ qua

- Không Publish hoặc Schedule.
- Không sửa/xóa Post có sẵn, kể cả Post 21109.
- Không tạo nhiều bản nháp cho cùng `POST-001`.
- Không upload ảnh hoặc thay đổi Rank Math trong luồng này.
- Không truyền credential qua URL, log hoặc báo cáo.
- Không tắt `DRY_RUN` toàn cục và không đổi `WP_ENVIRONMENT` để lách gate.

## 5. Các file/mã cần chỉnh sửa sau khi được phê duyệt

| File | Thay đổi đề xuất | Lần này |
|---|---|---|
| `safety.py` | Thêm gate riêng `PRODUCTION_DRAFT_ONLY`; giữ nguyên gate staging chung. | Chưa sửa |
| `publisher_preview_draft.py` | Tạo mới; preflight, idempotency, đúng một POST draft, GET verify, no retry. | Chưa tạo |
| `test_wp_create_draft.py` | Có thể giữ làm test kỹ thuật cũ; không dùng cho bài thật hoặc bổ sung wrapper gọi gate riêng. | Chưa sửa |
| `.env.example` | Thêm các biến opt-in Production Draft với mặc định tắt. | Chưa sửa |
| `.env` | Chỉ người dùng/quản trị viên phê duyệt mới cấu hình; không tự sửa. | Không sửa |
| `QUY_TRINH_VIET_BAI_AGENT_1.md` | Bước 11 đã có đủ nguyên tắc; chỉ cần cập nhật tên script nếu triển khai. | Chưa sửa |

## 6. Phê duyệt cần có trước khi triển khai

1. Phê duyệt code path riêng cho `PRODUCTION_DRAFT_ONLY`, không thay đổi gate chung.
2. Phê duyệt target chính xác `https://fuwa.com.vn` và đúng Mã bài `POST-001`.
3. Phê duyệt một lần ghi duy nhất với `status=draft`, không Publish/Schedule.
4. Phê duyệt cho phép chạy request qua môi trường có egress tới WordPress; sandbox mặc định hiện không có TCP 443.
5. Sau khi code được review, người dùng/quản trị viên tự cấu hình opt-in Production Draft trong `.env` theo cơ chế đã duyệt; Codex không tự thay credential hoặc bật quyền.

## 7. Tình trạng lần này

- Không gửi request ghi.
- Không tạo Post mới.
- Không sửa `.env`.
- Không sửa `safety.py`.
- Không sửa Content Plan.
- Không sửa Post 21109.

## Nguồn cục bộ đã kiểm tra

- `safety.py`
- `test_wp_connection.py`
- `test_wp_create_draft.py`
- `TECHNICAL_AUDIT.md`
- `TECHNICAL_NEXT_STEPS.md`
- `Skills\Viết bài SEO Agent 1\FUWA3E_SEO_WRITER_SKILL.md`
- `Skills\Viết bài SEO Agent 1\Quy trình viết bài\QUY_TRINH_VIET_BAI_AGENT_1.md`
- `outputs\agent-1\POST-001\run-2026-11-06-wp-preview\WP_DRAFT_PREVIEW_REPORT.md`
