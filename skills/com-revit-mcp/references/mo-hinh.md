# Quy cách dựng mô hình

Dùng các type và family của COM TEMPLATE. Đọc tên thực, category và thông số trước khi đặt.

## Hệ trục và cao độ

- Tận dụng trục và level sẵn có, ưu tiên bộ TCVN trong template. Trục chạy ngang đặt X1, X2, …; trục chạy dọc đặt Y1, Y2, … theo thứ tự trên mặt bằng. Đưa trục qua tim cột. Đối chiếu trục hiện có trước khi tạo thêm.
- Mặc định cốt sân −0.450 m, nền tầng 1 ±0.000 m. Dùng các level phía trên theo dự án. Trong mặt đứng và mặt cắt, căn các đầu ký hiệu level cùng phía thẳng hàng bằng thiết lập hiển thị của view; giữ nguyên giá trị cao độ.

## Cấu kiện

| Hạng mục | Cách dựng và kiểm tra |
|---|---|
| Tường | Dùng tường Architectural, nhóm C-220 (220 mm) hoặc C-110 (110 mm) theo bản vẽ. Tường xây mới dùng đúng type có hậu tố NEW. Vẽ riêng từng tầng, đặt Base Constraint ở tầng đó, Top Constraint ở level giới hạn ngay trên. Ở tầng trên cùng dùng level mái hoặc chiều cao đã xác định. |
| Cột | Đặt Structural Column mặc định 220 × 220 tại các giao lưới thuộc phạm vi công trình. Căn tim tiết diện theo giao điểm thực hai trục. Cho phép cột chạy từ tầng đầu tiên tới tầng cuối cùng. |
| Dầm | Dùng Structural Framing, M-concrete beam 220 × 400. Nối tim các đầu cột kề nhau theo từng nhịp và cao độ dầm trên bản vẽ. Kiểm tra hai đầu dầm chạm đúng cột. |
| Sàn | Dùng Architectural Floor. Chọn type dày 100 cho sàn, 300 cho nền; đọc lại bề dày, level, đường bao kín và các lỗ mở theo mặt bằng. |
| Cửa đi | Mặc định rộng 900, cao 2200. Tra theo quy ước C-DOOR-<SỐ CÁNH><KIỂU MỞ><FIX CỬA>, khớp số cánh, cách mở và phần fix theo hồ sơ. |
| Cửa sổ | Hai cánh, rộng 1200, cao 1400, Sill Height 800 so với level tầng. Tra theo C-W-<SỐ CÁNH>-<KIỂU MỞ>. |

Với cửa, chọn type theo kích thước thực, đặt vào đúng tường host và kiểm tra hướng mở trên mặt bằng. Các đoạn trong dấu ngoặc nhọn là thành phần tên, cần đối chiếu với danh sách type thực tế.

Sau khi đặt, kiểm tra cửa thực sự khoét tường: tường host phải liệt kê cửa trong danh sách insert (`FindInserts`), và mặt bằng không còn nét cắt tường chạy qua ô cửa. Nếu không, đặt lại cửa vào tường đó, chuyển tag sang cửa mới; cửa nằm trong Assembly thì thêm cửa mới vào Assembly trước khi xoá cửa cũ. Cánh cửa không được quét vào thiết bị hay tường: đổi bên bản lề hoặc hướng mở khi cần.

Kiểm tra thêm trên mặt bằng in: tường phải bị ngắt tại ô cửa, khung cửa nằm trong chiều dày tường (không nằm trên mặt tường), hatch tường không chạy liền qua ô cửa. Nếu lỗi, tìm nguyên nhân theo thứ tự: cửa có host đúng tường không; có hai tường trùng chồng lên nhau tại vị trí đó không (một tường bị khoét, tường kia vẫn liền); điểm đặt cửa có nằm trên đường định vị của tường không. Xoá tường trùng hoặc đặt lại cửa, rồi kiểm tra lại trên mặt bằng.

## Nội thất và thiết bị

