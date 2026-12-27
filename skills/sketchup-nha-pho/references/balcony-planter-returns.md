# Bồn cây, ban công và tường hồi mặt tiền

Áp dụng khi dựng các mảng đua, bồn cây hoặc ban công theo ảnh/hồ sơ. Đọc hình chiếu trước và góc chéo cùng nhau; cây rủ có thể che thành xây. Không coi phần bị che là khoảng rỗng, cũng không mặc định mọi ban công đều có tường đặc. Nếu được phép nội suy, ghi rõ phần thành xây, chiều dày, chiều đua và cao độ đã giả định; không dùng kích thước của nhà mẫu làm mặc định cho công trình khác.

## Dựng hình

1. Xác định quan hệ sàn ban công → tường chắn/bồn cây → khung mặt tiền → tường bên. Dựng các phần kiến trúc trước cây xanh. Phân biệt sàn sử dụng, bồn trồng và mảng trang trí để không bịt lối đi hoặc ô cửa.
2. Với bồn xây: tạo đáy, thành trước, thành sau và hai thành bên bao kín khoang trồng. Có thể dùng tường hiện hữu làm một thành nếu tiếp giáp thực sự kín. Giữ lòng bồn rỗng, không thay toàn bồn bằng khối đặc hoặc chỉ một mặt đất mỏng treo giữa khung. Đất nằm trong lòng bồn và dưới miệng; cây mọc từ đất, dây rủ ở ngoài thành trước. Thể hiện cấu tạo chống thấm/thoát nước chỉ theo hồ sơ hoặc phạm vi được giao; mô hình ngoại thất sơ bộ không phải thiết kế kỹ thuật bồn.
3. Với lan can/tường chắn bo góc có đoạn hồi: dựng mặt bằng kín đúng phần vật liệu dạng U/L theo ảnh, gồm mặt trước và các đoạn quay về tường nhà; Push/Pull theo Z. Biên trong/ngoài và bán kính phải phù hợp chiều dày, không tự cắt. Không thay bằng thanh bo hai đầu đứng rời trước mặt tiền. Kính phía trên đi theo đoạn hồi nếu hồ sơ thể hiện; kiểm tra chân kính và cao độ đỉnh tường chắn.
4. Phối hợp biên sàn, mép hoàn thiện và tường chắn. Chỉ giữ phần sàn đua hoặc khe khi có chủ đích; không để một dải sàn thừa hoặc đầu tường hở do mỗi bộ phận dùng tọa độ khác nhau.
5. Với cổng có tường bên kín: dựng đoạn tường hồi từ trụ/mảng cổng đến tường hông thực tế, đúng chiều dày và cao độ. Kiểm tra cả hai phía theo ảnh; không mặc định phải bịt các lối mở có chủ đích. Không dựng một trụ đứng rời để giả mảng tường nối.
6. Gom từng bồn cây, bộ lan can và bộ cổng thành group/component có tên, đặt trong tầng phù hợp. Tách cây xanh thành nhóm con để kiểm tra và chỉnh sửa kiến trúc độc lập. Gom nhóm không đồng nghĩa hợp nhất thành một solid.

## Kiểm tra trước khi bàn giao

- Quan sát mặt bằng và góc chéo để kiểm tra đoạn hồi chạm đúng tường, đáy/thành bồn nối kín, không xuyên ô cửa. Nếu có thể, tạm ẩn riêng cây xanh rồi khôi phục trạng thái hiển thị; không che lỗi bằng cây hoặc soften cạnh.
- Đọc lại hình học thực tế: chiều dày và cao độ các thành, khoang trồng, vị trí đất so với miệng bồn, mặt/đáy sàn, điểm kết thúc đoạn hồi và khoảng hở tại trụ cổng. Bounds chỉ kiểm tra bao hình, không tự chứng minh tiếp giáp kín hay hình dạng chính xác.
- Với nhóm lồng nhau, chuyển bounds/tọa độ qua đầy đủ transform của nhóm cha trước khi so với tọa độ world; xác minh đơn vị transform, không cộng trực tiếp inch với mm.
- Kiểm tra solid cho từng khối vật liệu cần kín; group chứa nhiều cấu kiện không nhất thiết là một solid. Ghi rõ kiểm tra nào đã thực hiện, phần nào còn nội suy hoặc chưa quan sát được.
- Khi sửa model, bảo toàn các bộ cửa và cấu kiện ngoài phạm vi. Lưu bản sao trước khi thay thế; nếu giữ bản cũ ẩn để đối chiếu thì ghi rõ trong bàn giao.
