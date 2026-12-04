---
name: com-capcut
description: Dựng bản nháp CapCut cho COM Design từ video gốc - bóc lời tiếng Việt bằng Whisper ngay trên máy, biên tập phụ đề, chuyển video iPhone sang dọc 1080x1920, tạo dự án CapCut có video và phụ đề rồi đưa thẳng vào CapCut để Giám đốc chỉnh tiếp. Dùng khi được giao làm video bằng CapCut, "đưa vào CapCut", "làm bản nháp CapCut", "phụ đề CapCut", hoặc cần cài, sửa MCP CapCut (VectCutAPI) trên máy Windows. Không dùng khi chỉ cần xuất thẳng MP4 bằng FFmpeg (dùng com-video-edit).
---

# Bản nháp CapCut cho COM Design

Kết quả của skill là **một dự án CapCut** (video + phụ đề, khung 9:16) nằm sẵn trong CapCut của Giám đốc, không phải file MP4. Muốn xuất MP4 ngay thì dùng `com-video-edit`.

Bộ công cụ chạy trên máy Windows của Giám đốc, gồm:
- **MCP CapCut** (VectCutAPI + `scripts/com_ext.py`): 14 tool, cài vào Claude Desktop dưới dạng Extension `mcpb/capcut-vectcut.mcpb`.
- **Script dự phòng** cho môi trường có shell (Codex, Claude Code): `scripts/transcribe_vi.py`, `scripts/build_draft.py`.

Thư mục làm việc cố định: `Documents\ClaudeTools` (VectCutAPI ở `ClaudeTools\VectCutAPI`, video đặt trong `ClaudeTools\media`).

## 1. Cài đặt (một lần mỗi máy)

1. Nhấp đúp `scripts/CAI-DAT.cmd`. Script cài Python/Node/FFmpeg nếu thiếu (khi đó chạy lại lần nữa), tải VectCutAPI đúng commit đã kiểm tra, cài thư viện + faster-whisper, gắn `com_ext.py`, cài `capcut-cli`, rồi in "MCP co 14 tool".
2. Claude Desktop → Settings → Desktop app → **Extensions** → kéo `Documents\ClaudeTools\capcut-vectcut.mcpb` vào → Install. Extension "CapCut (VectCutAPI)" phải hiện **Running**.

Claude Desktop cài từ **Microsoft Store không đọc MCP trong `claude_desktop_config.json`**; luôn cài bằng `.mcpb`. Lần đầu bóc lời sẽ tải model Whisper khoảng 1,6 GB.

## 2. Quy trình mỗi video

Video phải nằm trên máy Giám đốc (nhờ đặt vào `ClaudeTools\media`). Không chép video qua cầu nối tệp nếu tránh được: lần thử 04/12/2026 cầu nối đã chèn metadata vào đầu tệp video và làm hỏng tệp (xem `references/loi-thuong-gap.md`).

| Bước | Tool MCP | Ghi chú |
|---|---|---|
| 1. Chuẩn hóa | `normalize_video` | Video iPhone lưu 1920x1080 + cờ xoay; luôn chuyển sang 1080x1920 trước khi dựng, không thì CapCut hiển thị nằm ngang. Không sửa tệp gốc. |
| 2. Bóc lời | `transcribe_vi` | Trả về `.srt` và nội dung. ~1 phút cho video 1 phút. |
| 3. Biên tập phụ đề | (tự làm) | Viết hoa đầu câu, ngắt theo ý, ≤ 40 ký tự/dòng, bỏ đoạn lặp vô nghĩa cuối video (Whisper hay sinh "ừ ừ ừ"), sửa thuật ngữ (MDF, acrylic, An Cường...). Ghi rõ chỗ đoán cho Giám đốc kiểm. Lưu thành `<ten>_final.srt`. |
| 4. Tạo bản nháp | `create_draft` (1080x1920) | |
| 5. Thêm video | `add_video` | Truyền `duration` = độ dài video, `end` = độ dài. |
| 6. Thêm phụ đề | `add_subtitle` | `font: Inter_Black`, `bold: true`, `border_width: 40`, `transform_y: -0.55`. Chữ ngang là mặc định nhờ `com_ext`. |
| 7. Lưu | `save_draft` | `project_name` = `MaNhiemVu_mo-ta`; tự đưa vào thư mục dự án CapCut. |
| 8. Kiểm tra | `check_draft` | **Bắt buộc**: `save_draft` vẫn báo success khi thiếu tệp media. `ok` phải là true, `missing_files` rỗng, `vertical_texts` = 0. |

Nếu một lệnh `add_*` báo lỗi giữa chừng, nó có thể đã ghi một phần vào bản nháp: tạo bản nháp mới, đừng thêm tiếp vào bản cũ.

Không có MCP nhưng có shell trên máy (Codex, Claude Code): chạy bằng Python trong venv của VectCut:

```
%USERPROFILE%\Documents\ClaudeTools\VectCutAPI\.venv\Scripts\python.exe transcribe_vi.py VIDEO OUT.srt
%USERPROFILE%\Documents\ClaudeTools\VectCutAPI\.venv\Scripts\python.exe build_draft.py VIDEO SRT TEN_DU_AN
```

`build_draft.py` tự chuẩn hóa video, dựng và đưa bản nháp vào CapCut.

## 3. Bàn giao

- Báo: tên dự án trong CapCut, độ dài, số dòng phụ đề, những chỗ phụ đề đoán cần Giám đốc xem lại.
- Nhắc: không cần mở CapCut trước; nếu CapCut đang mở thì đừng mở đúng dự án đang được sửa. CapCut 9.9 có thể tự tắt ở lần mở đầu một bản nháp mới, mở lại là vào được.
- Sửa dự án đã có trong CapCut (đổi chữ, tốc độ, âm lượng, cắt short): dùng skill `capcut-edit` (lệnh `capcut.cmd` trong PowerShell), đóng dự án đó trong CapCut trước.

## Giới hạn

- Không đăng video lên mạng xã hội; không dùng nhạc, hình chưa rõ quyền; không thêm giá, tiến độ, lời hứa ngoài lời thoại gốc.
- Video có mặt khách hàng, nhà riêng, biển số xe: hỏi Giám đốc trước khi dùng công khai.
- Mỗi bản nháp chép nguyên video vào `VectCutAPI\dfd_cat_*` (~70 MB/phút). Xóa bản nháp thử khi không dùng; không xóa thư mục mà dự án CapCut đang trỏ tới.

## Đã kiểm thử

04/12/2026, chạy thật trên máy Giám đốc (Windows 11, CapCut 9.9.0, Claude Desktop bản Store): bóc lời 42 giây video trong 36 giây; dựng dự án qua MCP (video + 14 dòng phụ đề, khung 9:16), CapCut mở được; 11 tool gốc chạy được (trừ `add_sticker` chưa thử); 3 tool `com_ext` chạy đúng trên môi trường thử. Chưa chạy quy trình skill-creator (chưa có `evals/`).
