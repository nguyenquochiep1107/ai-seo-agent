# Pre-schedule audit — campaign 2026-11-wp-200

**Thời điểm kiểm tra:** 2026-11-16 (Asia/Ho_Chi_Minh)  
**Nền tảng:** WordPress.com — `fuwabiotech.wordpress.com` — Site ID `256101379`  
**Mục tiêu:** kiểm tra điều kiện trước khi nạp 200 bài `status=future`.

**ĐÍNH CHÍNH:** Bản kiểm tra trước đã dùng nhầm Post ID cũ `21163–21169`. Ảnh Admin của người dùng là đúng. Readback live hiện tại xác nhận các bài này đang dùng ID mới `21284–21290` và đều có lịch `future`.

## Kết luận

`SCHEDULED_VERIFIED` mới trong lần kiểm tra này: **10** (POST-001 instance 002–003, POST-002 instance 020 và POST-005 đến POST-011; WP Post ID `2449`, `2459`, `2450`, `2410`, `2415`, `2420`, `2425`, `2438`, `2439`, `2440`).

Mỗi package đã QA PASS, upload 4 media mới, tạo bài `future`, GET readback title/content/media/category/Featured/target/anchor/rel và đồng bộ Excel. Không tạo placeholder.

## Readback target Agent 1

Đã dùng GET xác thực từng endpoint:

`GET https://fuwa.com.vn/wp-json/wp/v2/posts/{post_id}?context=edit`

| Mã bài | Post ID | HTTP | Status mới nhất | Kết quả |
|---|---:|---:|---|---|
| POST-001 | 21280 | 200 | `publish` | Đủ điều kiện target |
| POST-002 | 21281 | 200 | `publish` | Đủ điều kiện target |
| POST-003 | 21282 | 200 | `publish` | Đủ điều kiện target |
| POST-004 | 21283 | 200 | `publish` | Đủ điều kiện target |
| POST-005 | 21284 | 200 | `future` | Đủ điều kiện target scheduled |
| POST-006 | 21285 | 200 | `future` | Đủ điều kiện target scheduled |
| POST-007 | 21286 | 200 | `future` | Đủ điều kiện target scheduled |
| POST-008 | 21287 | 200 | `future` | Đủ điều kiện target scheduled |
| POST-009 | 21288 | 200 | `future` | Đủ điều kiện target scheduled |
| POST-010 | 21289 | 200 | `future` | Đủ điều kiện target scheduled |
| POST-011 | 21290 | 200 | `future` | Đủ điều kiện target scheduled |

Theo quy tắc mới, readback live này **có hiệu lực ghi đè** dữ liệu ID cũ trong `MONTHLY_ALLOCATION.json` và `agent1_target_registry_2026-11-14.json`; hai file lịch cũ được giữ nguyên để truy vết, không dùng làm căn cứ ghi. Registry live mới là `agent1_target_registry_2026-11-16.json`. Không sửa Agent 1.

Đã GET danh sách `status=future` và đối chiếu theo slug/tiêu đề đầy đủ; 7 bài trong ảnh Admin khớp chính xác với ID mới `21284–21290`.

## Package và bài đã có trên WordPress.com

- POST-001 instance `001` đã tồn tại dưới WP Post ID `2403` và hiện đã `publish`; không tạo trùng.
- POST-005 instance `075` đã tạo mới dưới WP Post ID `2410`, `status=future`, lịch `2026-11-17T10:30:00+07:00`.
- POST-001 instance `002` đã tạo mới dưới WP Post ID `2449`, `status=future`, lịch `2026-11-16T10:45:00+07:00`.
- POST-001 instance `003` đã tạo mới dưới WP Post ID `2459`, `status=future`, lịch `2026-11-16T11:30:00+07:00`; package dùng `IMAGE_REUSE_ROTATION` với Featured khác bài gần nhất và 4 media khác nhau trong bài.
- POST-002 instance `020` đã tạo mới dưới WP Post ID `2450`, `status=future`, lịch `2026-11-17T13:45:00+07:00`.
- POST-006 instance `093` đã tạo mới dưới WP Post ID `2415`, `status=future`, lịch `2026-11-19T10:30:00+07:00`.
- POST-007 instance `111` đã tạo mới dưới WP Post ID `2420`, `status=future`, lịch `2026-11-21T10:30:00+07:00`.
- POST-008 instance `129` đã tạo mới dưới WP Post ID `2425`, `status=future`, lịch `2026-11-24T10:30:00+07:00`.
- POST-009 instance `147` đã tạo mới dưới WP Post ID `2438`, `status=future`, lịch `2026-11-26T19:45:00+07:00`.
- POST-010 instance `165` đã tạo mới dưới WP Post ID `2439`, `status=future`, lịch `2026-11-28T13:00:00+07:00`.
- POST-011 instance `183` đã tạo mới dưới WP Post ID `2440`, `status=future`, lịch `2026-11-29T16:45:00+07:00`.
- Readback của 7 bài đều xác nhận title, slug, category, Featured Image, 4 media, target URL, anchor và rel.
- OAuth Agent 2: `CONNECTED_READ` đã PASS; không phải blocker xác thực.

## Hệ quả quota

- Campaign yêu cầu 200 bài độc lập.
- Cả 11 target hiện đã có readback hợp lệ: 4 bài `publish` và 7 bài `future` có Post ID, canonical slug và lịch xác minh. Monthly override cho phép phân bổ đủ 200 lượt.
- Campaign đã schedule/Publish-verified: `11/200` nếu tính cả POST-001 đã public; instance mới schedule trong lượt này: `10`.
- Thời gian phải tính lại từ ngày chạy; các ngày 2026-11-15 và 2026-11-16 trong allocation cũ không được dùng lại.

## Hành động bắt buộc trước khi tiếp tục

1. Dùng registry live `agent1_target_registry_2026-11-16.json`; không dùng các ID cũ trong registry ngày 14/11.
2. Tạo đủ article package riêng cho từng instance còn lại: QA PASS, 1.900–2.100 từ hiển thị, 4 ảnh độc lập, Featured Image, category, internal link, anchor/rel và kiểm tra near-duplicate.
3. Chia lịch còn lại theo allocation live; không dùng các lịch đã qua.
4. Chỉ khi từng package đạt các điều kiện trên mới gọi Publisher với `status=future`, GET readback và cập nhật Excel `SCHEDULED_VERIFIED`.
5. Kho ảnh hiện có 40 asset gốc và các bài đã dùng 32 media mới. Khi không còn đủ 4 ảnh độc lập trong cửa sổ đa dạng 7 ngày, phải dừng instance với `IMAGE_POOL_EXHAUSTED`, không lặp ảnh chỉ để đủ quota; cần người dùng bổ sung asset hoặc nới lịch/điều kiện ảnh.
