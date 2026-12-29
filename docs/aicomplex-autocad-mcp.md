# AICOMPLEX AutoCAD MCP 1.0.1 — hướng dẫn cài đặt COM

Đây là MCP local của AICOMPLEX, không phải skill hay plugin AutoCAD. Server giao tiếp stdio với AI và điều khiển AutoCAD qua Windows COM/ActiveX. Cần Windows, AutoCAD đầy đủ 2020 trở lên (không phải LT), AutoCAD đang chạy cùng quyền với client.

- Gói nguồn cần có: `aicomplex-autocad-mcp-source-1.0.1.zip` (nhận từ tác giả/nguồn được phép).
- SHA-256 của bản COM đã kiểm tra: `564c3bcccdf9c4e0545e82151f8012a10be6598764a6202bc0316ed2fd94a7f5`.
- Bản gốc: AICOMPLEX. Repo này chỉ chia sẻ hướng dẫn cài đặt do COM soạn; không chứa mã nguồn hoặc ZIP của tác giả vì chưa xác minh giấy phép phân phối lại.

## Chuẩn bị chung

1. Dùng UV chính thức (<https://docs.astral.sh/uv/getting-started/installation/>). Giải nén gói được phép vào một thư mục cố định, ví dụ `C:\Users\YOUR_USER\aic-autocad-mcp`.
2. Kiểm tra đúng thư mục có `pyproject.toml`, `uv.lock`, `src/server.py`. Dùng `uv sync --frozen --directory "C:\Users\YOUR_USER\aic-autocad-mcp"` để tạo môi trường theo lockfile. Python yêu cầu >=3.11 và <3.14.
3. Tránh ghi đè cấu hình MCP đang có. Giữ AutoLISP tắt mặc định.

## Codex local

Thêm riêng đoạn sau vào config.toml của Codex (thay YOUR_USER bằng tên thư mục người dùng thực tế):

```toml
[mcp_servers.autocad]
command = 'C:\Users\YOUR_USER\.local\bin\uv.exe'
args = ["run", "--frozen", "--directory", 'C:\Users\YOUR_USER\aic-autocad-mcp', "src/server.py"]
startup_timeout_sec = 60

[mcp_servers.autocad.env]
AIC_CAD_ALLOW_LISP = "false"
PYTHONUTF8 = "1"
```

## Claude Code / Antigravity local

Khai báo MCP stdio tên `autocad` với command, args và env tương ứng trong cấu hình MCP của client (giữ nguyên các server cũ):

```json
{
  "mcpServers": {
    "autocad": {
      "command": "C:\\Users\\YOUR_USER\\.local\\bin\\uv.exe",
      "args": ["run", "--frozen", "--directory", "C:\\Users\\YOUR_USER\\aic-autocad-mcp", "src/server.py"],
      "env": {"AIC_CAD_ALLOW_LISP": "false", "PYTHONUTF8": "1"}
    }
  }
}
```

## Kiểm thử

- Mở phiên AI mới; xác minh danh sách 8 nhóm công cụ: drawing, layer, entity, annotation, block, view, arch, system (61 thao tác tổng cộng).
- Mở AutoCAD và một bản vẽ thử riêng; gọi system/status rồi drawing/info, chỉ đọc trước. Chỉ lưu/sửa bản vẽ khi người dùng yêu cầu.
- Trong môi trường cloud không có AutoCAD Windows đang chạy, MCP này không trực tiếp vẽ được.
- COM đã kiểm tra handshake MCP 1.0.1 và liệt kê 8 nhóm công cụ. Kiểm thử bản vẽ thật cần AutoCAD hoạt động; không tuyên bố thành công vẽ nếu chưa thử.
