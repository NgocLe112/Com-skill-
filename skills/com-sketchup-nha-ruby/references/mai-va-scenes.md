# Mái và cảnh kiểm tra

## Mái hình khối
- Đo footprint phủ bì của khối nhà, xác nhận phần vươn mái, cao độ mép mái, góc dốc, hướng nóc. Cao độ lấy từ mặt tường hoặc sàn thực, không cộng hai lần.
- Mái Nhật: mái hông, 4 mặt dốc, tỉ lệ và độ vươn do người dùng duyệt. Mái Thái: thường hai dốc/đầu hồi hoặc nhiều tầng đầu hồi; không áp một cấu hình cho tất cả.
- Helper `roof.rb` dựng khối chữ nhật và trả kết quả. Chạy cả nội dung file + lời gọi trong một lần eval_ruby sau khi đã kiểm tra mô hình. Ví dụ: `COMRoof.make(:hip, [0,0,8000,12000], 3800, 750, 30, 75, 'MAI NHAT - THU')`. Kích thước mm, pitch độ, thickness là bề dày theo Z dùng cho mô hình ý tưởng. Không chọn mặc định giá trị ví dụ nếu đề bài khác.
- Khi ghép mái chữ L/chênh cao, dùng nhóm riêng và mặt giao được tính đúng; xử lý valley/ridge và đầu hồi; không dùng helper đơn lẻ như một thuật toán giao mái tổng quát.
- Đo cao độ nóc, kiểm mặt dưới che được hết đỉnh tường; xem cả 4 mặt đứng. Nếu không manifold hoặc không đúng hình, undo operation và sửa.

## Scene
- Tạo tên định danh: MB_T1, MB_T2...; MD_TRUOC, MD_SAU, MD_TRAI, MD_PHAI; ISO.
- Camera top theo phương -Z, hướng lên trên ảnh theo Y; parallel projection với mặt bằng, mặt đứng. Phối cảnh dùng camera perspective, target trung tâm thể tích.
- Lưu trạng thái hiển thị mái, tầng, dim, nội thất đúng cho từng scene. Không tắt mái toàn bộ scene; phải lưu từng trạng thái. Xem lại từng scene qua công cụ ảnh thực tế.
- Trường hợp sửa dự án đang làm, giữ scene của người dùng, tạo scene tên mới hoặc cập nhật đúng scene được yêu cầu, không xóa các scene khác.
