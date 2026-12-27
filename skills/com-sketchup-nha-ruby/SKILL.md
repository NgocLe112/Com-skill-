---
name: com-sketchup-nha-ruby
description: Dựng hoặc chỉnh mô hình ý tưởng nhà phố, nhà vườn Việt Nam bằng SketchUp Desktop qua MCP Ruby, có mặt bằng, cửa, nội thất, mặt đứng, phối cảnh, mái Nhật hoặc mái Thái. Dùng khi cần vẽ trên HomePC theo yêu cầu kích thước đất, công năng, hoặc ảnh mặt bằng; bổ trợ com-sketchup-mat-bang. Không dùng Python SDK Trimble và không thay thế hồ sơ thi công.
---

# COM SketchUp Nhà – Ruby

Bản Ruby độc lập của COM, tham khảo hướng tiếp cận nhà phố/nhà vườn của LU Studio (https://lustudio.vn/ai), không sao chép thư viện Python của LU. Bản LU gốc: dùng skill `dung-nha-pho-sketchup` với Trimble SketchUp Connector trên Claude; không nhầm lẫn hai backend.

## 1. Chọn đúng môi trường
- HomePC: tìm MCP SketchUp đã có, đọc `get_model_info`, kiểm tra đúng tài liệu và phiên bản, `eval_ruby` và `get_viewport_screenshot` hoặc lệnh tương đương. Dùng phương thức được công cụ liệt kê thực tế. Không cài mới hay thay đổi cầu nối đang hoạt động.
- Nếu không có SketchUp đang chạy hoặc MCP không kết nối: không tuyên bố dựng được SKP; báo trở ngại. Bản Trimble là backend khác, tự động sử dụng chỉ khi có connector chính hãng, quyền và người dùng đồng ý.
- Giữ file gốc. Khi vẽ bản mới hoặc chỉnh công năng lớn: Save As bản riêng theo yêu cầu. Không gọi lệnh clean toàn mô hình; chỉ tác động các group do COM tạo hoặc cấu kiện người dùng chỉ định. Dùng operation có thể undo, rollback khi lỗi, không để một operation mở qua nhiều lệnh.

## 2. Tách đề bài, công năng, hình khối
Ưu tiên: yêu cầu hiện tại > kích thước/dim bản vẽ > đo ảnh > mặc định COM. Đọc `com-congnang` cho công năng, `com-sketchup-mat-bang` cho tường, cửa, sàn, cầu thang, nhóm nội thất. Không đổi quy ước COM hoặc thiết kế theo TCVN chưa xác minh.
1. Phân biệt kích thước lô đất, khoảng lùi và phủ bì nhà; gốc tại góc mặt tiền trái, X ngang, Y sâu, Z cao; dữ liệu mm. Với nhà nhiều tầng, dùng một group từng tầng, ghi cao độ.
2. Lập sơ đồ công năng có tọa độ, diện tích, lối vào, giếng trời, hướng mở từng cửa và vị trí thiết bị. Kiểm tra mặt bằng trước khi render, không đoán từ hình thu nhỏ. Nếu chủ nhà muốn duyệt công năng trước, dừng ở mặt bằng và không dựng mái.
3. Lập bảng tường tim/đầu cuối đã cắt giao, dày/cao, ô mở theo khoảng cách tim kể từ đầu tường, rộng/bậu/cao; tường ngoài 220, vách 110 mặc định nếu chưa chỉ định; chiều cao theo COM hoặc người dùng. Tường giáp ranh không tự mở cửa.
4. Đặt giường/tủ áp mặt tường hoàn thiện theo ảnh; kiểm tra cung mở cửa, lưu thông, WC, sen hướng vào trong phòng, bậu cửa và cao độ tủ. Khác với bản LU, không cố định khe 20mm nếu khách muốn kê sát. Mọi thiết bị phải đúng hướng và vị trí đã duyệt.
5. Khi chuẩn bị lệnh có thể dùng `scripts/check_plan.py plan.json` kiểm tra số liệu cơ bản (tường/ô mở/giường-tủ chiếm chỗ). Đây là bước hỗ trợ, không thay kiểm tra mặt bằng thực hoặc thẩm định xây dựng.

## 3. Dựng qua Ruby
Dùng skill COM gốc cho thân nhà: một khối tường liền có ô mở, cắt giao, khung/cánh tách group, sàn có lỗ thang; không chỉ đặt khối hộp chồng. Dùng `.mm` vì đơn vị nội bộ SketchUp là inch. Dựng từng phần trong một operation và đọc kết quả. Tổ chức tag/vật liệu, tên group, geometry raw dùng Untagged; group/tag cho từng tầng, tường, cửa, nội thất, mái. 
- Dựng tầng trệt rồi tầng trên; kiểm tra sàn, hướng thang/lỗ sàn, lan can, thông thủy. Không thêm tường chắn sảnh, lối mở hoặc thiếu cột mà bản vẽ yêu cầu.
- Nội thất: ưu tiên component/family sẵn có; tạo các khối bo góc, chân, đệm, tay vịn hoặc phụ kiện khi cần. Đặt theo tâm cạnh lưng và hướng mặt trước; xác nhận thực tế bằng bounding box của hình học, không chỉ kích thước bao của component có vùng ảo.
- Khi mái được duyệt, đọc `references/mai-va-scenes.md`; `references/roof.rb` là helper Ruby tự chứa cho mái hông bốn phía hoặc mái hai dốc trên khối chữ nhật. Nhà mái Nhật/Thái nhiều giao mái, chữ L hoặc giật cấp: phân khối, dựng giao mái theo hình thật; không chồng các mái lên nhau rồi gọi là đúng. Mái cần bảo đảm thoát nước và che đủ tường. Kết cấu mái ngói và liên kết phải kỹ sư thiết kế; đây chỉ là hình khối minh họa.

## 4. Nghiệm thu, trình bày và bàn giao
- Sau mỗi phần chụp mặt bằng top (orthographic) và iso. Kiểm từng ô cửa, nội thất, WC, đường bao hiên, cột, mái và kích thước; so với yêu cầu, không gửi bản biết còn lỗi.
- Tạo scene theo tầng, mặt đứng trước/sau/trái/phải, phối cảnh; top dùng camera song song và ẩn tầng mái/trên bằng group hoặc tag theo scene. Mặt cắt phải có section plane thật, nếu chỉ ẩn tường gọi là xem nội thất, không gọi mặt cắt kỹ thuật.
- Kích thước ghi đúng số đo thực (dimension entities nếu tạo), đơn vị mm/m; dùng tag cho dim và tên phòng, font có dấu, tránh đè đồ. Kiểm tra bằng ảnh và số, ghi vùng suy diễn. 
- Chỉ lưu theo yêu cầu, xác minh tên file, phiên bản SketchUp và mở lại/ảnh kiểm. Nếu chưa có PC/MCP, nói rõ chưa chạy thử; không giả lập hình ảnh thành file SKP. Bản ý tưởng không dùng thi công/ xin phép.

## Nguồn và phạm vi
Nguồn tham khảo công khai: [LU AI](https://lustudio.vn/ai); [SketchUp Ruby API](https://ruby.sketchup.com/); các skill COM `com-congnang` và `com-sketchup-mat-bang`. Mã bổ trợ do COM viết, không chứa mã Python LU. Nhánh thử nghiệm: cần nghiệm thu trên SketchUp HomePC trước khi dùng cho hồ sơ thật.
