# Trình bày hồ sơ kiến trúc

Đối với bộ hồ sơ đầy đủ, lập danh sách theo thứ tự dưới đây. Với yêu cầu một sheet hoặc một nhóm view, áp dụng đúng phạm vi được giao.

| Thứ tự nhóm | Nội dung và cách đưa lên sheet |
|---|---|
| 1 | Bìa màu dùng sheet sẵn hoặc title block COM-BIAMAU. Đánh số KT-00. |
| 2 | Bìa lót (bìa in) dùng sheet sẵn hoặc COM-BIAIN. Đánh số KT-01. |
| 3 | Danh mục bản vẽ. Dùng Sheet List của bộ hồ sơ, đối chiếu số và tên sau khi dàn xong. |
| 4 | Ghi chú chung. Tìm legend ghi chú chung có sẵn trong template và đặt trực tiếp lên sheet. |
| 5 | Mặt bằng kiến trúc từng tầng. Dùng view riêng, ẩn nội thất kể cả các nhóm đồ rời hoặc Model In-Place tương ứng. Giữ thiết bị và cấu kiện cần thể hiện theo quy ước view. |
| 6 | Mặt bằng nội thất từng tầng. Dùng view riêng có hiển thị nội thất; kiểm tra đồ thực sự nhìn thấy ở phạm vi tầng. Tạo hoặc bổ sung dim trục theo cả hai phương có lưới, cùng dim chi tiết và dim tổng ngay trong view nội thất. |
| 7 | Phối cảnh 3D từng tầng. Tạo view phối cảnh Perspective riêng cho từng tầng, dùng Visual Style **Realistic**. Đặt mặt trên của Section Box ở cốt sàn hoàn thiện tầng đó + 1200 mm, chỉnh mặt dưới để thấy sàn tầng đang xét. Kiểm tra vết cắt ngang trên hình thực; cao độ mắt camera là tham số riêng. |
| 8 | Mặt đứng các mặt của công trình, ghi đúng hướng nhìn. |
| 9 | Mặt cắt công trình. Với mỗi mặt bằng cần cắt, bố trí tối thiểu 4 đường cắt riêng: một ngang qua thang, một dọc qua thang và hai đường khác qua nhiều vị trí cửa nhất có thể. So sánh các hướng/vị trí theo số ô cửa thực sự cắt qua. Một đường cắt có thể phục vụ nhiều tầng nếu đọc được trên từng mặt bằng. Nếu không có thang, ghi rõ và chọn hai đường ngang/dọc qua các không gian chính, vẫn đủ ít nhất bốn mặt cắt. |
| 10 | 3D mặt cắt, dùng Section Box đúng phần cần thể hiện và trình bày **đen trắng**. Chọn kiểu nét Hidden Line, kiểm tra cả vật liệu cắt và override để hình in ra đơn sắc. Cân kích thước hình theo vùng được dành trên sheet A3. |
| 11 | Mặt bằng lát sàn từng tầng. Ẩn toàn bộ nội thất, cửa đi và cửa sổ trong view lát. Dùng Filled Region theo biên hoàn thiện từng phòng, khoét các lỗ mở; chọn hatch đúng mô-đun thực 800 × 800 mm cho phòng ở, 300 × 300 mm cho vệ sinh. Kiểm tra bước hatch ở tỷ lệ in đã chọn. Áp dụng cho cả mặt bằng lát vệ sinh phóng to. |
| 12 | Chi tiết thang. Lập mặt bằng thang **từng tầng** và mặt cắt thang. Trên mỗi mặt bằng dim chiều rộng mặt bậc, số bậc và chiều chạy từng vế; trên mặt cắt dim chiều cao cổ bậc, chiều rộng mặt bậc, cao độ và chiếu nghỉ. Nếu thiếu chỗ, thêm sheet chi tiết thang kế tiếp. |
| 13 | Chi tiết bậc thang đặt ngay sau tờ chi tiết thang cuối cùng. Lấy legend có sẵn trong Project Browser tên “CHI TIẾT TAY VỊN, CẦU THANG”. Nếu template dùng tên trước đây “CHI TIẾT BẬC, TAY VỊN CẦU THANG”, kiểm tra nội dung bậc và tay vịn rồi đặt legend khớp vào sheet. |
| 14 | Mỗi khu vệ sinh trình bày **trên cùng một sheet** đủ năm view: mặt bằng bố trí có dim định vị và khoảng cách giữa các thiết bị, mặt bằng lát sàn, hai mặt cắt và một 3D. Chọn hai hướng cắt thể hiện được thiết bị và chiều cao ốp. Ghi tầng và tên phòng. |
| 15 | Mặt bằng cửa từng tầng. Đặt Door Tag và Window Tag liên kết, cửa đi ký hiệu D1, D2…; cửa sổ S1, S2… Đọc tham số mà tag và bảng thống kê của template sử dụng. Khi hồ sơ phân mã theo mẫu, các cửa cùng mẫu và kích thước dùng chung mã; khác cấu tạo hoặc kích thước thì tách mã. Giữ các mã hợp lệ hiện có. |
| 16 | Chi tiết cửa theo mã. Ưu tiên tạo hoặc tái dùng Assembly cho mẫu cửa đại diện. Mỗi mã có mặt bằng, mặt đứng, mặt cắt được dim đầy đủ và 3D của chính cửa đó. Nếu Assembly không tạo được một hướng view cần thiết, bổ sung view cắt hoặc mặt bằng chi tiết đúng mẫu. Dàn bốn hình theo **một hàng ngang cho mỗi mã**, thêm sheet khi hết chỗ. |
| 17 | Thống kê cửa. Mở Schedules/Quantities trong Project Browser và đưa trực tiếp các bảng hiện có vào sheet: “THỐNG KÊ CỬA ĐI, CỬA SỔ”, “THỐNG KÊ CỬA SỔ THEO TẦNG”, “THỐNG KÊ CỬA ĐI THEO TẦNG”. Tra cả biến thể chính tả “THÔNG KÊ” và trường hợp template tách bảng tổng cửa đi, cửa sổ thành hai bảng. Đối chiếu nội dung, bộ lọc tầng, mã và số lượng với cửa đã tag. |

