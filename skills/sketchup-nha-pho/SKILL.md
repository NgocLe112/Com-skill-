---
name: sketchup-nha-pho
description: Dựng và chỉnh sửa mô hình kiến trúc nhà phố trong SketchUp qua MCP từ mặt bằng, mặt đứng, mặt cắt CAD/PDF/ảnh và bảng kích thước; kiểm tra đơn vị, cao độ, tường, sàn, cửa, cầu thang và mặt đứng theo từng bước. Dùng khi cần triển khai mô hình theo hồ sơ có sẵn, không tự thiết kế kết cấu hoặc thay đổi phương án kiến trúc.
---

# Dựng SketchUp nhà phố qua MCP

## Mục tiêu và cách làm việc

Dựng mô hình có thể chỉnh sửa, đúng hồ sơ và có thể tiếp tục ở phiên sau. Trao đổi bằng tiếng Việt, ngắn gọn, phù hợp với kiến trúc sư. Mặc định dựng phần kiến trúc theo hồ sơ, từ khối chính tới chi tiết; không tự thêm nội thất, render hoặc thiết kế mới.

Nếu người dùng chỉ yêu cầu một hạng mục, thực hiện và kiểm tra hạng mục đó; không buộc dựng lại toàn bộ nhà. Nếu yêu cầu chỉ lập kế hoạch, không thay đổi model.

Tự kiểm tra và sửa lỗi trong phạm vi được giao trước khi chuyển bước. Không yêu cầu duyệt từng bước trừ khi người dùng yêu cầu. Hỏi gộp các số liệu còn thiếu có ảnh hưởng đến hình học; tiếp tục các phần độc lập đủ dữ liệu. Không tự đặt kích thước cửa, chiều dày sàn, chiều cao tầng hoặc số bậc thang. Nếu được phép nội suy, ghi rõ giá trị, nguồn và mức tin cậy.

## 1. Kết nối và xác định khả năng thực tế

Đọc [references/mcp-workflow.md](references/mcp-workflow.md) trước lần thao tác MCP đầu tiên. Khám phá tool và đọc schema hiện hành; tài liệu tham chiếu chỉ là mốc ban đầu.

- Gọi `sketchup_status` trước các tool SketchUp khác. Nếu chưa kết nối, báo cách mở SketchUp và bật extension server theo lỗi trả về; không báo đã dựng.
- Xác định model đích qua khả năng đọc của tool hoặc thông tin người dùng. Không mặc định model đang mở là bản trống.
- Không xóa, di chuyển hoặc ghi đè đối tượng có sẵn ngoài phạm vi công việc. Với đối tượng người dùng chỉ định là “cái này”, dùng selection để lấy ID.
- Phân biệt tool kiểm tra kết nối với tool đọc model: kết nối thành công không chứng minh đơn vị, nội dung model hay tình trạng lưu.
- Khi thiếu chức năng import CAD, đọc hình học, quản lý nhóm/Tags hoặc camera, báo giới hạn cụ thể; dùng nguồn số liệu khác đã xác minh hoặc nhờ người dùng làm đúng thao tác còn thiếu. Không bịa tool hay chạy Ruby qua đường vòng.

## 2. Chuẩn hóa hồ sơ và tọa độ

Lập bảng dữ liệu đầu vào trước khi dựng:

| Dữ liệu | Nội dung cần xác định |
|---|---|
| Nguồn | Tệp, phiên bản, tầng, trang/layout, đơn vị, kích thước kiểm chứng |
| Mặt bằng | Biên nhà, trục, cột, tường, sàn, ô thang, giếng trời, cửa |
| Cao độ | Mốc ±0.000, sàn hoàn thiện, sàn kết cấu, đáy/mặt sàn, đỉnh tường, mái |
| Mặt đứng/cắt | Chiều cao tầng, bậu và đỉnh cửa, ban công, mái, cầu thang |
| Phạm vi | Tầng/hạng mục cần dựng, mức chi tiết, model mới hay chỉnh sửa |

Ưu tiên kích thước và cao độ ghi rõ; kiểm tra chéo các hình chiếu. Khi bản vẽ mâu thuẫn, nêu đúng vị trí và hỏi phần ảnh hưởng, không tự chọn một bản làm đúng. Không suy ra kích thước thực chỉ từ tỷ lệ hiển thị ảnh. Với ảnh/PDF, cần ít nhất một kích thước chuẩn; bản quét méo cần kiểm tra theo cả hai phương.

