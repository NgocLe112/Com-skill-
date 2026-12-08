---
name: com-buffer
description: "Đăng video Facebook Reels, TikTok, YouTube Shorts bằng Buffer; lên lịch, sửa/hủy lịch, đối soát chống trùng và ghi kết quả vào COM AI OFFICE CONTROL CENTER."
---

# COM Buffer

Dùng Buffer API/MCP chính thức. Mặc định miễn phí, 3 kênh, tối đa 10 bài đang chờ mỗi kênh; không tự nâng gói. Không chuyển khỏi Metricool chỉ vì plugin đã cài. Lần nghiệm thu đầu phải có bài thử được Giám đốc duyệt; sau đó dùng đúng phạm vi duyệt hiện có, không hỏi duyệt lại.

## Kết nối và nguồn dữ liệu

1. Tìm công cụ Buffer thực có trong phiên. Kết nối được khai báo ở MCP chính thức `https://mcp.buffer.com/mcp`, OAuth do host giữ. Đọc [setup.md](references/setup.md) khi cần kết nối, API trực tiếp hoặc kiểm tra HomePC/Cloud. Không lấy token từ trình duyệt, không xin khóa trong chat, không ghi khóa vào Drive/Sheet/GitHub.
2. Tìm đúng Google Sheet **COM AI OFFICE - CONTROL CENTER** qua Google Drive. Đọc metadata, CONFIG, TASKS, APPROVALS và nguồn `VIDEO_SOURCE_FOLDER`. Không lấy video từ thư mục khác hoặc thư mục VIDEO THÔ. Sheet chưa truy cập được thì dừng thao tác đăng.
3. Xác minh tổ chức Buffer, gói Free và đúng danh tính kênh (external link/serviceId): Facebook **Page** hỗ trợ tự đăng, TikTok, YouTube. Group hoặc chế độ `notification` không đáp ứng tự đăng khi HomePC tắt. Kênh khóa, mất kết nối hay queue paused đều là chặn thực thi.
4. Đọc schema công cụ đang được host cung cấp; tên trong tài liệu chỉ để tra cứu. Không gọi tên giả định. Theo docs: `get_account`, `list_channels`, `list_posts`, `get_post`, `create_post`, `edit_post`, `delete_post`. MCP và GraphQL có tên trường khác nhau (`postId` so với `id`).

## Trước mỗi lần đăng

- Chốt video, checksum, caption riêng từng kênh, tiêu đề YouTube, đối tượng trẻ em/quyền riêng tư, kênh và giờ có UTC offset. Chỉ dùng nội dung đã duyệt. Dùng `com-brand` nếu đang có và cần viết caption; không tự sửa caption đã duyệt.
- Xem video/âm thanh, kiểm tra thực bằng ffprobe nếu có: file đọc được, video dọc, thời lượng và kích thước phù hợp từng nền tảng. CLI kèm theo giới hạn chung bảo thủ: dọc hoặc vuông, tối đa 180 giây, 1 GiB. Video ngoài giới hạn cần kiểm tra docs mới và quyết định riêng; không tự cắt bản duyệt.
- Tải tệp thật bằng Google Drive connector hoặc Google API có xác thực. Link trang xem Drive không phải URL video. Không thay quyền chia sẻ. Với MCP cần URL: chỉ dùng URL tải đã xác minh trả video không cần cookie; nếu không có thì tải bytes và dùng Buffer upload API trực tiếp, cần API key nhập an toàn. Không gửi HTML đăng nhập làm video.
- Đối chiếu đủ trang lịch sử/queue của Buffer, Metricool và TASKS/LOGS. Các bài Metricool PENDING/SENDING/PUBLISHED đều chặn tạo lại cùng video/kênh. Thiếu quyền đọc Metricool trong giai đoạn chuyển đổi thì dừng, không đoán rằng không có bài.
- Đọc [operations.md](references/operations.md) và dùng **COM_BUFFER_LEDGER** chung để giành quyền xử lý. Khóa dựa trên SHA-256 bytes + nền tảng + serviceId; đổi tên hoặc đổi caption không tạo video mới. Khi có claim cũ hoặc kết quả chưa rõ: đối soát, tuyệt đối không tạo lại để thử.

