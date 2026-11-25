# QUY TRÌNH VIẾT BÀI BACKLINK SEO — AGENT 2 / WORDPRESS.COM

**Phiên bản:** 1.4 — 16/11/2026  
**Tài liệu quy tắc:** `FUWA3E_AGENT2_WP_BACKLINK_WRITER_SKILL.md`  
**Nguồn tham chiếu đã đọc:** `FUWA3E_SEO_WRITER_SKILL.md` và `QUY_TRINH_VIET_BAI_AGENT_1.md` (Agent 1).  
**Phạm vi hiện tại:** WordPress.com `fuwabiotech.wordpress.com`, site ID `256101379`. Wix sẽ dùng Writer/QA chung về sau, nhưng chưa chạy Publisher Wix.

## 0. Sơ đồ nguồn và nguyên tắc không thay đổi Agent 1

```
D:\Codex\Project\AI SEO Agent\
├── Agent viết bài SEO\
│   └── Content plant\                 ← NGUỒN THỰC TẾ MÀ NGƯỜI DÙNG CHỈ ĐỊNH
│       └── [Content Plan hiện hành].xlsx
├── Agent đi backlink SEO\
│   ├── Quản lý backlink WP.xlsx        ← BẢNG ĐIỀU KHIỂN / LỊCH SỬ AGENT 2
│   ├── FUWA3E_AGENT2_WP_BACKLINK_WRITER_SKILL.md
│   ├── QUY_TRINH_VIET_BAI_BACKLINK_AGENT2_WP.md
│   └── wordpress_oauth.py             ← ĐÃ KẾT NỐI READ, KHÔNG PHẢI PUBLISHER
└── outputs\agent-2\wp\<Mã bài>\<run-id>\
```

**Không tự sửa** file nguồn Agent 1, Content Plan, Skill, `.env`, credential, Post trên `fuwa.com.vn` hoặc lịch SEO Agent 1.

Nếu `Content plant` trong thư mục `Agent viết bài SEO` không tồn tại, **báo thực tế**, so sánh nguồn lịch sử `D:\Codex\Project\AI SEO Agent\Content plant` và chỉ đổi đường dẫn khi đã xác minh đúng workbook hiện hành. Không tự dùng file tên na ná hoặc Excel backlink làm nguồn keyword.

## BƯỚC 1 — NẠP SKILL, XÁC NHẬN NGUỒN VÀ QUYỀN KẾT NỐI

1. Đọc hết Skill Agent 2 và workflow này trước mọi lần viết; đọc tài liệu Agent 1 để kế thừa 5C, nguồn claim, QA, SEO/GEO, cấu trúc heading, TOC, quy tắc đoạn văn, Focus Keyword và quy chuẩn ảnh (chỉ đọc).
2. Xác minh path/phiên bản/hash Content Plan; tìm file xlsx đúng, sheet `01_CONTENT_PLAN`, cột `Mã bài`, `Từ khóa chính`, `Search Intent`. Nếu có nhiều bản hiện hành chưa rõ, `BLOCKED_AMBIGUOUS_SOURCE`.
3. Đọc `Quản lý backlink WP.xlsx` ở thư mục Agent 2; chỉ xét những dòng có **CHỌN VIẾT=YES** và kỳ triển khai phù hợp; không coi các dòng mẫu là lệnh đăng.
4. Kiểm tra WordPress.com OAuth `CONNECTED_READ` qua `wordpress_oauth.py verify-read` (GET) trước khi cần đọc private data. **Chưa giả định có quyền tạo Draft**.
5. Khóa số dòng, `Mã bài`, keyword, target platform, tháng và permission của run vào manifest.

**Đầu ra:** `RUN_INPUT_MANIFEST.json`, nguồn thực, các dòng được chọn, quyền API, trạng thái.

## BƯỚC 2 — ĐỒNG BỘ CONTENT PLAN AGENT 1 → EXCEL BACKLINK

1. Đọc `01_CONTENT_PLAN`, lấy một dòng cho mỗi `Mã bài`; đồng bộ **Từ khóa chính** (nguyên văn), danh mục, Search Intent, secondary/long-tail nếu cần vào `TU_KHOA_AGENT1`.
2. Chỉ thêm dữ liệu khóa của bài vào `WP` khi có Mã bài trong nguồn; không dự đoán keyword từ tiêu đề. Nếu keyword thay đổi so với lần đồng bộ trước, ghi log thay đổi và dừng hàng đã có lịch sử khi chưa đối soát.
3. Mỗi đợt triển khai mới cho cùng Mã bài phải là **một hàng WP mới**; không tạo trùng hàng cho cùng `Mã bài + tháng + góc nhìn + URL đích`.
4. Không sao chép Ngày đăng Agent 1 vào **THỜI GIAN**: cột B `WP` là **ngày đăng WordPress.com thực tế**.
5. Không ghi vào Content Plan Agent 1, không sửa sheet khác ngoài bảng quản lý backlink được giao.