Nếu chuẩn bị CAD được yêu cầu và có tool phù hợp: làm trên bản sao; giữ đường bao, trục và kích thước cần thiết, loại hatch/nét trùng không cần thiết, kiểm tra mặt phẳng Z và đơn vị. Không flatten bản CAD gốc hoặc mặt đứng/cắt đang có bố trí không gian có chủ đích.

Chọn gốc chung dễ đối chiếu, ví dụ giao trục góc trước nhà. Khai báo X ngang nhà, Y theo chiều sâu, Z hướng lên hoặc giữ hệ trục đã có. Ghi phép dịch/xoay của từng bản vẽ vào hệ chung; không xếp chồng các tầng bằng các góc ảnh khác nhau.

Dùng mm trong bảng làm việc. Xác minh đơn vị số mà MCP thực sự nhận; không đồng nhất đơn vị hiển thị SketchUp với đơn vị API. Chỉ chuyển đổi một lần tại đầu vào tool. Nếu endpoint dùng inch: `u = mm / 25.4`; góc vẫn tính bằng độ. Không làm tròn kích thước sớm.

Trước khi dựng hàng loạt, xác minh quy ước điểm đặt khối và phép xoay bằng thông tin tool hoặc một khối thử được quan sát/đo. Khối thử phải có ID riêng và được dọn sau kiểm tra. Nếu không đọc được kích thước thực, nhờ người dùng đo một chiều chuẩn; không đánh dấu đã kiểm chứng chỉ từ tham số gửi đi.

## 3. Lập bảng cấu kiện và nhật ký model

Tạo `sketchup-progress.json` trong thư mục dự án khi bắt đầu dựng và cập nhật sau mỗi lô thành công. Nếu đã có, đọc và đối chiếu model trước khi tiếp tục. Lưu:

- Đường dẫn/định danh model nếu biết; nguồn hồ sơ và phiên bản.
- Gốc, hướng trục, mốc cao độ, đơn vị MCP và bằng chứng kiểm chứng.
- Tầng và cấu kiện: khóa logic, loại, tọa độ, kích thước mm, nguồn, ID MCP, vật liệu, trạng thái.
- Giả định, thiếu dữ liệu, kết quả kiểm tra, bước hoàn tất, việc còn lại, đường dẫn xuất do tool trả về.

Ví dụ khóa: `T01_SAN_01`, `T01_TUONG_03`, `T01_CUA_D02`, `T02_LAM_05`. Đây là tên trong nhật ký; chỉ báo đã đặt tên trong SketchUp khi tool hỗ trợ và đã thực hiện.

Theo cách dựng người dùng đã chọn, mỗi tầng là một **Group riêng**, có tên `T01_TANG_1`, `T02_TANG_2`, `T03_TANG_3`, `T04_MAI`. Bên trong tổ chức Sàn, Tường liền, Cửa-kính, Thang, Ban công-phào theo nhu cầu chỉnh sửa. Chỉ chuyển tầng thành Component khi người dùng yêu cầu hoặc cần liên kết chỉnh sửa đồng bộ; không tự chuyển vì có tool `make_component`.

- Hoàn thành từng tầng theo mặt bằng → dựng cao độ và lỗ mở → đối chiếu mặt đứng/cắt → kiểm tra → gom Group tầng → lưu mốc rồi mới chuyển tầng khác. Hoàn thiện cả chi tiết mặt đứng thuộc tầng đó trong chu trình; phần xuyên tầng xử lý khi đủ các tầng liên quan.
- Cột và tường cùng mảng kiến trúc dựng thành phần tường liền, không chia thành hai đối tượng để lại đường ráp. Tách kết cấu chỉ khi phạm vi hồ sơ/người dùng yêu cầu. Gom group không đồng nghĩa hợp hình học.
- Phân tầng từ hồ sơ, mã cấu kiện và cao độ; không chỉ dựa vào tâm bounding box. Sàn thuộc tầng có cốt mặt sàn tương ứng; thang từ tầng N lên N+1 đặt ở tầng N. Phào/mảng mặt đứng chạy xuyên tầng giữ riêng trong `LIEN_TANG`, không cắt tùy tiện hoặc nhân đôi để ép vào tầng.
- Giữ tọa độ world khi gom/chuyển nhóm. Gán Tags cho group/component nếu tool hỗ trợ; cạnh và mặt thô ở Untagged. Kiểm tra số cấu kiện, bounds, cao độ và ID; ẩn một tầng để kiểm tra không kéo theo tầng khác. Nhật ký lưu đường dẫn tầng → nhóm → cấu kiện và persistent ID mới.
- Nếu dùng component bên trong, phần cần sửa riêng phải có definition độc lập; kiểm tra cả component lồng nhau trước khi sửa. Có thể gom các Group tầng vào Group nhà sau cùng nếu cần.
- Khi chỉ cập nhật skill/công cụ, không tự tổ chức lại model đang mở.

