# sketchup-nha-pho — Khánh Nguyễn AI

Bản nguồn do Khánh Nguyễn AI chia sẻ; chủ kho xác nhận có quyền đăng lại. Không bổ sung giấy phép mới cho gói gốc.

- [Gói ZIP gốc](../dist/sketchup-nha-pho.zip), giữ nguyên từng byte; SHA-256: `1ebf830f707e29a482a6dbc28ec27d6b98585c514bc71a7db3f6a564e88dd242`.
- [Thư mục skill (4 tệp gốc)](../skills/sketchup-nha-pho/).
- [ZIP tương thích Claude](../dist-claude/sketchup-nha-pho.zip): chỉ rút gọn mô tả YAML dưới 200 ký tự, không thay đổi quy trình hay tài liệu.

## Cài và sử dụng

- Claude: tải ZIP tương thích vào Skills; Claude Code có thể cài thư mục `sketchup-nha-pho` trong thư mục skills của ứng dụng.
- Antigravity/Codex: dùng thư mục nguồn hoặc giải nén ZIP gốc, đặt đúng thư mục Agent Skills của ứng dụng. Cài song song; không ghi đè các skill SketchUp hiện có.
- Gọi `sketchup-nha-pho` để dựng hoặc chỉnh sửa theo bản vẽ. Cần SketchUp Desktop và MCP có các công cụ phù hợp với `references/mcp-workflow.md`; kiểm tra kết nối trước khi dựng. Gói không chứa MCP, không thay thế connector SketchUp Cloud. Chỉ kiểm tra cấu trúc skill, chưa nghiệm thu mô hình thực tế.