- Dựng bếp, sofa, bàn trà và bàn ghế ăn bằng Model In-Place. Với tủ bếp chọn category Furniture. API không tạo được Model In-Place: khi đó dựng family Furniture dạng khối đúng kích thước, đặt đúng tầng và báo rõ là chưa phải Model In-Place.
- Mặt bằng nội thất bếp luôn có tủ bếp dưới, chạy dọc tường đặt bếp ga và chậu rửa, từ mặt tường tới điểm dừng hợp lý (chân thang, cửa, tủ lạnh). Mặc định sâu 600.
- Tủ bếp dưới có mặt hoàn thiện cao 900 từ sàn. Khi được yêu cầu tủ trên, đặt đáy tủ trên cách mặt bếp dưới 600 (cốt đáy 1500 khi dùng mặc định), cùng chiều dài tủ dưới và sâu 350. Lấy chiều cao thân tủ trên và chiều sâu bếp dưới từ thiết kế.
- Đặt chậu rửa và bếp ga ngang mặt bếp, kiểm tra cao độ mặt lắp sau khi đặt. Dùng C-BEPGA cho bếp ga. Tra family chậu thực trong dự án theo thiết bị, kiểu lắp và host.
- Sofa sâu 700; ưu tiên bo cong cạnh. Dùng 450 từ sàn làm cao độ mặt ngồi nếu bản vẽ chưa chỉ rõ, phân biệt với cao độ đỉnh tựa lưng.
- Giường dùng C-BED, chỉnh kích thước theo thiết kế. Đầu giường áp tường, hai bên còn lối đi; kiểm tra trên mặt bằng in rằng gối nằm sát tường, không phải chân giường. Tủ áo dùng C-TUAO, chỉ đổi chiều dài và giữ sâu 600. Hai tab đầu giường là hai khối chữ nhật, mỗi bên đầu giường một khối, mặt bằng mỗi tab dài 550 × rộng 450.
- Trong vệ sinh, dùng family 9392500 cho sen tắm, Lavabo cho chậu rửa mặt và BonCau cho xí bệt. Đọc kiểu host trước khi đặt, kiểm tra hướng sử dụng trong mặt bằng.
- Mặc định tim xí bệt, lavabo và sen tắm cách **mặt tường gần nhất 450 mm**. Khi đủ chỗ, khoảng cách tim đến tim giữa các thiết bị 800–900 mm. Phòng hẹp không đạt cả hai thì giữ 450 ở hai đầu, chia đều phần giữa và báo khoảng cách thực.
- Xí bệt: két nước áp sát tường phía sau, mặt ngồi quay vào phòng. Không suy hướng từ FacingOrientation của family; xem hình chiếu thực trên mặt bằng in (két là khối chữ nhật sát tường, bệ ô-van phía trước) rồi xoay 180° nếu ngược. Đo lại mép sau két trùng mặt tường hoàn thiện.

## Phòng và hoàn thiện vệ sinh

Đặt Room cho từng phòng kín ở đúng tầng và phase, điền tên công năng, kiểm tra diện tích dương. Chọn đúng Room Tag loại **VNCC** trong COM TEMPLATE, liên kết với Room trên các mặt bằng tầng cần trình bày. Khi có nhiều view của cùng một tầng, tái dùng Room và bổ sung tag theo view.

Trong mỗi khu vệ sinh, dựng lớp gạch lát dày 10 mm, viên 300 × 300 mm, theo biên sàn hoàn thiện. Kiểm tra cấu tạo sẵn để tránh chồng hai lớp gạch và giữ đúng cốt hoàn thiện thiết kế. Dựng lớp ốp tường phía trong bằng gạch 300 × 600 mm từ sàn hoàn thiện lên 2400 mm; xử lý các ô cửa và khoảng mở. Vật liệu gạch ốp phải có Surface Pattern dạng model 600 × 300 để mặt cắt và mặt đứng thể hiện ô gạch; gán nếu template thiếu. Kiểm tra mặt cắt và 3D. Filled Region của bản vẽ lát là ký hiệu 2D riêng.

## Cầu thang giữa hai tầng

Tìm thang mẫu đang có trong project tạo từ COM TEMPLATE. Đọc ID, level và hình học mẫu, vào Edit Stairs và chỉnh sketch các vế, đường biên, cổ bậc và chiếu nghỉ theo ô thang thực tế. Nếu cần thêm thang độc lập, sao chép mẫu trong project rồi edit bản sao. Mặc định bề rộng mỗi bản thang là **950 mm**, đo ngang vế, vuông góc chiều đi. Giữ nguyên tệp template gốc. Nếu thiếu mẫu hoặc công cụ không sửa được sketch (thang sketch đời cũ không sửa được qua API), xoá thang mẫu và dựng thang mới bằng StairsEditScope + CreateSketchedRun theo đúng hình thang trên bản vẽ mẫu (thẳng, chữ L, chữ U; hướng lên; số bậc mỗi vế; vị trí bậc rẻ quạt hoặc chiếu nghỉ). Lập bảng toạ độ các vế từ ảnh mẫu trước khi dựng và so lại với ảnh sau khi dựng. Thang mẫu "Tam cap" cản việc đổi cao độ level: xoá khi không dùng.

1. Lấy H theo mm từ chênh cao hai cốt sàn hoàn thiện thực tế, kể cả offset. Tính riêng từng khoảng tầng.
2. Xét số **cổ bậc** N thuộc {17, 19, 21, 23, 25}. Chỉ giữ phương án H ≤ 190 × N, so sánh trước khi làm tròn. Tính chiều cao thực h = H/N. Dùng chiều rộng mặt bậc theo hướng bước chân (tread depth) mặc định 250 mm.
3. Chia N cho các vế sao cho tổng số cổ bậc bằng N. Kiểm tra chiều chạy thực của từng vế, chiếu nghỉ và ô thang theo mặt bằng. Ưu tiên phương án theo hồ sơ; nếu có nhiều phương án cùng phù hợp và chưa chỉ định, chọn N nhỏ nhất trong số đó. Nếu thiếu kích thước ô thang, chỉ báo phương án sơ bộ. Nếu mọi phương án đều sai cao độ hoặc không vừa ô thang, báo H và ràng buộc cần điều chỉnh.
4. Sau khi dựng, đo lại bề rộng bản thang giữa hai đường biên và đọc lại Actual Number of Risers, Actual Riser Height, Actual Tread Depth và cao độ đầu/cuối. Kiểm tra tổng số cổ bậc thực tế của các vế, phân biệt số cổ bậc với số mặt bậc khi xử lý chiếu nghỉ.
