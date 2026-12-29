---
name: "com-ket-cau"
description: "Dựng kết cấu bê tông cốt thép nhà ở trong Revit qua MCP cho COM Design: móng, cột, dầm, sàn, thang, cốt thép, sheet KC, thống kê thép và đối chiếu khối lượng."
---

# Kết cấu trong Revit cho COM Design

Áp dụng cho nhà ở bê tông cốt thép toàn khối: nhà cấp 4, nhà phố, nhà ống, biệt thự, cải tạo nâng tầng. Nhà thép, dự ứng lực, tầng hầm, cao tầng: chỉ dựng theo thiết kế được cấp.

## 1. Ưu tiên và giới hạn

1. Yêu cầu của người dùng → bản vẽ hoặc thuyết minh kết cấu → `com-revit-mcp` → skill này. Đọc `com-revit-mcp` trước; trái nhau thì theo `com-revit-mcp`.
2. Skill này **dựng hình, bố trí thép theo số liệu có sẵn và triển khai bản vẽ**. Không tính nội lực, không kết luận "đủ chịu lực".
3. Chọn mức làm theo đầu vào:

| Đầu vào | Được làm | Không làm |
|---|---|---|
| Chỉ có kiến trúc | Khung sơ bộ bằng tiết diện mặc định COM, cảnh báo chỗ bất hợp lý; tờ ghi "SƠ BỘ" | Thép, móng chi tiết, số cọc |
| Có mặt bằng kết cấu, tiết diện | Khung, móng, sàn đúng thiết kế | Tự nghĩ thép |
| Có thiết kế thép | Đủ mô hình thép, chi tiết, thống kê | Tự sửa thép; mâu thuẫn thì ghi và hỏi |

4. Không có báo cáo địa chất hoặc thiết kế móng thì không tự chọn loại móng, sức chịu tải, chiều dài cọc.
5. Nhà cải tạo: phân biệt phase cũ, mới. Khoan, cắt, chồng tải lên cấu kiện cũ phải có kỹ sư xác nhận.

## 2. Kiểm tra trước khi dựng

- Đọc trục, level, cột, dầm, sàn đang có. `com-revit-mcp` đã dựng cột, dầm, sàn trong mô hình kiến trúc: **dùng lại, không dựng chồng cái thứ hai**. File kết cấu riêng thì link kiến trúc và chép trục, level.
- Kiểm tra type móng, cột, dầm, sàn, RebarBarType, RebarShape, tag. Thiếu tiết diện thì nhân bản type, đặt tên theo kích thước thật, đọc lại b, h.
- Lập bảng cấu kiện trước khi vẽ: mã | trục | tầng | tiết diện | cao độ | nguồn (tờ, vị trí). Ô không có nguồn ghi "cần xác nhận".
- Phân biệt cốt hoàn thiện và cốt kết cấu. Bản vẽ kết cấu có cốt riêng thì theo nó; không có thì giữ cách đặt sàn của `com-revit-mcp` và ghi rõ trên tờ.

## 3. Dựng khung

Trình tự: móng → cổ cột, giằng móng → cột → dầm chính → dầm phụ → sàn → thang → lanh tô, mái.

| Cấu kiện | Quy tắc |
|---|---|
| Móng | Đúng cao độ đáy và lớp lót. Móng sát ranh không lấn qua ranh đất. Đáy hai móng cạnh nhau lệch cao độ thì báo |
| Giằng móng | Nối tim cột; đỡ tường tầng trệt. Kiểm tra với ống thoát chôn nền |
| Cột | Liên tục qua các tầng. Đổi tiết diện tại mặt sàn, giữ đúng mặt căn (tim, mép ngoài) theo bản vẽ. Cột tầng trên không có cột dưới thì phải có dầm đỡ theo thiết kế, báo rõ |
| Dầm | Đầu dầm tới cột hoặc dầm đỡ. Mặt trên dầm bằng mặt sàn trừ khi bản vẽ ghi dầm nổi, dầm lật. Đọc lại cao độ mặt trên vì đường định vị của family có thể không ở mặt trên |
| Dầm phụ | Đặt dưới tường nặng, quanh lỗ thang, lỗ thông tầng, mép ban công. Tường xây trên sàn không có dầm thì báo |
| Sàn | Biên tới mép ngoài dầm biên; khoét lỗ thang, giếng trời, hộp gen. WC, ban công, sân thượng hạ cốt theo bản vẽ |
| Thang | Bản thang và chiếu nghỉ có dầm hoặc vách đỡ. Hình học bậc theo `com-revit-mcp` |
| Lanh tô | Mỗi ô cửa trong tường xây, trừ khi dầm ngay trên cửa; gác hai bên theo thiết kế |