## Thực thi và đối soát

- Chỉ đặt `schedulingType: automatic`. Đăng ngay `shareNow`; giờ cụ thể `customScheduled` và `dueAt` ISO 8601 có UTC offset; không dùng giờ thiếu múi giờ. Giờ COM mặc định Asia/Ho_Chi_Minh (UTC+7).
- Facebook metadata `facebook.type: reel`; YouTube `youtube.type: short`, title/categoryId và các lựa chọn đã duyệt. TikTok theo schema, không thêm trường chưa xác minh. Video asset chỉ `id` hoặc `url`, không dùng custom `thumbnailUrl`.
- Ghi postId và trạng thái trả về vào ledger ngay. `scheduled` là đã lên lịch; `sent` + automatic + externalLink mới được ghi PUBLISHED. `notification` hoặc chỉ có HTTP 200 chưa chứng minh bài đã lên mạng xã hội. Mở link kiểm chứng khi công cụ cho phép.
- Sửa lịch bằng **edit trên đúng postId**, chỉ gửi mode/dueAt; giữ caption/media. Đọc `allowedActions`. Hủy lịch ưu tiên đưa về draft (`saveToDraft: true`) để giữ nội dung; delete chỉ dùng khi người dùng yêu cầu xóa. Bài sending/sent không coi là lịch còn hủy được. Dừng và báo trạng thái thực.
- Timeout, 429, lỗi mạng hoặc 5xx sau mutation: ghi UNKNOWN, giữ claim, không retry mutation. Đọc lại queue/post để xác minh. Không thấy kết quả không có nghĩa yêu cầu trước chắc chắn thất bại.
- Cập nhật ledger, TASKS cột M/R, LOGS/REPORTS đúng header đã đọc. Nếu bài đã tạo nhưng ghi Sheet thất bại, lưu postId/checkpoint vào chat, dừng mọi đăng tiếp; lần sau chỉ sửa báo cáo, không đăng lại.

## Chuyển đổi và vận hành Cloud

Đọc [acceptance.md](references/acceptance.md). Chỉ đổi cấu hình mặc định sang Buffer khi có bằng chứng đăng thật trên cả 3 kênh, sửa/hủy lịch đạt, chống trùng đạt, báo cáo đạt và phiên Cloud truy cập được Buffer/Drive khi không cần HomePC. Giữ nguyên lịch đang chờ trên Metricool; chuyển từng mục có đối soát, không nhân bản queue.

Plugin là khả năng thao tác, không tự tạo lịch chạy ChatGPT. Buffer tự thực thi các bài đã gửi vào queue kể cả HomePC tắt. Để ChatGPT lấy video mới/ghi báo cáo khi máy tắt cần automation chạy Cloud có các kết nối đã cấp quyền; kiểm tra automation hiện hữu, không tạo thêm một tác nhân đăng song song. Không tuyên bố Cloud hoạt động chỉ vì zip được upload hay có môi trường Cloud.

## Mã đi kèm

`scripts/com_buffer.py`: Python 3.10+, stdlib, API GraphQL, upload tus, Google Drive tải bytes, shared ledger Google Sheets, lập manifest và submit có kiểm soát. Chạy `python scripts/com_buffer.py --help`. Không cài thư viện trả phí. API key/OAuth access token lấy từ môi trường secret hoặc hộp nhập ẩn ở terminal, không truyền qua tham số dòng lệnh.

Khi báo cáo, tách **mã kiểm thử cục bộ**, **plugin đã cài**, **OAuth đã kết nối**, **đăng thật**, **Cloud khi HomePC tắt**. Không đánh đồng các bước này. Thiếu số liệu analytics ghi chưa có; không bịa số hay dùng metric thử nghiệm thay kết quả đăng.