**Đầu ra:** `SOURCE_SYNC.json`, số mã đọc/nhập/sửa và cảnh báo biến đổi.

## BƯỚC 2A — NẠP MONTHLY CAMPAIGN VÀ PHÂN BỔ QUOTA

1. Đọc ghi chú monthly campaign của người dùng trong bảng điều khiển Agent 2: tháng, tổng quota, danh sách Mã bài/cụm chủ đề, tỷ trọng nếu có, nền tảng, ngày bắt đầu/kết thúc và chính sách tự Publish.
2. Mặc định mỗi tháng tối đa `100` lần triển khai. Chỉ dùng quota khác khi có `monthly campaign override` được ghi rõ. Không lấy số lượng từ một ô `YES` rồi tự hiểu là chạy vô hạn.
3. Nếu không có tỷ trọng, chia quota đều theo Mã bài bằng `floor + phần dư vòng tròn`; nếu không có lịch từng ngày, chia đều theo các ngày hợp lệ bằng cùng nguyên tắc. Ghi kế hoạch bất biến vào `MONTHLY_ALLOCATION.json` với tổng kiểm tra `planned_total`.
4. Mỗi instance phải có khóa duy nhất: `campaign_id`, tháng, Mã bài, nền tảng, số thứ tự triển khai. Không dùng lại cùng title/slug/body/angle trong cùng nền tảng. Có thể dùng lại URL đích Agent 1 và anchor đã được phê duyệt cho nhiều bài độc lập; không dùng cặp URL đích + anchor làm khóa chống trùng vì như vậy sẽ khóa nhầm quota hợp lệ.
5. Với bài Agent 1 chưa đăng và chưa có lịch Publish xác minh, ngày backlink mặc định là sau ngày bài mục tiêu Publish ít nhất `+1 ngày`. Với bài Agent 1 đã Publish, dùng lịch campaign còn lại; không cộng +1 ngày máy móc.
6. Với bài Agent 1 có `future` nhưng đã GET xác minh đủ Post ID, canonical URL và ngày/giờ lên lịch, ghi `TARGET_SCHEDULED`. Khi monthly campaign override bật chính sách này, được phân bổ và schedule backlink trong 16 ngày campaign; không cộng +1 ngày. Không áp dụng cho `future` thiếu lịch xác minh.
7. Nếu tổng không chia hết cho số ngày, phải ghi rõ phần dư. Ví dụ tháng 11/2026: `200 / 16 = 12 dư 8`, nên lịch cân bằng là `8 ngày × 13` và `8 ngày × 12`, không báo `12/ngày` là đủ 200.

8. **Chế độ pre-schedule:** khi người dùng đã bật monthly campaign override, Agent 2 phải ưu tiên tạo và GET xác minh các bài `status=future` trên WordPress.com trước khi máy tắt, thay vì phụ thuộc Automation local chạy đúng từng ngày. Lịch phải được tính lại từ ngày hiện tại; không dùng ngày đã qua. Chỉ schedule package đã `QA PASS`, theo batch có idempotency và không tạo placeholder.

**Đầu ra:** `MONTHLY_ALLOCATION.json`, bảng quota theo Mã bài/ngày/nền tảng và các dòng WP instance tương ứng.

## BƯỚC 3 — XÁC MINH URL SEO GỐC TRÊN FUWA.COM.VN

1. Dùng kết nối REST API của Agent 1 ở chế độ GET (hoặc API WordPress công khai) tra đúng các bài tương ứng Mã bài: ưu tiên mapping `Mã bài ↔ WordPress Post ID`; nếu không có mapping, so sánh slug/title/keyword + canonical, kiểm tra nhiều ứng viên; không xác nhận chỉ theo slug dự đoán.
2. Đọc `status`: lấy bài `publish`; hoặc lấy bài `future` khi Post ID, canonical URL và ngày/giờ Schedule đã GET xác minh và monthly campaign cho phép `TARGET_SCHEDULED`. Nếu là `draft`, `unknown`, thiếu lịch hoặc REST không trả status tin cậy, `BLOCKED_TARGET_NOT_PUBLISHED`.
   Readback mới nhất là nguồn sự thật: nếu GET sau đó trả `trash`, `404` hoặc trạng thái khác với registry/cache cũ thì phải loại bỏ lịch cũ, đánh dấu `BLOCKED_TARGET_NOT_PUBLISHED` và không được dùng URL/giờ future cũ để tạo backlink.
