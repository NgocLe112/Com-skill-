---
name: "com-dien-nuoc"
description: "Vẽ điện nước nhà ở trong Revit qua MCP cho COM Design: cấp nước, thoát nước, đèn, ổ cắm, tủ điện, ống luồn dây, điều hòa, sheet MEP, thống kê vật tư và kiểm tra hở ống, va chạm."
---

# Điện nước trong Revit cho COM Design

Áp dụng cho nhà phố, nhà ống, biệt thự, căn hộ, nhà cấp 4; cả vẽ mới lẫn sửa mô hình có sẵn.

## 1. Ưu tiên và giới hạn

1. Yêu cầu của người dùng → thiết kế điện nước được cấp → `com-revit-mcp` → skill này. Đọc `com-revit-mcp` trước; trái nhau thì theo `com-revit-mcp`.
2. Skill này **bố trí và dựng hình**, không thay tính toán phụ tải, thủy lực. Cỡ dây, aptomat, cỡ ống, bơm, bể tự đề xuất phải ghi "đề xuất, cần kỹ sư duyệt".
3. Số ở các bảng dưới là mặc định đề xuất. Có catalogue thiết bị hoặc bản thiết kế thì dùng số đó. Khi ghi số hiệu tiêu chuẩn lên hồ sơ, kiểm tra bản đang hiệu lực (thường gặp: TCVN 4513, TCVN 4474, TCVN 9206, TCVN 9207, QCVN 12/BXD).

## 2. Kiểm tra trước khi vẽ

- Đúng file, đúng level, mô hình kiến trúc đã chốt vị trí thiết bị. Kiến trúc nằm trong file link thì đọc qua link, không dựng lại tường.
- Trong file có đủ: pipe type kèm phụ kiện (co, tê, Y, giảm), piping system type, conduit type, family đèn, ổ cắm, công tắc, tủ điện. Dùng `revit_get_available_family_types` và `revit_get_system_inventory`. **Thiếu thì liệt kê để xin family hoặc template điện nước**, không dùng family khác loại đóng giả.
- Đọc connector từng thiết bị bằng `revit_get_mep_element_connectors`. Family không có connector thì chỉ kết thúc ống đúng vị trí chờ và báo "chưa nối thật".
- Thu thập: nguồn nước vào, bể ngầm và bồn mái, vị trí bể tự hoại và hố ga, cốt cống ngoài, nguồn điện vào, 1 pha hay 3 pha, danh sách thiết bị công suất lớn. Thiếu cái nào thì làm phần xác định được và hỏi đúng cái đó.

## 3. Trình tự

Hộp gen và trục đứng → thoát phân → thoát nước xám, phễu sàn → thông hơi → thoát mưa → cấp lạnh → cấp nóng → điều hòa và ống nước ngưng → tủ điện, máng → đèn, công tắc, ổ cắm → điện nhẹ.

Ống tự chảy đi trước vì cần độ dốc; ống có áp và dây điện tránh ống tự chảy.

## 4. Nước

### 4.1 Hệ thống tách riêng

| Hệ | Vật liệu thường dùng | Cỡ đề xuất ban đầu |
|---|---|---|
| Cấp lạnh | PPR | nhánh 1 thiết bị D20; nhánh khu WC D25; trục D32 |
| Cấp nóng | PPR chịu nhiệt, bọc cách nhiệt | D20–D25 |
| Thoát phân | uPVC | xí và trục D110 |
| Thoát xám | uPVC | lavabo D42; phễu sàn, chậu bếp D60; trục D90–D110 |
| Thông hơi | uPVC | D60 |
| Thoát mưa | uPVC | D90–D110, tính theo diện tích mái |
| Nước ngưng điều hòa | uPVC, bọc | D21–D27 |

Không nối thoát mưa vào thoát phân. Cỡ ống không nhỏ dần theo chiều chảy.

### 4.2 Vị trí chờ (từ sàn hoàn thiện, tim ống)

| Thiết bị | Cấp | Thoát |
|---|---|---|
| Lavabo | cao 550 | cao 450–500, trong tường, hoặc xuống sàn |
| Xí bệt | cao 200, lệch trái | tâm xả theo catalogue (hay gặp 300 từ tường hoàn thiện) |
| Sen tắm | cao 1000 | phễu sàn ở điểm thấp nhất |
| Chậu bếp | cao 550 | cao 400 |
| Máy giặt | cao 1100 | cao 600–800 |
| Bình nóng lạnh | theo cao độ bình, thường 1800 trở lên | van an toàn dẫn ra phễu |

