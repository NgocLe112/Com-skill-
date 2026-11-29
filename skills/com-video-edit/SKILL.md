---
name: com-video-edit
description: Dựng video ngắn cho COM Design (TikTok, Reels, YouTube Shorts) bằng FFmpeg - cắt khoảng im lặng, gắn phụ đề tiếng Việt có dấu, chuẩn âm lượng -14 LUFS, chuyển sang khung dọc 1080x1920 nền mờ, đặt logo. Dùng khi được giao edit, cắt, làm phụ đề hoặc xuất video dọc từ một tệp video có sẵn.
---

# Edit video COM Design

Một script duy nhất `scripts/com_video.py`, chỉ cần **Python 3.8+ và FFmpeg**, không cần mạng.
Dùng được trên Claude, ChatGPT (môi trường chạy Python), Codex/Claude Code trên máy Giám đốc.

## Quy trình

1. **Kiểm tra môi trường:** `python scripts/com_video.py check`.
   Thiếu FFmpeg thì báo cách cài (script tự in lệnh cài cho Windows, macOS, Ubuntu). Không tự cài phần mềm lên máy Giám đốc khi chưa được đồng ý.
2. **Nhận video gốc:** chỉ làm trên bản sao. Không sửa, ghi đè hay xóa tệp gốc.
3. **Phụ đề (nếu cần):** cần tệp `.srt` UTF-8.
   - Có sẵn lời thoại hoặc kịch bản: tự soạn `.srt` theo mốc thời gian.
   - Cần bóc lời tự động: xem `references/phu-de-tu-dong.md`.
4. **Dựng:**
   ```
   python scripts/com_video.py edit VIDEO_GOC.mp4 -o KET_QUA.mp4 --cut-silence --srt phu_de.srt --vertical --loudnorm --logo logo.png
   ```
   | Tùy chọn | Tác dụng |
   |---|---|
   | `--cut-silence` | cắt các đoạn im lặng ≥ 0,6 giây (chỉnh `--min-silence`, `--noise`, `--margin`) |
   | `--srt` | gắn phụ đề tiếng Việt, font Inter đi kèm, tự dời mốc khi đã cắt im lặng |
   | `--vertical` | xuất 1080x1920; video ngang được đặt giữa, nền là chính video làm mờ |
   | `--loudnorm` | chuẩn âm -14 LUFS (mức các nền tảng video ngắn dùng) |
   | `--logo` | ảnh PNG trong suốt đặt góc trên phải (`--logo-width`, mặc định 220px) |
   | `--font-size` | cỡ chữ phụ đề, mặc định 13 |
5. **Kiểm tra kết quả trước khi bàn giao:**
   - Đọc JSON script in ra: thời lượng trước/sau, các đoạn được giữ, kích thước.
   - Trích 1-2 khung hình (`ffmpeg -ss 2 -i KET_QUA.mp4 -frames:v 1 khung.png`) và xem: chữ có dấu đúng, không bị che, logo không đè nội dung.
   - Nếu cắt im lặng làm mất chữ đầu/cuối câu: tăng `--margin` (vd 0.25) hoặc giảm `--noise` (vd -40).
6. **Bàn giao:** đặt tên `MaNhiemVu_mo-ta_v1.mp4`, lưu vào `08 - Edit video/OUTPUT` trên Drive, ghi kết quả vào TASKS/LOGS của CONTROL CENTER.

## Quy tắc

- Không đăng video lên mạng xã hội. Đăng bài là việc của phòng 06 và cần Giám đốc duyệt.
- Không dùng nhạc, hình ảnh có bản quyền khi chưa rõ quyền sử dụng.
- Không thêm chữ, số liệu, lời hứa (giá, tiến độ) mà video gốc hoặc Giám đốc không cung cấp.
- Video có khách hàng, nhà riêng, biển số xe: hỏi Giám đốc trước khi dùng công khai.

## Đã kiểm thử

29/11/2026 (Claude): video mẫu 12s → 7,6s, giữ đúng 3 đoạn có tiếng; phụ đề tiếng Việt có dấu hiển thị đúng; video ngang 16:9 chuyển sang 1080x1920; logo đặt đúng góc; âm lượng đo được -14,2 LUFS.