3. Ghi **URL canonical chính xác** vào `TU_KHOA_AGENT1` và cột **C – URL BÀI VIẾT** của `WP`; lưu ID, thời điểm GET, tiêu đề và bằng chứng vào manifest. Nếu nhiều URL khả dĩ, `BLOCKED_AMBIGUOUS_URL`.
4. Đọc **nội dung gốc**, ghi ý chính/outline/chủ đề đã bao phủ để không tạo bài diễn đạt lại. Nếu không tải đủ nội dung, dừng nghiên cứu chứ không tự giả vờ đã đọc.

**Đầu ra:** `TARGET_READBACK.json`, `SOURCE_ARTICLE_SUMMARY.md`.

## BƯỚC 4 — KIỂM TRA TRÙNG BÀI ĐÃ CÓ TRÊN WORDPRESS.COM

1. Dùng API chỉ đọc site `256101379` để lấy các Post đã Publish và Draft có quyền đọc; lấy title, URL, body excerpt/toàn văn khi được phép, ngày, Post ID.
2. Đối chiếu bài WordPress.com đã có cùng topic, keyword, target URL, góc nhìn; bổ sung nguồn lịch sử nếu người dùng nhập thêm.
3. Nếu gần trùng, ghi `REVIEW_NEAR_DUPLICATE`, đổi sang một góc nhìn khác có giá trị hoặc dừng. Không tạo thêm bài chỉ để có thêm link.
4. Không nhầm dữ liệu không tìm thấy trong API với việc chắc chắn chưa có bài. Phải báo phạm vi kiểm tra.

**Đầu ra:** `WP_DUPLICATE_CHECK.md`.

## BƯỚC 5 — CHỌN GÓC NHÌN RIÊNG, LẬP BRIEF

1. Đề xuất ít nhất hai góc nhìn khác bài chính; nêu câu hỏi mới, giá trị độc lập, điểm khác biệt, nguồn/bằng chứng cần có.
2. Ưu tiên một vấn đề có giá trị độc lập nhưng đủ chiều sâu cho **khoảng 2.000 từ**; không thu hẹp bài thành bản ghi chú 1.000–1.500 ký tự.
3. Chọn 1 góc; ghi `I – GÓC NHÌN RIÊNG` trên sheet WP. Ví dụ với POST-001: `Những điều dễ hiểu sai về Eco Enzyme và các loại enzyme sinh học`.
4. Không tự giả định bài WordPress.com cùng chủ đề giúp tăng ranking; nội dung phải hữu ích nếu không có link.

**Đầu ra:** `ANGLE_BRIEF.md`.

## BƯỚC 6 — NGHIÊN CỨU NGUỒN, VIẾT BÀI KHOẢNG 2.000 TỪ

1. Nghiên cứu đủ để kiểm tra mọi claim chuyên môn, nguồn chính thức và tranh luận/hiểu lầm; SERP/AIO quan sát được thì ghi nguồn, không bịa.
2. Viết **tựa đề riêng** (không lặp tựa Agent 1), Sapo, TOC có anchor nội bộ, **4 H2 × 2 H3**, đoạn dẫn sau mỗi H2, bảng/bullet/FAQ khi thực sự giúp người đọc, CTA trước Kết luận và Kết luận 70–110 từ là section cuối. Post Title là H1 do WordPress hiển thị; không chèn H1 thứ hai trong body.
3. Viết tiếng Việt có dấu, 5C, FUWA3E in hoa ngoài exact-anchor, không nhồi từ khóa; không claim/ảnh/chứng nhận giả.
4. Chèn **ít nhất một internal link same-site** tới bài WordPress.com liên quan đã Publish, ưu tiên bài cùng danh mục với bài SEO gốc; có thể 1–4 link nếu mỗi link có ích. Chỉ sau đó mới xét **tối đa một vị trí** để liên kết đến URL bài chính đã xác minh, anchor là chính `Từ khóa chính` nguyên văn **nếu tự nhiên**.
5. Nếu anchor exact-match không hợp ngữ cảnh, không cố nhét: `ANCHOR_NEEDS_REVIEW`, có thể tạo bản thảo **không link** và trình phương án; link không phải nghĩa vụ bắt buộc.
6. Phân biệt backlink biên tập với link quảng bá; ghi `rel` rõ ràng trong handoff (`nofollow` khi phù hợp, `sponsored` nếu có tài trợ).
7. Chuẩn bị **đúng 4 ảnh** từ thư viện asset được cấp quyền, xem trực quan, crop/nén 1:1 WebP theo Image Pipeline, lập `IMAGE_MANIFEST.md`, chèn figure ngay sau H2.1–H2.4; H2.1 phải được Publisher gán làm **Featured Image thực tế** qua `featured_image` và xác minh `featured_image`/`post_thumbnail` bằng GET. Thiếu ảnh, ALT, Caption, quyền, placement hoặc Featured readback thì `IMAGE_NEEDS_REVIEW` và không qua Quality Gate.
   - Nếu ảnh nguồn không vuông: bắt buộc tạo file phái sinh crop 1:1 bằng vùng crop an toàn, không kéo giãn. Nếu crop làm mất logo, nhãn, chữ, người hoặc chi tiết chứng cứ thì thử vùng crop khác; không có vùng crop an toàn thì dừng với `IMAGE_NEEDS_REVIEW`.
   - Nếu ảnh sau crop vượt 100 KB: resize/nén lặp bằng định dạng Publisher hỗ trợ, mở lại và kiểm tra trực quan sau mỗi lần; giữ chất lượng đọc được của chữ/nhãn. Chỉ package file phái sinh đã đạt 1:1 và không quá 100 KB; ghi source file, derived file, kích thước, bytes, checksum và phương pháp crop/nén trong manifest.