Nóng bên trái, lạnh bên phải khi nhìn vào thiết bị, tim cách nhau 150. Vị trí theo phương ngang lấy đúng tim thiết bị trong mô hình; mặc định bố trí thiết bị WC xem `com-revit-mcp`.

### 4.3 Ống thoát

- Độ dốc mặc định: cỡ đến D60 dốc 3%; từ D90 trở lên dốc 2%. Nhỏ hơn thì phải có thiết kế.
- Lệnh tạo ống nhận toạ độ hai đầu, không có ô độ dốc: tính `Z cuối = Z đầu − chiều dài × độ dốc`, đầu cuối là phía trục đứng. Đọc lại cao độ hai đầu sau khi vẽ.
- Nhập ống ngang bằng Y 45° hoặc co 45°, không dùng tê vuông trên tuyến ngang. Chân trục đứng chuyển ngang bằng hai co 45°.
- Mỗi thiết bị và phễu sàn có một xi phông ngăn mùi; không lắp hai xi phông nối tiếp.
- Có thông thông tắc ở chân trục, chỗ đổi hướng và cuối tuyến dài.
- Trục thoát kéo thông hơi lên trên mái. Miệng thông hơi tránh cửa sổ, giếng trời và chỗ ngồi sân thượng.
- Ống nhánh WC đi dưới sàn WC: kiểm tra đủ khoảng cho dốc + phụ kiện + trần của phòng dưới. Tránh đi trên phòng ngủ, bếp, phòng thờ; bắt buộc thì báo.

### 4.4 Kết cấu

Trục đứng thẳng hàng qua các tầng trong hộp gen. Không xuyên cột. Xuyên dầm hoặc cắt ống sâu vào sàn thì đánh dấu và hỏi kết cấu, không tự khoét. Mỗi chỗ xuyên sàn có ống lồng và chống thấm cổ ống.

## 5. Điện

### 5.1 Vị trí (từ sàn hoàn thiện)

| Thiết bị | Mặc định |
|---|---|
| Công tắc | tâm cao 1200, phía tay nắm, cách mép khuôn cửa 150–200 |
| Ổ cắm thường | tâm cao 300–400 |
| Ổ cắm mặt bếp | cao hơn mặt bếp ít nhất 150 và dưới đáy tủ trên; mặt bếp COM cao 900 nên lấy 1100 |
| Ổ cắm đầu giường | cao 600–700, ngoài mép giường |
| Ổ cắm tủ lạnh, máy giặt | theo thiết bị, rút được phích |
| Tủ điện tầng | tâm cao 1500, khô ráo, có chỗ đứng thao tác |
| Dàn lạnh treo tường | cao từ 2200, tránh thổi thẳng đầu giường |

- Trong WC: ổ cắm, công tắc nằm ngoài vùng tắm, cách mép vùng tắm ít nhất 600; đèn và thiết bị trong vùng ẩm phải có cấp bảo vệ phù hợp. Công tắc đèn WC ưu tiên đặt ngoài cửa.
- Đèn chia đều theo khu sử dụng: khoảng tới tường bằng nửa khoảng giữa hai đèn. Tránh dầm, miệng gió, cánh tủ. Đèn bàn ăn, đèn mặt bếp căn theo đồ trong mô hình.
- Cầu thang và hành lang hai đầu dùng công tắc đảo chiều; phòng ngủ có công tắc đảo chiều đầu giường khi được yêu cầu.
- Rà với mặt bằng nội thất: không thiết bị nào nằm sau tủ kín, sau cánh cửa mở hay sau giường.

### 5.2 Mạch

- Tách mạch: chiếu sáng; ổ cắm; bếp; từng bình nóng lạnh; từng điều hòa; bơm; thang máy nếu có. Mỗi tầng có nhánh tổng riêng.
- Dây đồng tối thiểu đề xuất: chiếu sáng 1,5 mm²; ổ cắm 2,5 mm²; thiết bị lớn lấy theo công suất và catalogue. Aptomat phải bảo vệ được dây, không chọn theo thiết bị rồi để dây nhỏ.
- Ổ cắm, khu ẩm, bình nóng lạnh, ngoài trời: có chống giật 30 mA. Mọi mạch có dây tiếp địa.
- Mã mạch thống nhất giữa mặt bằng, sơ đồ tủ và bảng thống kê, ví dụ `T1-CS1`, `T1-OC1`, `T2-DH1`.

### 5.3 Ống luồn, máng