**Cảnh báo sơ bộ theo kinh nghiệm** (chỉ để hỏi kỹ sư, không dùng để tự đổi tiết diện):

- Dầm chính cao ngoài khoảng nhịp/12 đến nhịp/8; dầm phụ ngoài nhịp/20 đến nhịp/12.
- Dầm công xôn, ban công vươn trên 1200.
- Sàn mỏng hơn cạnh ngắn/40 (bản hai phương) hoặc cạnh ngắn/35 (bản một phương).
- Thông thủy dưới dầm nhỏ hơn 2000 ở thang hoặc lối đi; đáy dầm đè đầu cửa, cửa sổ.
- Cột 220 cho nhà nhiều tầng hoặc nhịp lớn.

## 4. Cốt thép

Chỉ dựng khi có thiết kế thép. Làm trọn một cấu kiện mỗi loại, kiểm tra xong mới nhân ra.

- **Lớp bảo vệ:** theo bản vẽ. Bản vẽ không ghi thì đề xuất, đối chiếu TCVN 5574:2018 và yêu cầu chịu lửa: trong nhà khô 20, nơi ẩm 25, ngoài trời 30, tiếp xúc đất có lót 40 (mm), và không nhỏ hơn đường kính thanh. Đo từ mặt bê tông tới **thép ngoài cùng**, tức mặt ngoài đai.
- **Số thanh** theo bước a: `floor(chiều dài phân bố / a) + 1`, chiều dài phân bố đã trừ lớp bảo vệ.
- **Neo, nối, móc, uốn:** theo bản vẽ hoặc bảng của kỹ sư. Không tự lấy 30D, 40D rồi coi là đúng: chiều dài phụ thuộc mác bê tông, nhóm thép, vùng chịu lực.
- **Nối thép:** so le; tránh vùng ứng suất lớn. Vị trí nối theo bản vẽ, thanh thương phẩm dài 11,7 m.
- **Đai:** phân vùng gối, giữa nhịp và trong nút theo bản vẽ; móc đai xoay so le.
- **Sàn:** nhịp giữa thép chịu lực ở lớp dưới; gối và ban công công xôn thép chịu lực ở **lớp trên**. Phương ngắn của bản hai phương nằm ngoài. Đây là lỗi nguy hiểm, luôn xem lại bằng mặt cắt.
- **Dầm giao nhau:** thép dầm phụ, dầm chính không đè nhau; có đai hoặc cốt treo tại chỗ dầm phụ gác nếu thiết kế có.
- **Lỗ mở:** thép gia cường quanh lỗ theo thiết kế; thiếu thì hỏi.
- Đặt Partition và số hiệu thanh để bảng thống kê gom đúng; số hiệu trùng bản vẽ.

## 5. Dùng MCP cho đúng

| Lệnh | Lưu ý |
|---|---|
| `revit_create_structural_column` | Truyền `type_id`, `level_id`, `height_mm`; đọc lại level đỉnh và offset |
| `revit_create_structural_beam` | Truyền đủ Z hai đầu và level; đọc lại cao độ mặt trên |
| `revit_create_foundation_isolated` | Có `host_column_id` thì vị trí lấy theo cột; vẫn kiểm tra cao độ đáy |
| `revit_create_foundation_wall` | Cần tường có sẵn làm host |
| `revit_create_surface_based_element` | Chỉ nhận đường bao ngoài: lỗ mở, hạ cốt phải làm thêm và kiểm tra |
| `revit_create_rebar_set` | Chỉ tạo thanh **thẳng**. Thanh có móc, uốn dùng C# `Rebar.CreateFromCurves`. Luôn truyền `bar_type_id` |
| `revit_create_rebar_stirrup` | Tạo **một** đai theo shape. Rải đai theo bước bằng C# `SetLayoutAsMaximumSpacing` theo từng vùng. Kiểm tra kích thước đai khớp tiết diện trừ lớp bảo vệ |