8. Kiểm tra đa dạng ảnh trước khi viết package theo chính sách **xoay vòng có tái sử dụng**: mỗi bài có đúng 4 media khác nhau; Featured Image không trùng 3 bài trước/sau hoặc trong 72 giờ; ảnh thân bài được phép tái sử dụng sau tối thiểu 2 bài nhưng không lặp nguyên bộ 4 ảnh, không lặp cùng placement ở hai bài liên tiếp và không dùng một ảnh quá 2 lần trong 5 bài gần nhất. Nếu phải tái sử dụng, ghi `IMAGE_REUSE_ROTATION`, media ID/URL, khoảng cách và lý do trong manifest. Chỉ ghi `IMAGE_POOL_EXHAUSTED` khi không thể chọn đủ 4 ảnh khác nhau cho một bài hoặc asset không còn quyền/không đạt kỹ thuật.
9. Lấy `Danh mục` của Mã bài từ Content Plan Agent 1, resolve category WordPress.com bằng GET theo tên/slug đã xác minh, gán cùng category cho Draft. Không tự tạo/đổi category; thiếu category mapping hoặc readback là `CATEGORY_NEEDS_REVIEW`.
   - Phải phân biệt nhãn category nguồn và category platform: ghi lại cả hai để audit, không suy đoán từ title hoặc chọn category đang phổ biến nhất. Mapping campaign 2026-11 đã xác minh là `Eco Enzyme` → `Eco Enzyme`; `Sản Phẩm Tẩy Rửa` → `Tẩy Rửa Sinh Học`; `Mô Hình Kinh Tế Tuần Hoàn` → `Kinh Tế Tuần Hoàn`; `Chứng Nhận An Toàn` → `Chứng Nhận An Toàn`.
   - Nếu không có mapping platform đã GET xác minh, dừng với `CATEGORY_NEEDS_REVIEW`; không gán mặc định `Tẩy Rửa Sinh Học`, không tạo category mới. Sau mỗi POST/schedule, GET phải xác nhận đúng category ID/name và chỉ một category expected.
10. Tạo `DRAFT.md`, `DRAFT_BODY.html`, `OUTLINE_FINAL.md`, `IMAGE_BRIEF.md`, `IMAGE_MANIFEST.md` và `image_diversity_check` với `<p>`, `<h2>`, `<h3>`, `<ul><li>`, `<figure>`, `<strong>`, `<a>`, không chèn H1 trùng WP Title.

**Đầu ra:** `DRAFT.md`, `DRAFT_BODY.html`, `CLAIMS_AND_SOURCES.md`.

## BƯỚC 7 — QA CÓ VÒNG TỰ SỬA

1. Chuyển HTML/Markdown thành **văn bản hiển thị**, loại tag/cú pháp URL, chuẩn hóa NFC và whitespace, `visible_character_count = len(text)`.
2. **Đạt từ 1.900 đến 2.100 từ hiển thị**, mục tiêu khoảng 2.000 từ; không dùng số ký tự để thay thế. Ghi số từ, số đoạn và đoạn dài nhất.
3. Kiểm tra `Mã bài`, keyword trong ít nhất một subheading, URL đã Publish, góc khác biệt, câu chữ không gần trùng, SEO/GEO/5C, TOC, 4 H2 × 2 H3, CTA/Kết luận, 4 ảnh/Featured/ALT/Caption/license/placement, **image_diversity_check**, **ít nhất 1 internal link same-site**, category mapping và readback, link đích tối đa 1 lần, anchor/rel hợp lý.
4. Nếu lỗi nội dung có thể sửa: tự sửa và kiểm tra lại; không báo PASS chỉ vì đã chạy unit test.
5. Gắn `READY_FOR_REVIEW` khi đạt Writer QA; nếu thiếu anchor hợp lý/khả năng WP hoặc nghi vấn spam, gắn `ANCHOR_NEEDS_REVIEW`/`REVIEW_NEAR_DUPLICATE` và dừng bước ghi.

