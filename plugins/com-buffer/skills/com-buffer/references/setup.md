# Kết nối miễn phí

Ưu tiên MCP chính thức (OAuth): endpoint `https://mcp.buffer.com/mcp`, Streamable HTTP. DCR được công bố tại `https://mcp.buffer.com/.well-known/oauth-authorization-server`; issuer `https://auth.buffer.com`, PKCE S256. Host quản lý OAuth và refresh token. Bật các scope account:read, posts:read, posts:write, offline_access; không xin scope không cần.

Gói Free: tối đa 3 channel, 10 bài đang chờ/channel, 1 API key, 1.000 request/channel/30 ngày tối đa 3.000. MCP và API dùng chung quota; đọc quota trả về, dừng theo Retry-After, không polling liên tục. Tài liệu giới hạn được kiểm tra 2026-12-08; luôn đọc quota tài khoản thực khi kết nối.

HomePC: cài plugin bằng trình quản lý plugin của Codex, hoặc `codex mcp add buffer --url https://mcp.buffer.com/mcp` rồi OAuth qua host. Không tạo thêm kết nối trùng nếu plugin đã cung cấp Buffer. Cloud: cài plugin vào tài khoản, kết nối OAuth trong host. Không đặt endpoint localhost hoặc tunnel phụ thuộc HomePC.

## API trực tiếp

GraphQL `https://api.buffer.com`, header Authorization Bearer. Upload `https://uploads.buffer.com/uploads`, tus 1.0.0. API key cần scope account:read, posts:read, posts:write, assets:read, assets:write. Chỉ xin key nếu OAuth MCP không đủ cho chuyển video. Nhập bằng password field của host hoặc terminal `getpass`; tuyệt đối không yêu cầu dán vào chat.

CLI dùng `BUFFER_API_KEY` và `GOOGLE_ACCESS_TOKEN` từ secret store. Nếu thiếu, chỉ có `--prompt-secrets` mới mở nhập ẩn, bắt buộc terminal tương tác. Không lưu key xuống file. Google token cần Drive readonly và Sheets write, hết hạn thì cấp lại qua OAuth an toàn; CLI không phải dịch vụ refresh token. Google Drive/Sheets connector của ChatGPT là đường Cloud ưu tiên và không cần xuất token ra ngoài.

`COM_BUFFER_CONFIG` trỏ tới file JSON riêng ngoài Git với các trường: spreadsheet_id, source_folder_id, organization_id, ledger_sheet (mặc định COM_BUFFER_LEDGER), free_plan_verified (boolean). Đây là dữ liệu triển khai, không cần đưa ID nội bộ lên kho công khai. Đọc live CONFIG và get_account để xác minh; boolean không thay kiểm tra gói.

## Tài liệu chính thức

- https://developers.buffer.com/guides/integrations/mcp.md
- https://developers.buffer.com/guides/integrations/chatgpt.md
- https://developers.buffer.com/guides/hosting-media.md
- https://developers.buffer.com/reference.md
- https://developers.buffer.com/guides/api-limits.md
- https://buffer.com/pricing
