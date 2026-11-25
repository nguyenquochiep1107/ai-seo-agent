# MEDIA_UPLOAD_BLOCKER — POST-001 — RESOLVED

- Endpoint: `https://public-api.wordpress.com/rest/v1.1/sites/256101379/media/new`
- Method: `POST multipart/form-data`
- Initial attempt HTTP status: `403`
- Initial error code: `unauthorized`
- Token/secret: không ghi nhận trong file.

Đã reauthorize cùng OAuth app với scope tối thiểu `sites posts media`, không dùng `global`. Sau đó 4 media upload thành công HTTP 200 và Draft 2394 đã được update/readback; không Publish.