**Đầu ra:** `QA_REPORT.md` có các tiêu chí PASS/FAIL/NOT_VERIFIED; `visible_character_count` thực tế; đoạn anchor và vị trí; nguồn/bằng chứng.

## BƯỚC 8 — GHI LOG EXCEL, BÀN GIAO DRAFT (CHƯA PUBLISH)

1. Cập nhật **đúng hàng `WP`** theo Mã bài + đợt chạy, giữ A–F như ảnh mẫu. Điền G/H keyword, I góc nhìn, J trạng thái, L số từ hiển thị, M anchor, N rel, O tháng.
2. Trước khi có Publisher thực, `D – BACKLINK` để trống vì chưa tồn tại link WordPress. **Ngay sau khi Publisher tạo Draft và GET readback, phải lấy URL Draft/editor/preview thực tế từ API và điền vào D** để người dùng mở kiểm tra. Không ghi URL phỏng đoán; `B – THỜI GIAN` vẫn để trống tới khi bài được Publish công khai.
3. Tạo `PUBLISHER_HANDOFF.json` với Post ID đích trên fuwa.com.vn, URL thật, body, title, anchor/rel, checksum, QA và đối tượng WP.com.
4. Mỗi hàng instance trạng thái `READY_FOR_REVIEW` yêu cầu người kiểm tra; người dùng có thể duyệt tạo Draft trước. Không coi `CHỌN VIẾT=YES` là chấp thuận Publish. Sau Draft readback, cập nhật `DRAFT_CREATED`, WP Post ID và link thực tế vào Excel.

**Đầu ra:** Excel đã cập nhật và file handoff.

## BƯỚC 9 — TÙY CHỌN: WP.COM PUBLISHER TẠO DRAFT THẬT

**Chỉ thực hiện khi người dùng phê duyệt một thao tác tạo/sửa Draft và Publisher đã qua kiểm thử thật riêng.**

1. Preflight: OAuth đúng site ID `256101379`, quyền bài viết, bài nguồn Publish, QA PASS, 4 media đạt QA, category đã resolve, internal link đã xác minh, không trùng title/slug/URL, đối chiếu ownership/existing draft, opt-in phạm vi cụ thể.
2. Gửi thao tác ghi qua **WP.com API chính thức** ở trạng thái Draft; upload/attach media, gán `categories` và `featured_image` theo operation đã được phép; không tự nâng lên Publish, không dùng API `fuwa.com.vn` ghi nhầm website.
3. Sau timeout/response mơ hồ chỉ GET reconcile; không retry mù. GET readback xác minh Post ID, status Draft, title, content, URL đích/anchor/rel, internal link, category, 4 figure, Featured Image, ALT và Caption.
4. Ghi `K – WP POST ID`, trạng thái `DRAFT_CREATED` **chỉ sau readback**. **Lấy URL Draft/editor/preview thực tế và điền D – BACKLINK ngay sau readback**; B vẫn trống đến khi Publish công khai.
5. Nếu chưa có Publisher ghi thật hoặc thiếu opt-in: dừng tại `READY_FOR_REVIEW`, báo rõ **đang thiếu Publisher**, không báo đã tạo Draft.

**Bắt buộc đồng bộ sổ kiểm soát:** sau readback, Publisher phải cập nhật trực tiếp workbook người dùng đang theo dõi tại `Agent đi backlink SEO\\Quản lý backlink\\Quản lý backlink WP.xlsx`. Bản copy trong `outputs` chỉ là artifact/audit, không thay thế sổ chính. Cập nhật `WP` và `MONTHLY_ALLOCATION` trong cùng lần chạy; nếu ghi WordPress thành công nhưng ghi Excel lỗi thì trạng thái là `WRITEBACK_PENDING`, không được báo hoàn tất và scheduler phải dừng để reconcile.

**Đầu ra:** `WP_DRAFT_READBACK.json` khi có Draft thực.

## BƯỚC 9A — PRE-SCHEDULE TRỰC TIẾP TRÊN WORDPRESS.COM

**Mục tiêu:** hoàn tất việc nạp lịch Publish lên WordPress.com trong lúc máy/Codex đang bật; sau đó WordPress.com tự Publish theo giờ đã nhận.

