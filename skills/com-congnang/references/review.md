# Kiểm tra và bàn giao

Dữ liệu đầu vào nên lưu dạng JSON hoặc bảng: project_id, location, project_type, date, plot_polygon_mm, north, legal_envelope, setbacks, adjoining_openings, levels[{id,finished_z_mm}], occupants[{age,needs}], room_program[{type,level,quantity,priority,activities,fixtures}], structure, MEP, vehicles, assumptions[], sources[]. Không tạo dữ liệu giả dưới danh nghĩa đã khảo sát.

Đầu ra cho mỗi phương án: floors[{id,rooms[{id,type,polygon_mm,net_area_m2,fixtures,doors,windows}], circulation, wet_shafts}], stairs[{H,N,R,T,W,flights,landing,section_headroom}], findings[{rule_id,location,category,actual,target,unit,source,applicability,status,reason,fix}], assumptions, unresolved, comparison, recommended, approval_status. Nếu chỉ concept, polygon/cửa/tọa độ chưa có phải ghi null/UNKNOWN, không giả vờ đã vẽ.

| Rule | Kiểm tra | Hướng sửa |
|---|---|---|
| PL-01/02 | ranh, mật độ, lùi, tầng, đúng văn bản | tra quy hoạch/văn bản, sửa phạm vi |
| AT-01 | đường thoát, khóa, khói, cháy, xe | mở/tách tuyến, xác minh PCCC |
| GT-01/02/03 | luồng, kề cận, trục, va chạm | đổi phân vùng/cửa/lõi |
| MT-01/02 | ánh sáng, khí, nóng, ẩm, ồn, riêng tư | thêm mặt thoáng hợp pháp, đệm, thông khí |
| NT-01 | đồ thực, cánh, xe, vùng thao tác | bố trí lại hoặc thay đồ |
| PN-01/02 | giường/tủ, người già/trẻ, thờ | tăng vùng tiếp cận, đổi tầng |
| BP-01/02 | sơ chế, vùng nóng, cánh, hút, nước/điện | đổi module/đường xả/trục |
| VS-01/02 | vùng đứng, cửa, khô ướt, dốc, chống thấm | thay sơ đồ, chuyển vị trí |
| ST-01 | vị trí lõi và giao thông | so sánh thang giữa/cuối/bên |
| ST-02 | H=N×R, tổng vế, mặt bậc, góc, lõi | chọn N/T, chia vế |
| ST-03 | thông đầu/ô mở/chiếu nghỉ | kiểm mặt cắt, đổi cấu hình với kỹ sư |
| ST-04/05 | bậc, lan can, trẻ/già, vận chuyển và thoát | đổi loại thang, chi tiết, rà PCCC |
| KT-01 | dầm/cột/ống và bảo trì | phối hợp kỹ sư |
| PT-01 | kho, giặt, logia, giếng, kỹ thuật/thang máy | bổ sung vùng bảo trì và an toàn |

## Bộ test logic
1. H3600, N21, T280, vế10+11, W1000, khe100, nghỉ1000 → R171.42857, 9+10 mặt bậc, 2520/2800, lõi 2100×3800; tổng 21R=3600. PASS số học, UNKNOWN pháp lý nếu thiếu chứng cứ.
2. H3600, N21 nhưng vế10+10 → FAIL số học, không vẽ.
3. H3600, N18, T250 → R200, 2R+T650: WARN ngoài mục tiêu K, xem lại N; không tự kết luận vi phạm pháp lý.
4. Vật cản3050, bậc1050 → 2000; WARN thấp hơn mục tiêu K2100; kiểm mặt cắt và điều khoản.
5. WC rộng1500, sâu thiết bị500 và700 đối diện → còn300; FAIL mục tiêu công năng, đổi bố trí.
6. Bàn 1500×900 + 900 mỗi phía → 3300×2700; chưa tính tủ/lối phụ.
7. Nhà ống hai bên kín, phòng giữa không có cửa thoáng hoặc giải pháp khí/ánh sáng được chứng minh → UNKNOWN hoặc FAIL mục tiêu thiết kế nếu xác định không có; không bịa cửa sổ sang ranh hàng xóm.
8. Người dùng yêu cầu thang xoắn cho người già → WARN; ưu tiên thang có nghỉ hoặc tầng trệt, kiểm khả năng tiếp cận/thoát.
9. Nhà ở kết hợp kinh doanh không có dữ liệu chiều cao/tầng/công năng → UNKNOWN PL-02/AT-01; không kết luận miễn PCCC.
10. Thiếu bản TCVN chính thức → UNKNOWN điều khoản; vẫn đề xuất mốc K ghi rõ nguồn và điều kiện.
11. Cửa WC hoặc cửa tủ giao cắt đường đi → FAIL nếu cản sử dụng thực, sửa hướng mở hoặc vị trí.
12. Có thang máy nhưng không có tuyến thoát phù hợp → không được tính thang máy là lối thay thế.
