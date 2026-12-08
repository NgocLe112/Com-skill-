# Ledger chung và thao tác

Tab COM_BUFFER_LEDGER gồm các cột theo thứ tự:
`operation_id, dedupe_key, action, claim_token, claimed_at, source_file_id, content_sha256, platform, service_id, channel_id, approval_ref, plan_sha256, status, buffer_post_id, due_at, external_url, updated_at, detail`.

Đây là bảng vận hành append-only về danh tính claim: không sort, xóa, di chuyển hàng hoặc sửa khóa/token. Dùng filter view nếu cần. Có thể sửa các cột kết quả M:R của hàng mình sở hữu. Agent khác phải tuân thủ cùng giao thức; tool Buffer gốc không tự hiểu ledger.

Khóa video `sha256('v1|' + content_sha256 + '|' + platform + '|' + service_id)`. Chống trùng liên máy cần **cùng Sheet**, không dùng SQLite riêng trên mỗi máy.

## Claim

1. Đọc toàn bộ các khóa đã dùng theo trang bounded; nếu không đọc hết thì fail closed. Bản source CLI hiện đọc tối đa 10.000 hàng và chặn nếu đầy, cần mở rộng sau khi rà.
2. Đối chiếu video/kênh ở Metricool + Buffer + TASKS/LOGS. Lưu kết luận và thời gian đối chiếu trong manifest riêng. Với lịch cũ không có checksum, đối chiếu tên video, nguồn, caption và post URL; chưa chắc thì chặn.
3. Append một hàng claim, UUID riêng và trạng thái CLAIMED, bằng `values.append` (INSERT_ROWS) hoặc `appendCells` nguyên hàng. Không đọc hàng trống rồi ghi đè để giành quyền. API append phân thứ tự hàng.
4. Đọc lại tất cả claim có cùng dedupe key. **Chỉ hàng có số thứ tự nhỏ nhất được tạo bài**. Hàng sau ghi DUPLICATE và dừng. Claim đầu tồn tại mãi dù timeout/lỗi/cancel: không tự expire để retry. Nếu append timeout thì dừng và tìm UUID đã dùng, không append lại hoặc gọi Buffer khi chưa chắc sở hữu.
5. Ngay trước mutation kiểm tra quyền sở hữu lần nữa, trạng thái phải CLAIMED. Ghi SUBMITTING trước mutation. Chỉ chuyển thành SCHEDULED/PUBLISHED khi có kết quả xác định. Crash sau SUBMITTING cần đối soát thủ công; không tự tiếp tục bằng create.

Claim không phải khóa bảo mật chống agent bất tuân. Mọi tác nhân xuất bản (HomePC/Cloud/Claude) cần đi qua giao thức này, và không gọi create trực tiếp ngoài workflow. Không tuyên bố exactly-once nếu chưa thử race trên Sheets thật. Cách này chọn dừng khi chưa rõ thay vì đánh đổi bằng đăng trùng.

## Đổi/hủy lịch

Chỉ điều khiển một post tại một thời điểm theo owner trong TASKS. Read postId, status, allowedActions; `editPost` GraphQL dùng input.id; MCP dùng postId. Reschedule gửi mode customScheduled + dueAt, bỏ text/assets/metadata. Hủy lịch gửi saveToDraft true, không xóa bài công khai. Nếu timeout, đọc lại đúng postId, không tạo post thay thế. Chỉ đánh dấu CANCELLED khi post draft hoặc delete có xác nhận thành công.

## Báo cáo

PUBLISHED cần `status=sent`, `schedulingType=automatic`, `externalLink` không rỗng. SCHEDULED cần status scheduled. `sending` chỉ SENDING. `error` là FAILED. `sent` không link hoặc notification là UNVERIFIED. Chỉ số analytics không bắt buộc để xác minh đăng, không điền số 0 thay cho dữ liệu thiếu.

Các file manifest chứa nội dung công ty, approval và ID nội bộ: lưu runtime ngoài Git. Manifest hash ràng buộc source checksum + channel/serviceId + caption + metadata + mode/dueAt; sửa một mục cần phạm vi duyệt phù hợp. Không ghi API key vào ledger.
