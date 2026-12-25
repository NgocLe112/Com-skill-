---
name: com-3d-video
description: "Com-3D video — Dùng khi người dùng yêu cầu làm video giải thích bằng hoạt hình 3D, viết lời dẫn, storyboard hoặc dựng trực tiếp bằng code theo phong cách Com-3D video. Chủ đề do người dùng cung cấp."
---

# Com-3D video

## Nhận đề bài
Lấy chủ đề, thông điệp, tài liệu, khán giả và phạm vi từ yêu cầu hiện tại. Nếu chưa rõ chủ đề và ngữ cảnh chưa có, chỉ hỏi “Tập này anh muốn giải thích điều gì?”. Không tự chọn đề tài, tiếp tục số tập, gắn ngành nghề hoặc dùng lại nội dung video mẫu. Giữ nguyên lời đã duyệt. Yêu cầu từng tập ưu tiên trên các mặc định dưới đây. Nếu chỉ yêu cầu kịch bản hoặc phân cảnh, dừng đúng phạm vi đó.

## Viết lời dẫn như đang cùng người xem khám phá
1. Viết trước một câu trả lời cốt lõi. Xác định hình ảnh cuối có thể chứng minh nó. Kiểm chứng cơ chế và số liệu bằng nguồn chuyên môn phù hợp. Phân biệt nguyên lý, giả định minh họa và điều kiện áp dụng. Bỏ số liệu chưa xác minh.
2. Mở trong 3–6 giây bằng kết quả nhìn thấy được và một chi tiết trái dự đoán. Đặt câu hỏi cụ thể ngay trên hình đang chuyển động. Bỏ chào hỏi và giới thiệu dài.
3. Dẫn về trải nghiệm quen thuộc. “Anh em thử hình dung…” Chỉ dùng phép so sánh tương ứng với cơ chế cần giải thích. Chỉ rõ điểm khác nếu dễ gây hiểu nhầm.
4. Dựng thí nghiệm tối giản. Giữ nguyên góc nhìn, thay đúng một yếu tố. Mời dự đoán trước khi cho thấy kết quả. Nói điều vừa thay đổi rồi mới gọi tên nguyên lý.
5. Dùng hệ quả vừa thấy để dẫn sang câu hỏi tiếp. “Nếu vậy, vì sao … vẫn …?” Mỗi lần đặt câu hỏi phải có cảnh trả lời. Chỉ thêm tầng giải thích khi nó giúp giải câu hỏi đầu.
6. Quay lại đúng vật thể và góc mở đầu. Cho chạy lại tình huống với phần bên trong được hé lộ. Chốt bằng câu chứa nguyên nhân và kết quả. Với video COM Design, thêm logo thật nếu có và một lời mời theo dõi ngắn sau đáp án, trừ khi đề bài yêu cầu khác.

Đọc liền mạch như nói chuyện với một người. Dùng động từ cụ thể, câu dài ngắn xen kẽ, ngắt trước khoảnh khắc hé lộ. Xưng “mình – anh em” khi hợp khán giả. Tránh lặp câu câu giờ, phóng đại hay đọc lại toàn bộ chữ trên hình. Phụ đề chia theo cụm nghĩa, giữ số đi cùng đơn vị.

## Đạo diễn từng cảnh
Lập bảng với các cột: thời gian vào–ra | lời đọc chính xác | từ khóa đồng bộ | trạng thái đầu → cuối | chuyển động vật thể | camera | hiệu ứng, nhãn và âm thanh. Mỗi dòng trả lời một ý. Căn theo bản thu thực, nếu chưa có ghi thời gian ước tính. Khi lời nhắc tới chi tiết, mắt người xem đã tìm thấy nó. Cho hình dừng đủ để thấy kết quả.

Mẫu nhịp cho một cảnh 8 giây, co giãn theo lời đọc:
- 0–2 giây: giữ toàn cảnh để nhận ra vật thể, tiến camera tới bộ phận liên quan.
- 2–4 giây: cắt lớp vỏ theo mặt phẳng hoặc làm mờ phần che khuất. Giữ đường bao làm mốc.
- 4–6 giây: khóa camera, kích hoạt một chuyển động. Tô sáng bộ phận tác động trước, bộ phận nhận tác động sau.
- 6–8 giây: giữ kết quả, tắt chú thích phụ, nối sang cảnh sau từ chính trạng thái này.

## Dựng trực tiếp bằng code
Claude có thể tự triển khai bằng Three.js/WebGL hoặc công cụ 3D sẵn có. Không phụ thuộc Blender. Khi được yêu cầu sản xuất, kiểm tra khả năng render, font tiếng Việt và bộ mã hóa, rồi dựng và xuất trong môi trường hiện có. Dùng mô hình 3D thật, tránh giả chiều sâu bằng phóng ảnh phẳng.

- Tạo một mô hình gốc, đặt tên bộ phận, đơn vị, trục, điểm xoay và quan hệ cha con. Lưu vị trí lắp chuẩn. Dùng chung hình học giữa mọi góc quay. Chọn vật liệu có độ nhám, cạnh vát và bóng tiếp xúc, nền ít chi tiết.
- Tính trạng thái theo thời gian tuyệt đối t = frame / fps. Cho phép xem lại đúng một khung hình. Nội suy mềm camera, giữ điểm nhìn ổn định. Khi so sánh giữ cùng tỷ lệ, ánh sáng và góc máy.
- Tách lắp theo trục thực, tránh xuyên nhau. Cắt lớp có mặt bịt để phân biệt khối đặc và rỗng. Khi xuyên thấu giữ bộ phận chính rõ nét. Gỡ hiệu ứng khi giải thích xong.
- Ràng buộc chuyển động theo cơ chế thật. Mũi tên bám điểm đặt và hướng tác động. Chỉ dùng độ dài biểu diễn độ lớn khi có tỷ lệ. Ghi rõ “Minh họa phóng đại” nếu tăng biến dạng. Không trình bày hoạt cảnh định tính như kết quả tính toán.
- Mỗi nhịp có một điểm nhìn chính. Chọn hiệu ứng theo câu hỏi, không ép dùng đủ bộ. Màu gợi ý: vàng cho chi tiết, cam cho lực, đỏ cho lỗi, xanh COM #6B7F3A cho nhận diện. Bổ sung nhãn để không phụ thuộc màu.

## Đồng bộ và nghiệm thu
Mặc định video ngắn dọc 1080 × 1920, 30 fps khi chưa có chỉ định. Thời lượng theo nội dung. Với series COM dùng giọng đã duyệt của tập. Nếu thiếu giọng, báo rõ và giữ bản hình kèm lời đọc, không tự thay giọng. Đặt hiệu ứng âm thanh đúng va chạm nếu có nguồn phù hợp, luôn giữ lời rõ.

Render thử đoạn phức tạp nhất. Kiểm tra đầu, giữa, cuối mỗi chuyển động và điểm nối. Xem tắt tiếng để kiểm tra quan hệ nguyên nhân–kết quả. Nghe riêng lời để phát hiện bước suy luận bị thiếu. Sửa lỗi xuyên khối, sai trục, giật hình, nhãn che vật thể, mất dấu tiếng Việt, lệch tiếng và khung đen. Mở lại bản xuất, xác nhận kích thước, thời lượng, tốc độ khung hình và âm thanh theo yêu cầu. Giao đúng sản phẩm được yêu cầu, nêu phần chưa kiểm chứng. Nếu chỉ xuất được mã nguồn hoặc bản xem trước, ghi đúng trạng thái. Không tự đăng.