1. Tải lại `MONTHLY_ALLOCATION.json`, loại các ngày đã qua và đối chiếu từng `instance_id` với readback/Excel. Không tạo lại instance đã có `WP POST ID`, `SCHEDULED_VERIFIED` hoặc đã GET reconcile.
2. Chỉ nhận package có `QA PASS`, target Agent 1 đã `publish` hoặc `TARGET_SCHEDULED` được GET xác minh, category/Featured/media/internal link/anchor/rel đã được khóa và `image_diversity_check` đạt.
3. Chọn batch tối đa 25–50 instance để giảm phạm vi lỗi. Preflight theo `Campaign ID + Mã bài + instance number + slug`, kiểm tra chưa có Post cùng title/slug trên site `256101379`.
4. Tạo bài bằng API WordPress.com với payload bắt buộc: `status=future`, `date` ISO 8601 tương lai theo `+07:00`, `publicize=false`, title, body, slug, category và Featured Image đã được package duyệt. Không gửi `status=publish` trong bước này.
5. Sau mỗi POST, GET đúng Post ID để xác minh `status=future`, `date`, title, slug, target URL, anchor, rel, internal link, category, 4 media và Featured Image. Timeout hoặc response không rõ thì chỉ GET reconcile, không retry mù.
6. Khi readback đạt, ghi `SCHEDULED_VERIFIED`, WP Post ID, giờ schedule vào `WP`/`MONTHLY_ALLOCATION` của workbook chính. `D – BACKLINK` ghi URL kế hoạch theo slug để theo dõi; `B – THỜI GIAN` để trống vì bài chưa public. Không ghi editor URL hoặc `?p=ID` vào D như backlink.
7. Sau khi toàn bộ batch đạt, lưu manifest batch và checksum. WordPress.com tự Publish dù máy tắt. Bước monitor sau Publish sẽ GET trạng thái public và thay D bằng permalink public, điền B/T; nếu chưa monitor thì không báo `PUBLISHED_VERIFIED`.
8. Nếu thiếu package QA, không thể xoay vòng ảnh theo chính sách, category, token, quota hoặc readback, dừng đúng instance đó và ghi trạng thái (`IMAGE_POOL_EXHAUSTED`, `IMAGE_REUSE_REVIEW`, `CATEGORY_NEEDS_REVIEW`, `WRITEBACK_PENDING`, v.v.); không cố đủ quota bằng bài rỗng. Tái sử dụng ảnh đã được cấp quyền là hợp lệ khi manifest chứng minh không trùng nguyên bộ, Featured Image gần nhau không trùng và khoảng cách tái sử dụng đạt quy tắc.

**Đầu ra:** `SCHEDULE_BATCH_<batch-id>.json`, readback từng instance, workbook chính cập nhật `SCHEDULED_VERIFIED`.

## BƯỚC 10 — PUBLISH CÓ KIỂM SOÁT VÀ XÁC MINH BACKLINK

**Là chức năng được phép triển khai nhưng không tự kích hoạt.** Chỉ kích hoạt khi người dùng đã duyệt nội dung, cấp quyền thao tác và hệ thống publisher đã kiểm thử. `PUBLISH` và `SCHEDULE` là hai thao tác khác nhau:

1. Đối chiếu `R – DUYỆT PUBLISH`, QA/angle, Post ID Draft, link target, site, category, Featured Image, internal link và current status; phê duyệt theo bài hoặc đợt có giới hạn rõ.
2. `SCHEDULE`: có thể chạy theo BƯỚC 9A bằng cách tạo mới trực tiếp với `status=future`, hoặc chuyển một Draft đã GET xác minh sang `future`. Ngày giờ phải tương lai, lấy từ monthly allocation/Content Plan, có timezone rõ, còn quota và cờ xác nhận đúng Campaign ID/Mã bài/instance; nếu lịch đã qua thì bỏ ngày đó và phân bổ lại, không giả vờ là Schedule.
3. `PUBLISH`: chỉ gửi `status=publish` khi người dùng yêu cầu rõ theo đúng Mã bài/Post ID; payload không được mặc định Publish và không Publish hàng loạt chỉ vì đủ keyword hoặc đến ngày.
4. Mỗi POST phải có GET readback; nếu timeout/response mơ hồ phải GET reconcile trước khi quyết định, tuyệt đối không retry mù.
5. GET xác minh URL bài WP.com công khai, HTTP status, status `publish`, thời gian, category, Featured Image, 4 media, internal link tới bài WP cùng category, link tới đúng URL fuwa.com.vn, anchor và rel đúng. Kiểm tra index/ranking không được tự suy đoán từ link đã tồn tại.
6. Khi Draft readback đạt, J là `DRAFT_CREATED`; khi Schedule readback đạt, J là `SCHEDULED_VERIFIED` và ghi giờ Schedule từ API trong `S – GHI CHÚ / QA` hoặc sheet `MONTHLY_ALLOCATION`. Với bài đã schedule, D ghi URL kế hoạch theo slug, không ghi editor URL/`?p=ID`; D chỉ trở thành permalink public sau Publish + GET. Cột `B – THỜI GIAN` vẫn để trống cho tới khi bài công khai. Sau Publish + readback đổi J thành `PUBLISHED_VERIFIED`, điền B/E/T. Người kiểm tra F được ghi đúng người thật sự duyệt.
7. Ghi lịch sử mỗi bài là một hàng; bài lặp Mã bài trong tháng khác thì thêm hàng mới, không ghi đè hay chạy vòng lặp tạo link máy móc.
8. Sau mỗi lần ghi, phải kiểm tra lại workbook nguồn: `WP POST ID`, `TRẠNG THÁI`, `BACKLINK`/permalink, thời gian Publish hoặc Schedule và số dòng `MONTHLY_ALLOCATION`. Thiếu một trong các trường này là lỗi quy trình, dù API readback đã PASS.
9. Các hàng có cùng `Mã bài` phải nằm liền nhau trong sheet `WP`, theo thứ tự thời gian/triển khai trong cùng nhóm. Khi thêm một backlink mới cho bài đã có, chèn ngay sau hàng cuối của cùng `Mã bài` và cập nhật lại `STT`; không để hàng mới ở cuối bảng làm tách nhóm.