## 4. Dựng hình theo trình tự phụ thuộc

### A. Sàn và khung tầng đầu

Dựng một tầng đủ dữ liệu trước để kiểm tra phương pháp. Sàn phải có đường bao đúng ngay từ mặt bằng, gồm góc bo, phần đua, chỗ thụt và lỗ thang/giếng trời, rồi mới Push/Pull đúng chiều dày. Khi mặt bằng tầng có đầu ban công bo cong, sàn và tường/lan can liên quan phải theo biên cong tương ứng; không bắt đầu bằng sàn chữ nhật rồi chỉ bo trang trí trên mặt đứng. Xác định bán kính từ hồ sơ, không suy ra bán kính mặt bằng từ bán kính vòm đứng. Cột/dầm thuộc phạm vi kiến trúc được xử lý theo nguyên tắc tường liền ở trên.

Với khối có gốc ở góc dưới đã xác minh: `z_đáy = z_mặt_trên - chiều_dày`. Nếu chỉ biết cốt hoàn thiện mà chưa biết cấu tạo sàn, không tự xem đó là mặt trên sàn kết cấu; hỏi hoặc dùng giả định được cho phép.

### B. Tường và lỗ mở

Dựng từ đường biên tường, xác định tường nằm trong/ngoài/giữa trục. Không mặc định đường CAD là tim tường. Chiều cao tường lấy theo cắt, dầm và mái; không mặc định bằng chiều cao tầng.

Ưu tiên mặt bằng phần vật liệu tường kín, gồm phần cột cùng mảng kiến trúc, rồi Push/Pull và tạo lỗ mở theo mặt đứng. Nếu phải chia mảng dưới bậu, hai bên và phía trên cửa để dựng, xử lý hợp hình học và mặt đồng phẳng trước khi bàn giao tường liền. Không giữ đường ráp khối ngoài ý muốn, mặt trùng hoặc phần chồng thể tích tại góc. Nếu công cụ chưa hợp được, ghi rõ phần chưa hoàn tất; không gọi các khối ghép là tường liền.

Khi dùng boolean, cả tường và khối cắt phải là solid kín; khối cắt xuyên hết chiều dày tường, phần vượt nhỏ theo dung sai của dự án. Kiểm tra kết quả trước khi xóa nguồn. Không dùng màu tối hoặc mặt chữ nhật để giả một lỗ cửa.

#### Tường cong và khối mặt tiền đua ra

Với tường hoặc khối đua có đường bao mặt bằng cong nhưng tiết diện không đổi theo chiều cao, ưu tiên **vẽ mặt bằng cong trước rồi Push/Pull theo phương Z**. Phân biệt bo góc trước–hông trên mặt bằng với bo vòm ô cửa trên mặt đứng; chúng là hai phần hình học khác nhau.

1. Xác định biên ngoài, biên trong, chiều dày, chiều đua và bán kính bo trên mặt bằng. Tạo mặt kín đúng phần vật liệu tường, giữ chuyển tiếp tiếp tuyến giữa đoạn thẳng và cung; bán kính trong/ngoài phải phù hợp chiều dày, không offset thành biên tự cắt.
2. Push/Pull lên đúng chiều cao để tạo khối ngoài có góc cong chạy đứng. Không thay bằng biên chữ U trên mặt đứng đẩy theo chiều sâu: cách đó chỉ tạo vòm ô cửa, không tạo góc bo trước–hông.
3. Trên mặt đứng, dựng biên ô cửa (kể cả hai góc trên bo cong) và khoét xuyên phần tường cần mở. Dùng Push/Pull khi mặt bắt đầu/kết thúc và hình học cho phép; không mặc định phải có Boolean. Với lỗ xuyên vùng cong hoặc hình học phức tạp, dùng công cụ giao/cắt hoặc Boolean thực sự được MCP hỗ trợ, kiểm tra kết quả và không khoét nhầm tường phía sau. Nếu thiếu công cụ, báo giới hạn, không thay lỗ mở bằng mặt màu tối.
4. Hoàn thiện tiếp giáp tường hông, bồn cây, bệ và rãnh chỉ theo ảnh/hồ sơ. Kiểm tra mặt bằng, mặt đứng và góc nhìn chéo: đúng chiều đua, độ dày, bán kính, lỗ mở và sự liên tục của mặt trước–hông; không để khối nhìn như một khung rời khi thiết kế là mảng tường liền.
5. Chỉ làm mềm cạnh phân đoạn trên mặt cong sau khi hình khối đúng; giữ cạnh biên và nếp gãy thiết kế. Tăng số đoạn cung hoặc soften/smooth không sửa được hình khối sai.

