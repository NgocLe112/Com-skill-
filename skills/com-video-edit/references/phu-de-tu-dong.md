# Bóc lời thoại tự động thành phụ đề (.srt)

Script edit không tự nhận dạng giọng nói. Khi cần phụ đề tự động, chọn một trong các cách sau rồi đưa tệp `.srt` vào `com_video.py --srt`.

## Cách 1: faster-whisper trên máy Giám đốc (miễn phí, chạy offline sau lần tải đầu)

Cần mạng ở lần đầu để tải model (khoảng 1,5 GB với `large-v3`; `medium` nhẹ hơn).

```
pip install faster-whisper
python -c "from faster_whisper import WhisperModel as M; m=M('large-v3', compute_type='int8'); segs,_=m.transcribe('VIDEO.mp4', language='vi'); import sys
def t(x): h=int(x//3600); m_=int(x%3600//60); s=x%60; return f'{h:02}:{m_:02}:{s:06.3f}'.replace('.',',')
open('phu_de.srt','w',encoding='utf-8').write(''.join(f'{i}\n{t(s.start)} --> {t(s.end)}\n{s.text.strip()}\n\n' for i,s in enumerate(segs,1)))"
```

Môi trường đám mây của Claude bị chặn tải model từ huggingface.co, nên bước này phải chạy trên máy Giám đốc (Codex hoặc Claude Code).

## Cách 2: Descript hoặc OpusClip (đã kết nối với Claude)

Tải video lên, xuất bản chép lời dạng SRT. Có thể tốn credit của gói đang dùng, nên báo Giám đốc trước.

## Sau khi có phụ đề

- Đọc lại toàn bộ: sửa tên riêng (COM Design, Ninh Bình, Tam Điệp), số điện thoại 098.1144.338, thuật ngữ xây dựng.
- Mỗi dòng tối đa khoảng 40 ký tự, tối đa 2 dòng.
