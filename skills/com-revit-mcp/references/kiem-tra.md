# Kiểm tra trước khi bàn giao

Rút ra từ các lần sửa hồ sơ thực tế. Áp dụng khi dựng view, khi dàn sheet và khi đọc PDF kiểm tra.

## Thiết lập view

- Mọi view mới đặt Discipline = **Architectural**. Để Structural thì tường không chịu lực và nội thất bị ẩn.
- Mặt bằng tầng trên: View Range đáy và View Depth bằng 0 tại level tầng đó, để cửa và tường tầng dưới không lộ lên. Ẩn đường đi thang (Stair Path, chữ UP/DN) ở mặt bằng tầng trên.
- Mặt đứng và mặt cắt: ẩn subcategory `<Hidden Lines>` và các nét mở cửa trên mặt đứng của Doors và Windows. Đó là các hình thoi nét đứt màu xanh. Tên subcategory có thể là tiếng Pháp hoặc Đức ("élévation", "Ansicht").
- Ký hiệu mặt cắt chỉ hiện trên mặt bằng kiến trúc. Ẩn category Sections ở mặt bằng lát, cửa, nội thất, mặt bằng lát WC và các view chi tiết cửa.
- View chi tiết (WC, thang): đặt extent riêng cho trục và level theo khung cắt của view, chừa khoảng 4 mm giấy; ẩn đầu trục ở phía dưới và bên phải khi các hình xếp sát nhau.
- View 3D trên sheet: kiểm tra Doors và Windows không bị ẩn sẵn; viewport 3D và legend dùng kiểu tiêu đề không có dòng tỷ lệ.

## Mặt cắt

- Vết cắt nằm đúng vị trí phần tử viewer trên mặt bằng. Muốn đổi vị trí cắt thì di chuyển viewer, giữ mép trước của khung cắt ở 0; không dời vết cắt bằng cách chỉnh độ sâu khung cắt, vì ký hiệu trên mặt bằng sẽ lệch khỏi vết cắt thật.
- Không xoay viewer 180° để đổi hướng nhìn; tạo view với hướng đúng ngay từ đầu.
- Không đặt vết cắt trùng một bức tường chạy dọc theo nó; dời 200–300 mm.
- Chiều dài ký hiệu = bề rộng khung cắt; cho đầu ký hiệu vượt dim ngoài cùng một chút là đủ.

## Dàn sheet

- Vùng vẽ A3 COM: trái 24, phải 352, dưới 12, trên 286 mm; khung tên từ x ≈ 359.
- Kích thước thật của hình = khung crop chiếu lên tờ, cộng phần dim, đầu trục, đầu cao độ và tiêu đề nằm ngoài crop. Không tin Viewport.GetBoxOutline khi crop tắt hoặc annotation crop rộng.
- Đổi tỷ lệ hoặc crop xong phải căn lại viewport và tiêu đề; kiểm tra lại bằng PDF.
- Mẫu bố cục: thang (mặt bằng các tầng xếp dọc bên trái, mặt cắt bên phải); WC (năm view trên một tờ, hai hàng); chi tiết cửa (hai mã mỗi tờ, mỗi mã một hàng bốn hình).

## Lỗi do COM TEMPLATE

- Legend có DWG dùng font TCVN3 (.VnTime) in ra chữ lỗi: ẩn lớp chữ của DWG trong view rồi viết lại bằng TextNote Unicode.
- Kiểm tra tiêu đề cột bảng thống kê (ví dụ "WTWTWT" phải là "KH").
- Khung tên: địa chỉ, hạng mục, ký hiệu hồ sơ phải của dự án hiện tại, không để mã sót từ template.
- Mã cửa ghi vào Type Mark; gỡ mã khỏi type mẫu không dùng để tránh trùng.

## Đọc PDF kiểm tra từng trang

1. Tường, cửa, nội thất hiện đủ; không có cửa hay tường tầng khác lộ lên.
2. Ký hiệu mặt cắt nằm đúng vị trí cắt, đầu ký hiệu ngoài dim một chút, không đè tiêu đề hay khung tên.
3. Tên tầng và cao độ nằm ngoài hình.
4. Không còn nét khuất hoặc ký hiệu mở cửa màu xanh trên mặt đứng, mặt cắt.
5. Không có chữ lỗi font, ô tỷ lệ trống "( )" hay tỷ lệ lạ.
6. Không hình nào tràn khung tên hoặc mép giấy; các tiêu đề không chồng nhau.
7. Xí bệt két sát tường; tim thiết bị cách tường 450; đầu giường áp tường; cửa có khoét tường và cánh không quét vào thiết bị.
8. Mặt cắt WC thể hiện ô gạch ốp; bếp có tủ bếp dưới.
9. Thang và mặt bằng khớp ảnh mẫu.
10. Danh mục bản vẽ khớp số và tên tờ thực tế.
11. Chữ, Room Tag, Door/Window Tag nằm ở khoảng trắng, không đè lên mô hình, dim hay tag khác.
12. Không có đường dim ngoài nằm trong vùng mô hình; mặt bằng kiến trúc và mặt bằng cửa có dim trong lòng nhà tới tim tường bên trong.
13. Không viewport nào cắt vào mô hình hoặc dim; tiêu đề căn giữa ngay dưới hình và đồng nhất kiểu, khoảng cách giữa các tờ.
14. Tại mọi ô cửa tường bị ngắt, khung cửa nằm trong chiều dày tường, hatch tường không chạy liền qua ô cửa.
15. Mặt bằng lát: viên góc định vị là viên nguyên, tô đen, có ghi chú "VIÊN ĐỊNH VỊ".
16. Tờ vệ sinh: cả năm view có dim, có ghi chú loại và kích thước gạch; 3D nhìn từ trên xuống thấy bên trong.
17. Chi tiết cửa chỉ dim phủ bì; cửa nhiều cánh có thêm dim từng cánh và tổng.