Quy trình này không áp dụng nguyên xi cho tường nghiêng, xoắn hoặc bán kính/tiết diện thay đổi theo chiều cao; các trường hợp đó cần nhiều tiết diện hoặc phương pháp dựng khác phù hợp công cụ. Ghi các kích thước nội suy vào nhật ký theo quyền nội suy người dùng đã cho.

### C. Cầu thang và các tầng tiếp theo

Kiểm tra cao độ hai đầu thang, số cổ bậc, chiều cao cổ bậc, mặt bậc, chiếu nghỉ, hướng lên và lỗ sàn. Tổng các cổ bậc phải khớp chênh cao. Không đồng nhất số mặt bậc nhìn thấy với số cổ bậc. Kiểm tra khoảng thông thủy theo hồ sơ, không tự chứng nhận đạt quy chuẩn.

Dựng bản thang nghiêng nếu tool hỗ trợ; thang ghép khối chỉ là mức mô hình sơ bộ khi được chấp nhận, không báo là bản thang kết cấu hoàn chỉnh.

Chỉ sao chép tầng khi biên và cấu tạo thực sự tương ứng. Nếu không có tool copy, dựng lại bằng bảng cấu kiện với cao độ mới. Mỗi tầng vẫn đối chiếu mặt bằng riêng. Kiểm tra sàn lệch, sàn WC, ban công, khoảng thông tầng và tiếp giáp thang.

### D. Mái, mặt đứng và chi tiết

Khi dựng hoặc sửa bồn cây, ban công bo cong và tường nối cổng, đọc [references/balcony-planter-returns.md](references/balcony-planter-returns.md). Kiểm tra phần thành xây bị cây che, đoạn hồi về tường và tiếp giáp sàn trước khi thêm cây xanh.

Trong từng tầng, dựng ban công, ô văng, cửa, lan can, lam và phào theo hồ sơ trước khi đóng nhóm tầng; sau khi các tầng khớp, hoàn thiện mái, parapet và chi tiết xuyên tầng. Hình dạng cong/nghiêng không biểu diễn đúng bằng tool hiện có phải được báo rõ; không tự thay thành khối hộp rồi coi là hoàn tất.

Phào chỉ dựng liên tục theo cấu tạo, kể cả phần bị lan can, bồn cây hoặc mảng trang trí che trên mặt đứng. Khi đã được phép nội suy chi tiết phụ, kéo chân phào hai bên cửa đi xuống đến cốt chân cửa; phào bao cửa sổ tiếp tục qua cạnh dưới để khép kín khi cấu tạo tương ứng. Giữ phần đỉnh phào chạy sau mảng che, không cắt theo nét nhìn thấy. Không mặc định phào cửa đi phải chạy ngang qua lối đi; kiểm tra ngưỡng và điểm kết thúc thực tế. Ghi phần nối tiếp, tiết diện và kích thước nội suy vào nhật ký; không cần xin lại quyền nội suy đã được cho trong cùng dự án.

Chỉ thêm nội thất, chi tiết nhỏ và vật liệu khi thuộc yêu cầu. Ưu tiên công cụ MCP vật liệu thay cho thao tác giao diện: đọc danh sách → tạo màu/opacity nếu cần → gán đúng nhóm/cấu kiện → đọc lại material thực tế. Opacity 0 là trong suốt, 1 là đặc; chọn giá trị theo hồ sơ hoặc ghi là nội suy. Gán ở instance không ghi đè màu đã gán lên mặt/nhóm con; chỉ dùng chế độ gán trực tiếp các mặt khi muốn thay toàn bộ vật liệu trong phạm vi đó. Không sửa definition dùng chung làm đổi các instance ngoài phạm vi. Màu đơn không chứng minh có texture/PBR; chỉ báo kính trong suốt sau khi đọc alpha/opacity và kiểm tra hiển thị.

