# COM Buffer

Plugin riêng cho COM Design, dùng MCP/GraphQL chính thức của Buffer, không cần Cloudflare hoặc máy chủ riêng. Skill `com-buffer` phối hợp Google Drive và COM AI OFFICE CONTROL CENTER. Python CLI dùng stdlib, không gọi mô hình tính phí.

**Trạng thái 0.1.0: mã nguồn sẵn sàng kiểm thử; OAuth, đăng thật và Cloud độc lập HomePC phải được nghiệm thu trước khi thay Metricool.** Việc cài plugin không phải bằng chứng đăng thành công. Không chạy công khai bất cứ bài thử nào trước khi Giám đốc duyệt.

## Thành phần

- `plugin.json`, `mcp.json`: plugin kết nối remote Buffer, OAuth PKCE/DCR do host quản lý.
- `skills/com-buffer`: workflow và CLI gọi API trực tiếp.
- `tests`: kiểm thử offline các bất biến về duyệt bài, lịch, chống trùng, lỗi API.

## Chạy kiểm tra không có khóa

```powershell
python -B -m unittest discover -s tests -v
python -B skills/com-buffer/scripts/com_buffer.py doctor
```

Đường MCP ưu tiên không cần API key. Nếu phải dùng API trực tiếp, đọc `skills/com-buffer/references/setup.md`; key qua secret input/`getpass`, không qua chat, tham số lệnh hay tệp Git.

CLI nhận config riêng qua `--config` hoặc `COM_BUFFER_CONFIG`. Config chỉ đặt `free_plan_verified: true` sau khi xác minh tài khoản Free thật. Manifest riêng cần nguồn, checksum SHA-256, channel/serviceId, caption, metadata và giờ. `plan` trả hash; approval phải ràng buộc đúng hash. `submit --execute` còn cần biên bản đối soát Metricool/Buffer/CONTROL CENTER mới trong 15 phút. Không tự tạo approval trong mã.

Ví dụ cấu trúc, không phải dữ liệu triển khai:

```json
{
  "source_file_id": "DRIVE_FILE_ID_FROM_CONNECTOR",
  "content_sha256": "SHA256_OF_DOWNLOADED_BYTES",
  "platform": "facebook",
  "service_id": "FACEBOOK_PAGE_ID_FROM_BUFFER",
  "channel_id": "BUFFER_CHANNEL_ID_FROM_API",
  "text": "Caption đã duyệt",
  "mode": "customScheduled",
  "due_at": "2099-01-01T19:00:00+07:00",
  "metadata": {"facebook": {"type": "reel"}}
}
```

`reschedule`/`cancel` mặc định preview. Sau khi được phép mới dùng `--execute --approval-ref ...`; `cancel` chuyển bài scheduled về draft, không xóa bài công khai. `status` đọc kết quả và cập nhật hàng ledger đã có. Ba lệnh này cần config/Google token để cập nhật báo cáo sau thực thi; người điều phối tiếp tục ghi TASKS/REPORTS qua connector.

## Giới hạn và chi phí

Buffer Free: 3 channel, 10 bài đang chờ/channel, tối đa 3.000 API request/30 ngày với 3 channel (MCP dùng chung quota). Không có tự nâng gói, mua hosting, hay CI tính phí. Chỉ sử dụng quyền lợi ChatGPT hiện có; plugin không bảo đảm tài khoản có đủ quota automation/Cloud.

Buffer tự thực thi các bài đã vào queue khi HomePC tắt. ChatGPT lấy video mới và ghi báo cáo cần phiên/automation Cloud thực sự chạy, cùng OAuth Buffer/Google và cùng ledger. Không có scheduler nền được tạo chỉ bởi plugin này.

Chống trùng là workflow phối hợp: hash bytes + serviceId, claim append vào cùng Sheet và đối chiếu Metricool. Buffer MCP gốc không cưỡng chế ledger; mọi executor phải dùng skill. Không tự expire claim. Race test offline không thay kiểm thử Sheets thật; mất phản hồi sau write luôn dừng để đối soát.

CLI hỗ trợ upload ≤1 GiB, tus chunks 48 MiB, không retry mutation. File nguồn phải là con trực tiếp của thư mục video đã edit; cần ffprobe. OAuth Google của CLI chưa có refresh daemon; dùng connector Google cho Cloud. Không thay quyền chia sẻ Drive.

## Nguồn chính thức

- https://developers.buffer.com/guides/integrations/mcp.md
- https://developers.buffer.com/reference.md
- https://developers.buffer.com/guides/hosting-media.md
- https://buffer.com/pricing

Xem checklist nghiệm thu trong `skills/com-buffer/references/acceptance.md`. Giữ Metricool đến khi toàn bộ kiểm thử yêu cầu đạt.
