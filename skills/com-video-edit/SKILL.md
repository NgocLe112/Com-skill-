---
name: com-video-edit
description: Dựng và chỉnh video ngắn cho COM Design bằng script FFmpeg có sẵn - cắt khoảng im lặng/đoạn chết, gắn phụ đề tiếng Việt có dấu, chuẩn âm lượng -14 LUFS, chuyển video ngang sang khung dọc 9:16 (1080x1920) nền mờ, đặt logo góc. Dùng skill này mỗi khi được giao edit, cắt, rút gọn, làm phụ đề, "làm video TikTok/Reels/Shorts", chuyển video sang dọc, làm to/đều tiếng, hoặc chuẩn bị video công trình, video giới thiệu để đăng - kể cả khi người giao việc không nhắc tên skill. Không dùng cho việc chỉ viết kịch bản hay caption (không có tệp video).
---

# Edit video COM Design

Mọi việc dựng đi qua một script: `scripts/com_video.py`. Nó chỉ cần **Python 3.8+ và FFmpeg**, không cần mạng, nên Claude, ChatGPT (môi trường chạy Python) và Codex/Claude Code trên máy Giám đốc đều chạy ra cùng một kết quả. Dùng script thay vì tự viết lệnh FFmpeg: lệnh tự viết dễ lệch phụ đề khi cắt, sai font tiếng Việt hoặc quên chuẩn âm.

## 1. Kiểm tra môi trường

```
python scripts/com_video.py check
```

- Có FFmpeg và font: làm tiếp.
- Thiếu FFmpeg: báo người giao việc lệnh cài mà script in ra (Windows `winget install Gyan.FFmpeg`, macOS `brew install ffmpeg`, Ubuntu `sudo apt install ffmpeg`). Không tự cài phần mềm lên máy Giám đốc khi chưa được đồng ý. Nếu môi trường của bạn không cài được, đề nghị chạy bằng Codex hoặc Claude Code trên máy Giám đốc.

## 2. Chọn tùy chọn theo yêu cầu

Đọc yêu cầu và bật đúng những gì được hỏi. Mỗi tùy chọn làm thay đổi video, nên không bật thêm thứ người ta không cần.

| Yêu cầu nghe như | Tùy chọn |
|---|---|
| "cắt chỗ im", "bỏ đoạn chết", "cho gọn", "rút ngắn" | `--cut-silence` |
| "phụ đề", "sub", "chữ chạy" + có tệp `.srt` | `--srt tep.srt` |
| "TikTok", "Reels", "Shorts", "dọc", "9:16" | `--vertical` (video đã dọc sẵn thì script chỉ đưa về 1080x1920, không thêm nền mờ) |
| "tiếng nhỏ", "lúc to lúc nhỏ", chuẩn bị đăng mạng xã hội | `--loudnorm` |
| "gắn logo", "đóng dấu thương hiệu" | `--logo logo.png` (PNG trong suốt; logo COM nằm trong skill `com-brand`). Cỡ logo tự tính bằng 20% cạnh ngắn của khung; chỉ đặt `--logo-width` khi người giao việc muốn to/nhỏ hơn |

Video để đăng TikTok/Reels/Shorts thường cần cả `--vertical --loudnorm`; nếu người giao việc không nói gì về phụ đề hay logo thì hỏi lại hoặc ghi rõ là chưa làm.

Lệnh đầy đủ:

```
python scripts/com_video.py edit VIDEO_GOC.mp4 -o KET_QUA.mp4 --cut-silence --srt phu_de.srt --vertical --loudnorm --logo logo.png
```

Tinh chỉnh cắt im lặng:
- `--min-silence 0.6`: chỉ cắt khoảng lặng dài hơn mức này (giây). Video nói chậm, có ngắt nghỉ tự nhiên thì tăng lên 0.8-1.0 để không bị giật.
- `--noise -35`: ngưỡng coi là im lặng (dB). Quay ở công trường ồn (máy trộn, khoan) thì hạ xuống -30 hoặc -28, nếu không tiếng ồn nền sẽ bị coi là "có tiếng" và không cắt được gì.
- `--margin 0.12`: giữ lại một chút trước/sau lời nói. Nếu mất âm đầu hoặc cuối câu thì tăng lên 0.25.

Phụ đề:
- Cần tệp `.srt` UTF-8. Có kịch bản hoặc lời thoại thì tự soạn `.srt` theo mốc thời gian của **video gốc**; script tự dời mốc khi đã cắt im lặng, nên không cần tính lại.
- Cần bóc lời tự động: xem `references/phu-de-tu-dong.md`.
- Font Inter (có đủ dấu tiếng Việt) đi kèm trong `assets/fonts`, nên chữ hiển thị giống nhau trên mọi máy. Cỡ chữ đổi bằng `--font-size` (mặc định 13).

## 3. Kiểm tra trước khi bàn giao

Script in ra JSON: thời lượng trước/sau, các đoạn được giữ, kích thước. Đọc nó, rồi xem tận mắt 1-2 khung hình:

```
ffmpeg -ss 2 -i KET_QUA.mp4 -frames:v 1 khung.png
```

Kiểm tra: kích thước đúng (1080x1920 nếu làm dọc), chữ có dấu đúng và không bị che, logo không đè lên nội dung chính, thời lượng sau cắt hợp lý (cắt quá 60% thường là ngưỡng im lặng sai). Lý do: video bàn giao sai sẽ bị đăng lên kênh công ty, sửa sau tốn công hơn nhiều so với xem một khung hình bây giờ.

## 4. Bàn giao

- Chỉ làm trên bản sao; không sửa, ghi đè hay xóa video gốc (video công trình thường không quay lại được).
- Đặt tên `MaNhiemVu_mo-ta_v1.mp4`, lưu vào `08 - Edit video/OUTPUT` trên Drive (nếu có quyền), ghi vào TASKS/LOGS của CONTROL CENTER.
- Báo ngắn gọn: tệp ở đâu, dài bao nhiêu giây, đã làm gì, phần nào chưa làm (ví dụ chưa có phụ đề vì thiếu `.srt`).

## Giới hạn

- Không đăng video lên mạng xã hội: đăng là việc của phòng 06 và cần Giám đốc duyệt.
- Không dùng nhạc, hình ảnh chưa rõ quyền sử dụng; không thêm giá, tiến độ, lời hứa mà video gốc hay Giám đốc không cung cấp.
- Video có mặt khách hàng, nhà riêng, biển số xe: hỏi Giám đốc trước khi dùng công khai.

## Đã kiểm thử

29/11/2026, quy trình skill-creator (3 tình huống trong `evals/`, so bản mới với bản cũ): bản mới đạt 11/11 tiêu chí, bản cũ 12/13 (bản cũ để âm thanh dài hơn hình 0,1 giây); bản mới nhanh hơn khoảng 10 giây mỗi việc. Tình huống: video ngang thành TikTok có phụ đề, video công trường ồn, chỉ gắn logo và chuẩn âm.
