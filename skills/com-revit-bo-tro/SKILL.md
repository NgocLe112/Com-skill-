---
name: "com-revit-bo-tro"
description: "Bổ trợ com-revit-mcp của COM Design: đo ảnh phác, dựng từ CAD, bẫy API Revit, rà lỗi mô hình, bóc khối lượng ra Excel, chỉnh mô hình theo ảnh concept. Dùng kèm, không thay com-revit-mcp."
---

# Bổ trợ vẽ Revit cho COM Design

Phần rút chọn và viết lại từ HP-skill-revit-VN của HuuPhucGL (chủ kho xác nhận đã được tác giả cho phép), đã bỏ mọi quy ước riêng của tác giả và mọi chỗ trái với `com-revit-mcp`.

## 1. Thứ tự ưu tiên

1. Yêu cầu của người dùng trong lần giao việc.
2. Bản vẽ, số liệu đầu vào.
3. `com-revit-mcp` và các file tham chiếu của nó.
4. Skill này.

**Luôn đọc `com-revit-mcp` trước.** Hai bên khác nhau thì theo `com-revit-mcp`. Skill này không đặt quy ước về template, tên trục, tên level, type, số bậc thang, khung tên, số tờ, tỷ lệ, dim, tag: những thứ đó chỉ lấy ở `com-revit-mcp`.

## 2. Chọn phần cần dùng

| Việc | Đọc mục |
|---|---|
| Dựng từ ảnh phác, ảnh mặt bằng | 4 |
| Dựng từ CAD | 5 |
| Viết C# hoặc lệnh báo lỗi | 6 |
| Kiểm tra mô hình | 7 |
| Bóc khối lượng từ Revit | 8 |
| Từ concept, phối cảnh AI về mô hình | 9 |

## 3. An toàn khi làm

- Đầu phiên: `revit_health`, `revit_list_available_targets`, `revit_get_document_state`. Xác nhận đúng file trước khi ghi.
- Tạo và sửa trong phạm vi được giao thì làm luôn rồi báo ID. Xóa phần tử không do mình vừa tạo thì liệt kê ID, loại, tầng, lý do và hỏi trước.
- Trước khi sửa lớn trên file có sẵn, đề nghị sao lưu. `revit_save_checkpoint` có thể lưu đè file đang làm, nên chỉ gọi khi người dùng đồng ý. Người dùng yêu cầu chưa lưu thì không gọi.
- Lệnh báo hết giờ không có nghĩa là thất bại. Đọc trạng thái và mô hình trước khi gửi lại.
- Báo cáo tách ba phần: số lấy từ đầu vào, số mặc định COM, số tự suy ra cần duyệt.

## 4. Dựng từ ảnh phác hoặc ảnh mặt bằng

1. Đo bằng điểm ảnh của file gốc, không ước lượng trên ảnh hiển thị vì ảnh có thể đã co giãn.
   - Cộng điểm tối theo cột và theo hàng để tìm nét tường.
   - Ảnh nghiêng hoặc méo thì nắn thẳng trước.
   - Tính tỷ lệ mm/px riêng cho hai phương từ kích thước đã biết. Hai tỷ lệ lệch trên 2% thì ảnh còn méo hoặc đọc sai dim.
2. Lập bảng toạ độ trước khi dựng: tim tường (hai đầu, dày), cửa (tường, vị trí, rộng, hướng mở), thang, phòng. Gốc đặt tại giao trục góc trái mặt tiền.
3. Vẽ bảng toạ độ đè lên ảnh gốc. Lệch thấy được bằng mắt thì sửa bảng, chưa dựng.
4. Tổng các nhịp phải bằng kích thước tổng. Lệch thì nêu chỗ lệch, không tự chia đều.
5. Chỉ hỏi thứ quyết định hình học mà ảnh và mặc định COM đều không có: số tầng ("2 lầu" có thể là trệt + 1 hoặc trệt + 2), cao tầng, kiểu mái, mặt bằng tầng trên. Không mặc nhiên coi các tầng giống nhau.
6. Dựng xong kiểm tra lối đi: chân thang và chiếu nghỉ đầu thang thông ra hành lang, mọi phòng vào được.

## 5. Dựng từ CAD

- Đọc file CAD đã link bằng `revit_list_linked_cad`. Chưa có thì đưa vào bằng `revit_import_cad_to_view` hoặc nhờ người dùng link, đơn vị mm, đúng level.
- Kiểm tra một kích thước đã biết sau khi link. Sai đơn vị thì dừng, sửa link trước.
- Tim tường = đường giữa hai nét song song; bề dày = khoảng cách hai nét. Bề dày không khớp type nào thì báo số đo, không tự làm tròn. Phân biệt nét lõi tường với nét trát.
- Tường khép kín phải trùng điểm đầu, điểm cuối để đặt được Room.

## 6. Bẫy API đã biết

Ưu tiên lệnh có sẵn của MCP. Chỉ dùng `revit_send_code_to_revit` khi không có lệnh phù hợp; chạy `compile_only` trước với đoạn có ghi.