- Lệnh để trống type sẽ lấy type đầu tiên trong file: luôn truyền type rõ ràng.
- Thép chỉ gắn được vào host bê tông hợp lệ. Sàn kiến trúc cần bật tham số Structural mới đặt thép: chỉ bật khi được giao dựng thép, bật trên chính sàn đó, và báo lại.
- Hết giờ thì đếm lại bằng `revit_list_rebar` trước khi gửi lại, tránh thép trùng. Chia lô theo cấu kiện.
- Mô hình nhiều thép rất nặng: hỏi trước khi dựng thép cả nhà. Phương án nhẹ là dựng thép cho cấu kiện điển hình và lập bảng cho phần còn lại.

## 6. View và sheet KC

- Discipline, khung tên, tỷ lệ, dim, tag, tiêu đề theo `com-revit-mcp`. Trong view KC, làm mờ hoặc ẩn tường xây, cửa, nội thất bằng filter hoặc template riêng, không sửa view kiến trúc.
- Số tờ đề xuất `KC-01`, `KC-02`… nếu dự án chưa có quy ước. Thứ tự: danh mục và ghi chú chung; mặt bằng móng; chi tiết móng, giằng; định vị cột; chi tiết cột; mặt bằng dầm sàn từng tầng; chi tiết dầm; thép sàn lớp dưới; thép sàn lớp trên; thang; lanh tô và chi tiết; thống kê thép.
- Ký hiệu thống nhất: móng `M`, giằng `GM`, cột `C`, dầm `D`, sàn `S`, lanh tô `LT`. Cùng tiết diện nhưng khác thép thì khác mã.
- Ghi thép: `2Ø16`, `Ø8a150`. Mỗi thanh có số hiệu trùng bảng thống kê.
- Mặt bằng dầm sàn: mã và tiết diện dầm, bề dày và cốt sàn, lỗ mở, vùng hạ cốt, dim trục và dim lệch tim.
- Dầm: mặt đứng kèm mặt cắt ở gối và giữa nhịp, vùng đai có dim. Hình trích chi tiết tối thiểu 1:25.
- Ghi chú chung ghi mác bê tông, nhóm thép, lớp bảo vệ, tiêu chuẩn theo thiết kế; thiếu ghi "CHỜ KỸ SƯ".
- Tờ có số liệu đề xuất phải mang dòng "CẦN KỸ SƯ KẾT CẤU DUYỆT".

## 7. Thống kê và đối chiếu

- Khối lượng thép: `D² / 162,2 × chiều dài` (D mm, m, kg). Gom theo đường kính và nhóm thép. Hao hụt ghi riêng.
- Bê tông chỗ giao cột–dầm–sàn chỉ tính một lần.
- So với bảng trong bản vẽ: số lượng cấu kiện khớp 100%; bê tông lệch trong 1%; thép lệch trong 3%. Vượt thì tìm nguyên nhân, **không chỉnh số cho khớp**.
- Bảng trong bản vẽ tự mâu thuẫn: ghi vào danh sách hỏi kỹ sư.

## 8. Kiểm tra trước khi giao

- [ ] Không cấu kiện trùng (`revit_find_overlapping_elements`); số lượng theo tầng khớp bảng cấu kiện.
- [ ] `revit_analyze_structural_connections`: đầu dầm nào không nối đều có lý do.
- [ ] Đường truyền tải liền: sàn → dầm → cột → móng; không cột, tường nặng nào lơ lửng.
- [ ] `revit_clash_detection`: dầm với cửa, thang; móng, giằng với ống ngầm; dầm với ống điện nước.
- [ ] Lỗ thang, giếng trời, hộp gen khớp kiến trúc.
- [ ] Thép nằm trong bê tông, đúng lớp trên hay dưới, đủ lớp bảo vệ; đã xem mặt cắt từng loại cấu kiện.
- [ ] Số hiệu, số lượng thép khớp giữa hình và bảng.
- [ ] Đã xem từng sheet bằng ảnh thực.

Báo cáo: cấu kiện đã dựng theo tầng; số lấy từ thiết kế, số mặc định, số đề xuất; mâu thuẫn trong bản vẽ; cảnh báo cần kỹ sư kết cấu trả lời.