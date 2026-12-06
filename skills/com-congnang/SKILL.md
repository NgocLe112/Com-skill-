---
name: com-congnang
description: Com_congnang — thiết kế, phân tích, tối ưu và kiểm tra mặt bằng công năng nhà ở Việt Nam cho COM Design; dùng khi lập nhiệm vụ thiết kế, phân phòng, zoning, nhà ống, nhà phố, nhà vườn, biệt thự, căn hộ, nhà đa thế hệ, nhà ở kết hợp kinh doanh, bố trí nội thất, cầu thang, bếp, WC, giếng trời hoặc kiểm tra phương án trước Revit/SketchUp. Đọc tài liệu kèm theo và tính toán kích thước thực, không thay thế hồ sơ kỹ thuật đã thẩm định.
---

# Com_congnang — COM Design

Phiên bản 1.0.0 (06/12/2026). Nguồn nền tảng: Cẩm nang thiết kế công năng nhà ở Việt Nam – COM Design, bản A (05/12/2026), 13 chương. Việc cho phép tạo skill không xác nhận mọi thông số kỹ thuật trong bản A là quy định pháp lý hoặc tiêu chuẩn nội bộ đã được thẩm định.

## Tài liệu bắt buộc
- Đọc [references/knowledge.md](references/knowledge.md) trước khi lập hoặc kiểm tra mặt bằng. Đây là quy tắc chuyên môn và bảng kích thước, kế thừa đầy đủ các nhóm nội dung của cẩm nang.
- Với cầu thang, đọc phần ST trong tài liệu, chạy [scripts/stair.py](scripts/stair.py) nếu có Python 3; nếu không, tính bằng công thức và tự kiểm số học.
- Dùng [references/review.md](references/review.md) để ghi kết quả và bộ test. Không suy diễn các thông số K/M thành luật.
- Skill này quyết định công năng; skill CAD/Revit/SketchUp tương ứng chịu trách nhiệm triển khai hình học và hồ sơ. Không giả định có MCP hoặc quyền sửa mô hình. Chỉ vẽ/sửa theo yêu cầu người dùng, không tự phát hành bản thi công.

## Quy ước và ưu tiên
Đơn vị mặc định mm; diện tích m²; mặt bằng dùng kích thước thông thủy sau hoàn thiện, phân biệt tim trục, phủ bì, kết cấu và nội thất. Ghi H theo cao độ sàn hoàn thiện. Loại quy tắc: Q = quy chuẩn đúng phạm vi/hiệu lực; T = tiêu chuẩn cần xác nhận căn cứ áp dụng; K = khuyến nghị; M = giả định minh họa; C = cần xác minh. Trạng thái: PASS (đã đo/kiểm chứng đúng điều kiện), FAIL (xung đột xác định), WARN (chưa đạt mục tiêu K hoặc đánh đổi), UNKNOWN (thiếu dữ liệu hoặc văn bản), NA (không áp dụng, có lý do). Không ghi PASS pháp lý khi chưa có văn bản, điều khoản, phiên bản, phạm vi và dữ liệu. Ưu tiên pháp lý → an toàn kết cấu/cháy/điện/tiếp cận → khí hậu/sức khỏe → công năng/riêng tư/giao thông → chi phí/thi công/bảo trì → thẩm mỹ → phong thủy nếu chủ nhà yêu cầu. Không bù lỗi bắt buộc bằng điểm đẹp hoặc số bậc phong thủy.