| Bẫy | Cách làm đúng |
|---|---|
| Chép mã mẫu của MCP khác | `rvt-mcp` dùng biến `doc`, `uidoc`, `app` và **phải tự mở Transaction** kèm `SafeFailuresPreprocessor`. Mã dùng `document` hoặc tự có Transaction sẵn là của MCP khác, phải sửa |
| ID theo đời Revit | Từ Revit 2024 dùng `ElementId.Value`; đời trước dùng `IntegerValue` |
| Đơn vị | Nội bộ là feet. Đổi bằng `UnitUtils`, đúng một lần |
| Một transaction quá lớn | Một lỗi làm hủy cả khối. Tách theo nhóm việc, đọc kết quả `Commit()` |
| Cửa tầng trên báo không cắt được tường | Điểm đặt phải ở đúng cao độ level của tường, không để z = 0 |
| Cửa sát chỗ giao tường | Dời khỏi chỗ giao, chừa đủ khuôn |
| Room báo không khép kín dù tường kín | Kiểm tra phase của Room trùng phase tường, và level đó đã có view mặt bằng |
| Đổi cao độ level không ăn | Gán qua tham số `LEVEL_ELEV`, đọc lại |
| Đồ đạc nằm sai cao độ | Vài family tự cộng cao độ. Sau khi đặt, so đáy khung bao với mặt sàn rồi bù offset |
| Đồ lệch tâm hoặc sai hướng | Điểm chèn có thể không ở tâm. Đo khung bao, xoay, rồi dời tâm khung bao về đúng chỗ |
| `View.Scale` không đổi | View template đang khóa. Đổi ở template hoặc bỏ khóa đúng tham số đó |
| Đổi số hàng loạt tờ bị trùng | Đổi qua số tạm trước, rồi mới gán số cuối |

## 7. Rà lỗi mô hình

Mặc định chỉ đọc. Dùng `revit_analyze_model_statistics`, `revit_get_model_warnings_summary`, `revit_find_overlapping_elements`, `revit_export_room_data`.

| Mức | Lỗi | Hậu quả |
|---|---|---|
| Nghiêm trọng | Tường, sàn trùng; phòng hở; cửa không khoét tường; phần tử sai level | Sai hình và khối lượng |
| Cần sửa | Type, level, sheet sai quy ước `com-revit-mcp`; cửa thiếu rộng/cao | Sai hồ sơ, sai bảng thống kê |
| Lưu ý | Cảnh báo nhẹ, type thừa | Dọn trước khi phát hành |

- Mỗi dòng ghi ID, tầng, mô tả, cách sửa. Danh sách dài thì gom theo loại, nêu 10 nhóm nhiều nhất và tổng số còn lại.
- Hai tường sát nhau khác loại có thể là lớp ốp cố ý: hỏi, không kết luận lỗi.
- Tô màu để chỉ lỗi thì xóa màu sau khi xem xong.
- Người dùng chỉ ra một lỗi: sửa lỗi đó rồi tìm lỗi cùng loại trong cả mô hình.

## 8. Bóc khối lượng từ mô hình

1. Chạy mục 7 trước. Còn lỗi nghiêm trọng thì báo, vì số sẽ sai.
2. Chốt phạm vi (cả nhà hay một tầng, thô hay cả hoàn thiện) và cách đo. Chưa có định mức thì ghi "CHƯA XÁC NHẬN", vẫn bóc khối lượng, không gán mã hiệu hay đơn giá.
3. Lấy số liệu gốc bằng `revit_export_elements_data`, `revit_get_material_quantities`, `revit_get_room_openings`, `revit_compute_room_finishes`; giữ nguyên bản gốc để truy lại.
4. Lập Excel có công thức sống, làm tròn 2 số lẻ. Ô số liệu gốc tô nền riêng, ô tính là công thức, không gõ số cứng vào ô kết quả.

| Sheet | Cách tính |
|---|---|
| Tường xây | (Dài × cao − Σ ô cửa) × bề dày **lõi gạch**, không gồm lớp trát; diễn giải từng ô cửa bị trừ |
| Bê tông | Theo thể tích hình học; chỗ giao cột–dầm–sàn chỉ tính một lần, ghi rõ tính về cấu kiện nào |
| Ván khuôn | Theo mặt tiếp xúc, trừ mặt giao nhau; ghi là số cần duyệt |
| Trát, sơn | Trát trong theo chu vi phòng × cao trát thực, trừ cửa; tường ngoài tính riêng |
| Lát, ốp | Lát theo diện tích phòng; ốp WC theo chiều cao ốp trong mô hình |
| Cửa | Theo mã, rộng × cao, số lượng |
| Tổng hợp | SUMIF từ các sheet trên |

5. Đối chiếu với số Revit tự tính. Lệch trên 3% thì tìm nguyên nhân: tường tính trùng góc, sàn hoàn thiện lẫn sàn kết cấu, phòng hở.
6. Mô hình không có thép thì không có khối lượng thép. Nói rõ, không ước lượng theo kg/m² rồi ghi như số bóc được.

## 9. Từ ảnh concept về mô hình

1. Xuất ảnh nền sạch từ Revit: mặt tiền, phối cảnh ngang tầm mắt, phối cảnh trên cao; ẩn level, trục, section box.
2. Chỉ đưa ảnh lên dịch vụ AI bên ngoài khi người dùng yêu cầu. Người dùng chọn phương án.
3. Lập bảng: chi tiết trong ảnh | cách dựng trong Revit | kích thước đề xuất | dựng được không. Loại các chi tiết AI vẽ sai thực tế: cửa hoặc ban công ở tường giáp nhà bên, thay đổi số tầng, kết cấu không có gối đỡ.
4. Người dùng duyệt bảng rồi mới sửa mô hình.
5. Xuất lại đúng góc nhìn cũ, đặt cạnh ảnh concept để so.

## 10. Trước khi báo xong

- [ ] Đã đọc `com-revit-mcp` và không làm trái nó.
- [ ] Đọc lại số lượng, level, kích thước từ mô hình, và đã xem ảnh thực.
- [ ] Báo rõ phần chưa làm, số cần duyệt, file đã lưu hay chưa.