## 5. Kiểm tra trước khi chuyển bước

Mỗi bước kiểm tra hai mức: số liệu dự kiến và hình học thực tế nếu có công cụ đọc/quan sát. Ghi rõ mức nào đã làm, mức nào chưa xác minh được.

- Bao hình: chiều ngang/sâu/cao, gốc, hướng nhà và vị trí các tầng.
- Cao độ: mặt/đáy sàn, chân/đỉnh tường, đỉnh cửa và mái.
- Lỗ mở: vị trí, kích thước, xuyên tường/sàn, không bị khối khác bịt.
- Liên kết: góc tường, tường-cột, tường-sàn, thang-chiếu nghỉ; trùng hình và khe ngoài ý muốn.
- Tầng trên: trục/cột/tường và lỗ thông tầng theo đúng hồ sơ, không ép thẳng đứng khi thiết kế có lệch.
- Hình học nếu công cụ cho phép: mặt đảo, cạnh thừa, solid lỗi, kích thước thực và chồng lấn.

Kiểm tra độ sạch có thể chỉnh sửa: bật Hidden Geometry để phát hiện cạnh chéo chia mặt phẳng, mặt thừa và đường ráp cột–tường; hợp các mặt đồng phẳng thực sự, không chỉ Hide/Soften cạnh để tạo vẻ sạch. Giữ cạnh phân đoạn cần thiết của mặt cong và cạnh phân vật liệu/nếp gãy thiết kế. Đối chiếu số mặt/cạnh trước–sau khi có thể, cùng bounds và solid; số mặt ít hơn không tự chứng minh mô hình đúng. Khôi phục chế độ hiển thị sau kiểm tra.

Khi người dùng đưa SKP mẫu về cách dựng sạch (ví dụ `AHAI_PA1.skp`), dùng làm tham chiếu chất lượng hình học và tổ chức nhóm; kiểm tra cấu trúc thực khi công cụ cho phép, không sao chép kích thước/kiến trúc sang công trình mới hoặc tuyên bố đã kiểm tra cấu trúc chỉ từ ảnh.

Chọn dung sai theo độ chính xác nguồn và yêu cầu dự án; ghi cụ thể. Không coi việc tool trả về ID là bằng chứng hình học đúng. Ảnh phối cảnh giúp kiểm tra hình thức, không thay thế đo kích thước. Nếu thiếu camera/đọc model, dùng góc nhìn người dùng đặt và ảnh xuất thực tế; nhờ đo hoặc xác nhận phần quan trọng chưa quan sát được.

Sửa phần lỗi trước khi dựng cấu kiện phụ thuộc; không bắt người dùng duyệt lại các chỉnh sửa thường lệ đã được giao. Báo ngắn sau mỗi mốc lớn: đã dựng gì, đã kiểm gì, phần nào còn thiếu.

## 6. Tiếp tục phiên, lỗi và bàn giao

Không gửi lại lệnh tạo sau timeout khi chưa biết lệnh trước có tạo đối tượng hay chưa. Đọc selection/trạng thái sẵn có hoặc hỏi người dùng kiểm tra để tránh nhân đôi. Không dựa vào ID cũ sau khi đổi model mà chưa xác nhận.

Sau boolean hoặc thay thế đối tượng, cập nhật ID kết quả ngay. Chỉ dọn các ID nguồn/khối thử thuộc tác vụ sau khi kết quả được xác minh. Không dùng Undo hàng loạt vì có thể hoàn tác thao tác của người dùng.

Khi hoàn tất, xuất SKP nếu yêu cầu dựng model bao gồm bàn giao tệp và endpoint hỗ trợ. Chỉ báo đường dẫn thực do tool trả về; phân biệt xuất tệp với lưu model hiện hành. Nếu tool không xác nhận tệp/khả năng ghi đè, giữ trạng thái là chưa xác minh và hướng dẫn lưu bản mới bằng thao tác phù hợp. Không tự chọn đường dẫn khi schema không có trường đường dẫn.

Bàn giao ngắn gọn: phần đã dựng, kiểm tra đã thực hiện, giả định/chỗ còn thiếu, tệp SKP nếu xuất thành công và nhật ký tiếp tục. Không báo “hoàn chỉnh” khi vẫn thiếu hình học hoặc kiểm chứng quan trọng.