**Đầu ra:** `PUBLISH_VERIFY.json`, Excel sổ backlink cập nhật đúng trạng thái, báo cáo số bài thật đã được xuất bản.

## 11. Quy tắc QA nghiệm thu chung

- `BLOCKED_SOURCE_PATH` nếu thư mục Content Plan người dùng chỉ định thiếu/chưa xác minh.
- `BLOCKED_TARGET_NOT_PUBLISHED` nếu bài FUWA3E chưa public hoặc URL chưa được xác minh.
- `REVIEW_NEAR_DUPLICATE` nếu chủ đề/giá trị giống bài chính hoặc bài WP khác.
- `NEEDS_REVISION` nếu bài không đạt 1.900–2.100 từ, thiếu cấu trúc, gượng ép hoặc sai chứng cứ.
- `IMAGE_NEEDS_REVIEW`/`MEDIA_NOT_VERIFIED` nếu thiếu 4 ảnh, Featured, ALT/Caption/license/placement hoặc chưa GET xác minh media trên Draft.
- `CATEGORY_NEEDS_REVIEW` nếu category không khớp Content Plan/bài SEO gốc hoặc chưa có GET readback.
- `INTERNAL_LINK_NEEDS_REVIEW` nếu thiếu internal link same-site, bài đích chưa Publish, sai category hoặc URL chưa GET xác minh.
- `MONTHLY_PLAN_BLOCKED` nếu quota, phân bổ ngày, Campaign ID, nền tảng, Mã bài hoặc thời điểm không hợp lệ; không được tự làm tròn hoặc vượt quota.
- `ANCHOR_NEEDS_REVIEW` nếu anchor nguyên văn gây bất tự nhiên hoặc link có nguy cơ nhằm thao túng thứ hạng.
- `READY_FOR_REVIEW` = Writer/QA đạt, **chưa có bất kỳ bài trên WordPress.com được tạo**.
- `DRAFT_CREATED` = WordPress.com API Draft thật + GET readback.
- `SCHEDULED_VERIFIED` = WordPress.com API trả `status=future` + GET readback đúng thời gian lên lịch và quota instance.
- `PUBLISHED_VERIFIED` = trang WordPress.com công khai thật + link, internal link, category, Featured Image, media và thời gian đã GET kiểm chứng.

## 12. Ví dụ mã bài (minh họa, không phải URL/Post thật)

```
Mã bài: POST-001
Từ khóa chính lấy từ Content Plan: eco enzyme fuwa3e
Bài SEO gốc: Eco Enzyme là gì? Thành phần, quá trình lên men và ứng dụng
Góc bài WP: Những điều dễ hiểu sai về Eco Enzyme và các loại enzyme sinh học
URL bài gốc: [CODEx phải lấy qua WordPress fuwa.com.vn và xác minh; KHÔNG TỰ ĐIỀN]
Link WP mới: [điền URL Draft/editor/preview ngay sau Draft readback; thay bằng permalink sau Publish]
QA độ dài: khoảng 2.000 TỪ hiển thị (1.900–2.100)
Anchor yêu cầu: eco enzyme fuwa3e (một lần nếu thật sự tự nhiên)
```

**Điều kiện chạy tự động/pre-schedule:** scheduler có thể đọc các instance đã QA PASS và monthly allocation được phê duyệt, nhưng chỉ được gọi Publisher với đúng Campaign ID, Mã bài/instance, quota còn lại, category, Featured Media, internal link và cờ xác nhận đã lưu. Scheduler phải khóa chống chạy trùng, dừng khi thiếu quyền/QA/readback/quota hoặc gặp timeout, ghi audit trail và không tự tạo nội dung vô giá trị chỉ để lấp lịch. Ưu tiên nạp các bài `future` lên WordPress.com theo batch trước khi máy tắt; không yêu cầu Automation local thức dậy đúng thời điểm Publish. Bộ workflow không tự kích hoạt cron vô hạn khi chưa có cấu hình lịch và giới hạn kênh.

