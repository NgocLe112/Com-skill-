# Nghiệm thu và chuyển đổi

Chưa có thử thực tế thì trạng thái là PREPARING hoặc WAITING_AUTH, không ACTIVE.

1. Kiểm tra read-only trên HomePC và một phiên Cloud: account, gói Free, đúng 3 kênh, Drive tải được video, CONTROL CENTER đọc/ghi được. Không đăng bài để thử auth.
2. Chuẩn bị bài thử cụ thể: video preview/source, caption từng kênh, title/metadata, giờ thử (UTC+7), lựa chọn public/private phù hợp. Giám đốc phải duyệt bài này trước mọi create/schedule thử, kể cả draft test nếu chưa được phép.
3. Sau duyệt: lên lịch thử còn đủ thời gian sửa; đọc xác nhận; chuyển lịch; hủy về draft; đọc xác nhận; chỉ publish/schedule lại khi phạm vi duyệt bao gồm bước đó. Không xóa bài đã đăng công khai để làm test cleanup nếu chưa được phép.
4. Đăng thử trên từng Facebook Reels, TikTok và YouTube Shorts; ghi postId, timestamp, trạng thái, URL công khai; mở lại kiểm chứng.
5. Thử request trùng cùng hash/kênh từ hai runtime bằng fake API trước; kiểm tra claim cùng Sheet thật mà không gọi publish thêm. Thử timeout sau tạo bằng fake API; phải dừng UNKNOWN, không retry.
6. Kiểm chứng Cloud không phụ thuộc HomePC: phiên chạy thật có log executor Cloud, dùng remote Buffer/Drive; bài do Buffer queue tự đăng khi máy tắt là một bằng chứng khác, không chứng minh ChatGPT tự lấy video mới.
7. Kiểm tra automation COM hiện hữu dùng Cloud và có plugin/skill/quyền; đổi tác nhân đăng duy nhất sau khi mọi bước đạt. Không nhân đôi lịch hay khởi tạo một automation song song tùy ý.
8. Chỉ sau nghiệm thu: cấu hình provider mặc định Buffer, ghi mốc cutover, giữ đối soát các lịch Metricool đã có tới khi drain hoặc chuyển từng bài có xác nhận. Chưa hoàn tất thì Metricool giữ nguyên.

Báo cáo phải ghi PASS/FAIL/NOT_RUN theo từng bước, phiên bản commit/plugin, quota và chi phí phát sinh (0 chỉ khi thực sự không có dịch vụ trả phí được bật). Kiểm thử unit không thay thử đăng thật hoặc thử HomePC tắt.