Đi thẳng ngang hoặc đứng, không đi chéo trong tường. Đi song song với ống nước thì điện nằm trên, không chung hộp với ống nước, ống gas. Điện nhẹ đi ống riêng.

## 6. Dùng MCP cho đúng

| Lệnh | Lưu ý |
|---|---|
| `revit_create_pipe` | Bỏ `systemTypeId` chỉ khi điểm đầu trùng connector hở (trong 1 mm). Kết quả `system_type_source` là `default` nghĩa là **sai hệ**: sửa ngay. Luôn truyền `pipeTypeId`, `diameter`, `levelId` |
| `revit_create_mep_fitting` | Có elbow, tee, union, cross, transition. Không có Y: dùng family Y của template bằng C#, hoặc báo thiếu |
| `revit_connect_mep_elements` | Dùng `connector_id`, không dùng số thứ tự. Khác hệ sẽ bị từ chối: sửa hệ, không ép |
| `revit_create_conduit`, `revit_create_cable_tray` | Luôn truyền type và cỡ; bỏ trống là lấy type đầu tiên |
| `revit_create_lighting_fixture` | Đèn âm trần cần `hostId` là trần |
| `revit_create_point_based_element` | Không đặt được family bám mặt. Ổ cắm, công tắc bám mặt tường phải đặt bằng C# và đọc lại host |
| Mạch điện | Chưa có lệnh tạo mạch. Tạo bằng C# khi thiết bị có connector điện; không thì ghi mã mạch vào tham số và nói rõ |

Trước khi nối hoặc sửa phần tử có sẵn: `revit_survey_change_impact`. Vẽ thử trọn một khu WC và một phòng, kiểm tra xong mới nhân ra các tầng. Không nhân nguyên tầng nếu thiết bị khác nhau.

## 7. View và sheet

- View điện nước tạo riêng từ mặt bằng kiến trúc. Nền kiến trúc nét mảnh Halftone, ống và thiết bị nổi. Mỗi hệ một màu và kiểu nét qua filter theo system type, không tô tay từng ống. In đen trắng vẫn phân biệt được nhờ kiểu nét và ký hiệu.
- Discipline, khung tên, dim, tag, tiêu đề, tỷ lệ theo `com-revit-mcp`.
- Số tờ đề xuất `MEP-01`, `MEP-02`… nếu dự án chưa có quy ước. Thứ tự: danh mục, ghi chú và bảng ký hiệu; mặt bằng cấp nước từng tầng; thoát nước từng tầng và mái; chi tiết từng WC; sơ đồ không gian cấp, thoát; chiếu sáng; ổ cắm; điều hòa; điện nhẹ; sơ đồ nguyên lý tủ điện; thống kê vật tư.
- Tag ống: hệ, cỡ, độ dốc và chiều chảy với ống thoát. Tag thiết bị: mã mạch, cao độ lắp khi khác mặc định.
- Dim định vị đầu chờ tới mặt tường hoàn thiện hoặc trục, không dim tới thiết bị di động.
- Mọi ký hiệu trên mặt bằng có trong bảng ký hiệu. Chỗ chưa có số liệu ghi "CHỜ SỐ LIỆU", không điền số giả.

## 8. Kiểm tra trước khi giao

- [ ] `revit_find_mep_disconnects`: mỗi đầu hở có lý do (đầu chờ, miệng thông hơi) hoặc đã sửa.
- [ ] `revit_list_mep_systems`: không có hệ lạ, không ống nào sai hệ.
- [ ] Mọi ống thoát dốc đúng chiều, đủ độ dốc, không có đoạn ngược.
- [ ] Mọi thiết bị vệ sinh có đủ cấp, thoát, xi phông.
- [ ] `revit_clash_detection`: ống với dầm, cột, sàn; ống với máng điện. Phân biệt xuyên sàn chủ ý với lỗi.
- [ ] Mọi phòng có đèn, công tắc, ổ cắm; không thiết bị nào bị đồ che.
- [ ] Mỗi thiết bị điện thuộc một mạch; mạch khớp sơ đồ tủ.
- [ ] Thống kê: chiều dài ống theo hệ và cỡ, phụ kiện, thiết bị. Chiều dài là theo mô hình, chưa cộng hao hụt.
- [ ] Đã xem 3D và từng sheet bằng ảnh thực.

Báo cáo: đã vẽ gì theo tầng và hệ; đầu nào chưa nối; va chạm còn lại; danh sách số đề xuất cần kỹ sư duyệt; family còn thiếu.