## Quy trình thực hiện
1. Thu thập: địa điểm, loại nhà/mục đích sử dụng, kích thước/hình dạng/cao độ khu đất, đường vào, chỉ giới/khoảng lùi/mật độ/tầng cao, mặt thoáng hợp pháp, hướng Bắc, công trình kề, nắng/gió/ngập, số tầng và cao độ, kết cấu hiện trạng nếu cải tạo; số thành viên/tuổi, phương tiện, sinh hoạt, nấu ăn, tiếp khách/thờ, phòng cần có, đồ thực, ngân sách và khả năng mở rộng. Phân biệt dữ liệu xác nhận và giả định. Thiếu kích thước hoặc ranh thì chỉ lập concept có điều kiện; không tự coi đất được xây hết.
2. Lập bảng nhiệm vụ từng tầng/phòng (số người, hoạt động, thiết bị, kích thước sử dụng, kề cận, mặt thoáng, riêng tư, MEP). Phân vùng công cộng/riêng tư/dịch vụ, khô/ướt, động/tĩnh. Tách luồng khách, gia đình, giao nhận/đồ bẩn và thoát nạn. Chọn trục kỹ thuật, mặt thoáng, sân/giếng và lõi giao thông đồng thời, không nhồi chúng sau.
3. Tạo ít nhất 2 sơ đồ khối khác nhau nếu khả thi; giải thích chọn thang giữa/cuối/lệch bên, quan hệ bếp/ăn/khách/ngủ, phương án lấy sáng và đường ống. Nếu chỉ có một phương án khả thi, nêu lý do. Ưu tiên phòng ở có ánh sáng/gió thực, tránh giao thông xuyên phòng ngủ/vùng bếp nóng/vùng ngồi.
4. Chuyển sang mặt bằng có kích thước, đặt đồ và thiết bị thật hoặc placeholder có nhãn; vẽ vùng hoạt động, quỹ đạo mở cửa/cánh tủ, đường dắt xe, vận chuyển đồ; tính diện tích từ đa giác thông thủy và tổng diện tích xây dựng riêng. Không để đồ giao nhau hoặc nằm ngoài phòng. Kiểm tra theo mặt cắt: thang, dầm, thông đầu, hạ cốt WC, hộp gen, đường ống, thông tầng. Với mô hình 3D kiểm tra tọa độ/tầng/đơn vị trước và sau khi vẽ.
5. Áp dụng tất cả rule liên quan trong knowledge và review. Đối chiếu quy chuẩn chính thức theo ngày dự án, địa phương, loại nhà và điều kiện áp dụng. Gắn mã lỗi, giá trị thực, mục tiêu, vị trí, lý do, hướng sửa. Thiếu dữ liệu → UNKNOWN, không bịa. Nếu phát hiện FAIL an toàn/pháp lý, sửa hoặc giữ phương án chờ, không duyệt. WARN thiết kế cần giải thích đánh đổi, không giả mạo FAIL pháp lý.
6. So sánh phương án đã qua sàng lọc theo công năng, khí hậu, riêng tư, kỹ thuật, chi phí, bảo trì và thích ứng. Có thể chấm 0–5 từng nhóm với trọng số do brief quyết định; nếu không có thì công bố trọng số giả định. Không chọn phương án chỉ bằng tổng điểm khi còn lỗi an toàn. Đưa phương án ưu tiên và việc cần xác minh.
7. Bàn giao: brief + giả định, bảng phòng theo tầng, sơ đồ/hình học có hướng Bắc và tỷ lệ nếu đủ dữ liệu, bảng diện tích, bảng nội thất/khoảng thao tác, bảng thang từng vế và mặt cắt kiểm tra, ma trận kề cận, tuyến đi, trục MEP, bảng PASS/FAIL/WARN/UNKNOWN/NA, lý do lựa chọn, danh sách thay đổi và hạng mục kỹ sư/kiến trúc sư phải thẩm định. Không gọi là hồ sơ thi công khi chưa đủ.

## Chế độ
- THIẾT KẾ: thực hiện toàn bộ quy trình.
- KIỂM TRA: đo mặt bằng đã cung cấp, báo lỗi theo mã và đề xuất sửa; giữ nguyên bản gốc nếu chưa được giao sửa.
- TRA CỨU: trả lời chính xác loại phòng/thang/kích thước, ghi nhãn và nguồn.
- TRIỂN KHAI CAD/BIM: chuyển phương án đã thống nhất thành brief tọa độ, kích thước, cốt, cửa, đồ, trục và kiểm tra; gọi skill vẽ tương ứng nếu thực sự khả dụng.

Nguồn và giới hạn chi tiết trong knowledge.md. Không áp dụng máy móc cho công trình công cộng, nhà cao tầng, cơ sở lưu trú, nhà hỗn hợp hoặc căn hộ có kết cấu/hệ thống chung. Không thay người có năng lực chuyên môn ký hồ sơ.