Ưu tiên sheet, khung tên và view template có sẵn. Các sheet nội dung dùng COM-KHUNGTEN khi cần tạo mới. Đánh số liên tục KT-00, KT-01, KT-02… theo từng tờ thực tế. Một nhóm có thể chiếm nhiều tờ. Kiểm tra số hiệu đã dùng trước khi cấp số; nếu xung đột với tờ ngoài phạm vi, báo số và tên tờ đang giữ số.

Căn đầu ký hiệu level trong từng mặt đứng/mặt cắt. Kiểm tra tỷ lệ, crop, kích thước, tiêu đề view, chú dẫn và bố cục trong vùng in của khung tên. Đọc lại các viewport, legend và schedule đã đặt trên từng sheet, rồi đối chiếu với danh mục yêu cầu. Nếu thiếu legend hoặc hạng mục không có trong mô hình, ghi rõ mục liên quan và lý do thay vì bàn giao tờ trống.

## Ghi kích thước và dàn A3

- Chọn Dimension Type TCVN có sẵn trong COM TEMPLATE. Trên các mặt bằng, bố trí ba chuỗi từ gần hình ra ngoài: kích thước chi tiết, khoảng cách giữa các trục, kích thước tổng. Với view phóng to, dùng các trục liên quan và dim trực tiếp các đối tượng cần thi công.
- Trên mặt đứng và mặt cắt, dim hai chuỗi đứng: chênh cao từng tầng và tổng chiều cao. Dim thêm độ vươn ban công từ mặt chuẩn tới mép ngoài ở hướng thấy kích thước thật. Đồng bộ type, khoảng cách giữa các chuỗi theo đơn vị trên giấy và căn các đường dóng thẳng hàng. Trên mặt bằng, chỉnh đầu ký hiệu mặt cắt thẳng hàng, tránh chuỗi dim và chữ, giữ nguyên vị trí cắt qua mô hình.
- Dùng khung giấy A3 (420 × 297 mm hoặc xoay dọc). Với view có tỷ lệ, đặt mức lớn nhất vẫn vừa vùng in sau khi hoàn tất dim, tag, ký hiệu và tiêu đề. Bản vẽ vệ sinh và thang tối thiểu 1:50; các hình trích chi tiết tối thiểu 1:25, kể cả hình trích trong bộ vệ sinh và thang. Ví dụ 1:20 đáp ứng mức 1:25; 1:50 không đáp ứng mức đó.
- Thử tỷ lệ từ lớn xuống trong giới hạn tương ứng. Sau mỗi lần đổi tỷ lệ, tạo lại hiển thị và kiểm tra biên thực viewport, tiêu đề, chú thích, legend, schedule và vùng khung tên trên sheet. Kiểm tra trực quan ở khổ in A3 để phát hiện chữ đè nhau hoặc dim bị crop. Nếu không vừa, thu gọn khoảng trống và sắp lại bố cục; tách tờ ở nhóm được phép tách. Riêng vệ sinh giữ đủ năm view trên một tờ, riêng cửa giữ nguyên mỗi hàng; báo xung đột cụ thể nếu vẫn không thể đạt đồng thời các yêu cầu.

