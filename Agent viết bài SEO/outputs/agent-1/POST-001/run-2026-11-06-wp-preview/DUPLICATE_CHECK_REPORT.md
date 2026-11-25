# WordPress Production Draft Preview Report

- Requested article: `POST-001`
- Draft source: `outputs\agent-1\POST-001\run-2026-11-05-v1.1\DRAFT.md`
- Credentials: not included in this report

## QA warnings preserved

- `NEEDS_FOCUS_KEYWORD_VERIFICATION`
- `INTENT_OVERLAP_WARNING`
- `REVIEW_NEAR_DUPLICATE`
- `IMAGE_NEEDS_REVIEW`
- Draft preview is not `READY_FOR_PUBLISHER`; no Rank Math metadata or Media was applied.

## Preflight

- Result: `PASSED`
- Checks: `{"api_root_http": 200, "authenticated_user": {"id": 10095, "role": ["author"], "edit_posts": true}, "posts_options_http": 200, "category": {"id": 679, "name": "Eco Enzyme", "slug": "eco-enzyme"}, "duplicate_check": {"slug": "eco-enzyme-fuwa3e-thanh-phan", "exact_title": "Eco Enzyme FUWA3E là gì? Hiểu đúng về vỏ dứa và thành phần làm sạch", "matches": [{"id": 21115, "status": "draft", "slug": "eco-enzyme-fuwa3e-thanh-phan", "edit_url": "https://fuwa.com.vn/wp-admin/post.php?post=21115&action=edit"}]}}`

## Result

- Result: `WP_DRAFT_EXISTS`
- Existing match: `[{"id": 21115, "status": "draft", "slug": "eco-enzyme-fuwa3e-thanh-phan", "edit_url": "https://fuwa.com.vn/wp-admin/post.php?post=21115&action=edit"}]`
- No POST was sent.
