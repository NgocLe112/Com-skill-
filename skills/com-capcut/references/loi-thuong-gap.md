# Lỗi đã gặp khi dựng CapCut (04/12/2026) và cách xử lý

| Triệu chứng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Phụ đề thành một cột dọc, mỗi chữ một dòng | VectCut `add_subtitle_impl` mặc định `vertical=True` (`typesetting: 1`) | `com_ext.py` đặt mặc định ngang. Không có `com_ext`: truyền `vertical: 0`. `check_draft` báo `vertical_texts`. |
| `add_subtitle` lỗi `font_type ... not associated with a value` | Thư viện lỗi khi không chỉ định font | Luôn truyền `font` (vd `Inter_Black`); `com_ext` tự điền. |
| `invalid literal for int() ... 'false'` | Tham số không khai báo bị chuyển thành chữ | `com_ext` chuyển `"false"/"0"` thành bool. Sau lỗi này tạo bản nháp mới (bản cũ đã bị ghi một phần). |
| Video nằm ngang trong khung dọc | iPhone lưu 1920x1080 + cờ xoay -90 | `normalize_video` trước khi `add_video`. |
| `save_draft` báo success nhưng thiếu ảnh/video | Tệp nguồn không tồn tại, thư viện bỏ qua lỗi tải | Luôn gọi `check_draft` sau khi lưu. |
| CapCut tự tắt khi mở dự án mới | CapCut 9.x tự tạo `Timelines/` từ bản nháp cũ ở lần mở đầu | Mở lại CapCut, dự án vào được. |
| MCP không hiện trong Claude Desktop | Claude bản Microsoft Store không đọc `claude_desktop_config.json` | Cài bằng Extension `.mcpb`. |
| Tệp video chép sang máy bị hỏng (dài thêm vài KB, giải mã lỗi) | Cầu nối tệp chèn khối metadata vào đầu tệp MP4/MOV | Để Giám đốc tự đặt video vào máy. Nếu buộc phải chép: chia nhỏ, đảo bit (XOR) phần đầu, ghép lại trên máy và so SHA-256. |
| `transcribe` lỗi `open() got an unexpected keyword argument 'metadata_errors'` | Thư viện `av` bản mới không hợp faster-whisper | Giải mã âm thanh bằng FFmpeg rồi đưa mảng số vào Whisper (đã làm trong `transcribe_vi`). |
| `capcut --version` báo scripts bị tắt | PowerShell chặn tệp `.ps1` | Gõ `capcut.cmd`, hoặc `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| Tải model Whisper bị chặn | Môi trường đám mây chặn huggingface.co | Bóc lời trên máy Giám đốc. |