## Kiểm tra từng view trước khi bàn giao

- Trên mọi mặt bằng, mặt đứng và mặt cắt, lấy chiều cao chữ trên giấy h từ Text Size của Dimension Type TCVN. Đặt khoảng cách vuông góc giữa hai đường dim song song liên tiếp đúng **2 × h**. Ví dụ chữ 2,5 mm thì các đường dim cách nhau 5 mm trên giấy; ở tỷ lệ 1:50 tương ứng 250 mm nếu lệnh nhận tọa độ mô hình. Tính lại khi đổi tỷ lệ, đo lại trên view cuối.
- Mở lần lượt từng mặt bằng sẽ in, kể cả nội thất, lát sàn và cửa. Kiểm tra chính các Dimension hiển thị trong view đó: có chuỗi chi tiết, chuỗi trục và chuỗi tổng, đúng tham chiếu và nằm trong vùng in. Với mặt bằng nội thất, kiểm tra tham chiếu lưới theo từng phương X/Y và các nhịp giữa trục; nếu thiếu, bổ sung rồi kiểm lại trên sheet. Với mặt bằng chi tiết kiểm tra theo phạm vi trục liên quan.
- Căn đầu trục sát bên ngoài chuỗi dim ngoài cùng, chừa khe vừa đọc và tránh chạm nét, chữ hoặc đường dóng. Chỉnh đầu trục theo view. Trên mặt đứng và mặt cắt, bật tên trục ở cả đầu trên lẫn đầu dưới của từng trục nhìn thấy.
- Đặt tên riêng cho mỗi mặt cắt công trình, ví dụ A–A, B–B, C–C, D–D. Đối chiếu ký hiệu thực tế trên mặt bằng với tên view, số hiệu và tiêu đề trên sheet. Trên mặt bằng tầng tổng thể, ẩn riêng ký hiệu mặt cắt chi tiết vệ sinh, thang và các chi tiết cục bộ. Giữ ký hiệu của các mặt cắt toàn nhà đi qua thang; giữ mặt cắt chi tiết trong bộ view chi tiết tương ứng.
- Trong mọi mặt cắt, kể cả mặt cắt chi tiết, bật **Halftone** cho toàn bộ category Furniture, gồm cả Furniture dựng Model In-Place. Kiểm tra view template và override cục bộ để nội thất hiện nét nhạt khi in.
- Gán đúng viewport type **TITLE TCVN** sẵn trong template cho các viewport trên sheet. Với sheet nhiều view, căn đường chân tiêu đề cùng hàng theo phương ngang và điểm đầu tiêu đề cùng cột theo phương đứng. Đọc lại vị trí title sau khi di chuyển viewport.
- Xem cả tờ A3 sau khi đặt title, dim và tag. Nếu còn nhiều khoảng trống quanh một hình nhỏ, thử tăng một cấp tỷ lệ và kiểm tra lại vùng in cùng các view bên cạnh. Với phối cảnh không có tỷ lệ cố định, chỉnh khung hình và kích thước viewport. Chọn bố cục lớn nhất vẫn đọc rõ, không cắt chú thích hoặc lấn khung tên.
