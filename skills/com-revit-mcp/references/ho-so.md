# Trình bày hồ sơ kiến trúc

Đối với bộ hồ sơ đầy đủ, lập danh sách theo thứ tự dưới đây. Với yêu cầu một sheet hoặc một nhóm view, áp dụng đúng phạm vi được giao.

| Thứ tự nhóm | Nội dung và cách đưa lên sheet |
|---|---|
| 1 | Bìa màu dùng sheet sẵn hoặc title block COM-BIAMAU. Đánh số KT-00. |
| 2 | Bìa lót (bìa in) dùng sheet sẵn hoặc COM-BIAIN. Đánh số KT-01. |
| 3 | Danh mục bản vẽ. Dùng Sheet List của bộ hồ sơ, đối chiếu số và tên sau khi dàn xong. |
| 4 | Ghi chú chung. Tìm legend ghi chú chung có sẵn trong template và đặt trực tiếp lên sheet. |
| 5 | Mặt bằng kiến trúc từng tầng. Dùng view riêng, ẩn nội thất kể cả các nhóm đồ rời hoặc Model In-Place tương ứng. Giữ thiết bị và cấu kiện cần thể hiện theo quy ước view. |
| 6 | Mặt bằng nội thất từng tầng. Dùng view riêng có hiển thị nội thất; kiểm tra đồ thực sự nhìn thấy ở phạm vi tầng. |
| 7 | Phối cảnh 3D từng tầng. Tạo view 3D riêng, giới hạn phần mô hình hiển thị theo tầng. |
| 8 | Mặt đứng các mặt của công trình, ghi đúng hướng nhìn. |
| 9 | Mặt cắt qua các vị trí cần diễn giải; đối chiếu ký hiệu cắt trên mặt bằng. |
| 10 | 3D mặt cắt, dùng section box tương ứng với phần cần thể hiện. |
| 11 | Mặt bằng lát sàn theo tầng, kiểm tra ranh giới và hiển thị vật liệu, hoa văn lát. |
| 12 | Chi tiết cầu thang theo vị trí và tầng, thể hiện mặt bằng và mặt cắt cần thiết. |
| 13 | Chi tiết bậc thang. Đặt trực tiếp legend “CHI TIẾT BẬC, TAY VỊN CẦU THANG” của template lên sheet. |
| 14 | Tách chi tiết từng khu vệ sinh, ghi rõ tầng và phòng để định vị được trên mặt bằng. |

Ưu tiên sheet, khung tên và view template có sẵn. Các sheet nội dung dùng COM-KHUNGTEN khi cần tạo mới. Đánh số liên tục KT-00, KT-01, KT-02… theo từng tờ thực tế. Một nhóm có thể chiếm nhiều tờ. Kiểm tra số hiệu đã dùng trước khi cấp số; nếu xung đột với tờ ngoài phạm vi, báo số và tên tờ đang giữ số.

Căn đầu ký hiệu level trong từng mặt đứng/mặt cắt. Kiểm tra tỷ lệ, crop, kích thước, tiêu đề view, chú dẫn và bố cục trong vùng in của khung tên. Đọc lại các viewport, legend và schedule đã đặt trên từng sheet, rồi đối chiếu với danh mục yêu cầu. Nếu thiếu legend hoặc hạng mục không có trong mô hình, ghi rõ mục liên quan và lý do thay vì bàn giao tờ trống.