## BƯỚC 13 — ONE-PROMPT FULL-CAMPAIGN EXECUTION

### 13.1. Khi nào một prompt được coi là lệnh chạy toàn bộ

Nếu người dùng yêu cầu “làm đủ X backlink”, “lên lịch hết”, “lên lịch nốt phần còn lại” hoặc “thực hiện monthly campaign”, Agent 2 phải coi đó là một lệnh end-to-end cho đúng Campaign ID và monthly override đã lưu. Không yêu cầu người dùng gửi thêm prompt cho từng Mã bài, từng bài, từng batch hoặc từng lần cập nhật Excel.

### 13.2. Luồng bắt buộc không dừng ở số package hiện có

1. Đọc lại đầy đủ Skill, Quy trình, Content Plan Agent 1, target registry, allocation và workbook chính. Tính `requested_total`, quota từng Mã bài, quota ngày, số đã hoàn tất và số `PLANNED` còn lại.
2. Với mọi instance `PLANNED` chưa có package, Writer tự tạo package mới: research target, chọn angle khác, viết 1.900–2.100 từ, 4 H2 × 2 H3, internal link, category, anchor/rel, 4 media, Featured và toàn bộ hồ sơ QA. **Không được kết thúc với lý do “chưa có package”; package còn thiếu là công việc phải thực hiện trong cùng chiến dịch.**
3. Ảnh không vuông phải crop 1:1 an toàn; ảnh vượt 100 KB phải resize/nén lặp và kiểm tra lại. Writer tự tạo file phái sinh, manifest và checksum. Chỉ khi file phái sinh đạt kỹ thuật và visual review mới cho package PASS. Tái sử dụng ảnh được phép theo `IMAGE_REUSE_ROTATION`, không lặp nguyên bộ, không trùng Featured trong cửa sổ gần và không lặp quá giới hạn placement.
4. QA FAIL nhưng có thể sửa thì Writer tự sửa và chạy lại; chỉ giữ trạng thái chặn cho lỗi thật sự không thể tự giải quyết. Một instance lỗi không được làm mất các instance độc lập khác; ghi lỗi riêng, tiếp tục batch còn lại.
5. Nạp lên WordPress.com theo batch 25–50 bài, bắt buộc `status=future`, GET readback từng Post ID và writeback trực tiếp vào workbook chính sau mỗi bài. Khi timeout/response mơ hồ, GET reconcile trước, không retry mù.
6. Sau mỗi batch, kiểm tra lại allocation và workbook, giữ các backlink cùng Mã bài liền nhau, khóa idempotency và tự chuyển sang batch tiếp theo. Không hỏi lại người dùng giữa các batch khi monthly campaign đã được phê duyệt.
7. Chỉ kết luận `COMPLETE` khi số instance `PUBLISHED_VERIFIED` cộng `SCHEDULED_VERIFIED` đúng bằng `requested_total`, mọi instance có Post ID/readback và workbook chính đã đồng bộ. Nếu chưa đạt, kết luận phải là `INCOMPLETE`, nêu chính xác `done`, `remaining`, `blocked`, nguyên nhân và hành động tiếp theo; không dùng từ “đã hoàn tất”.

### 13.3. Phạm vi mặc định của lệnh “lên lịch hết”

“Lên lịch hết” nghĩa là Writer + Image Pipeline + QA + Publisher Schedule cho toàn bộ instance còn thiếu của monthly campaign; payload WordPress.com dùng `status=future` và máy người dùng không cần bật khi tới giờ Publish. Đây không phải lệnh Publish ngay. Một phê duyệt theo campaign của người dùng áp dụng cho đúng Campaign ID/quota/danh sách Mã bài đã lưu, không cần phê duyệt từng bài.

Chỉ được dừng toàn bộ chiến dịch khi thiếu OAuth/quyền, target registry hoặc Content Plan mâu thuẫn, workbook không thể ghi/reconcile, quota sai, hoặc WordPress trả lỗi không thể xác minh. Khi một bài riêng lẻ lỗi QA hoặc lỗi write đã được cô lập, tiếp tục các bài còn lại và ghi audit trail.

Prompt mẫu:

`Thực hiện trọn monthly campaign <Campaign ID> theo MONTHLY_ALLOCATION hiện tại; tự viết và QA mọi package còn thiếu, crop/nén và xoay vòng ảnh theo Skill, schedule toàn bộ instance còn PLANNED bằng status=future, GET xác minh từng bài, cập nhật workbook chính sau mỗi bài, tự chạy hết các batch và chỉ báo COMPLETE khi đủ quota.`
