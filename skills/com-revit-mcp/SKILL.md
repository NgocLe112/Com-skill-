---
name: "com-revit-mcp"
description: Dựng hoặc sửa mô hình Autodesk Revit qua MCP theo COM TEMPLATE của COM Design. Dùng khi mở dự án mới, vẽ kiến trúc, kết cấu, đồ nội thất, đặt thiết bị hoặc lập và kiểm tra bộ sheet KT của COM Design.
---

# Vẽ Revit cho COM Design

1. Xác định phạm vi từ lệnh và bản vẽ đầu vào. Áp dụng yêu cầu riêng trước các mặc định COM. Với lệnh vẽ một phần, chỉ tác động tới phần đó. Đọc [quy cách mô hình](references/mo-hinh.md) khi vẽ và [quy cách hồ sơ](references/ho-so.md) khi trình bày.
2. Liệt kê công cụ Revit MCP thực sự có trong phiên. Đọc mô tả và đơn vị của từng lệnh. Nếu được yêu cầu mở Revit, dùng khả năng khởi chạy trên máy có Revit nếu có, chờ bridge kết nối và đọc lại tài liệu đang mở. Khi thiếu kết nối, báo rõ thao tác đang chờ trên máy có Revit.
3. Với dự án mới, kiểm tra template mặc định. Nếu đã đổi, tìm và chọn đích danh **COM TEMPLATE** trong danh sách hoặc đường dẫn template đã cấu hình. Tạo project từ template, xác nhận bằng tên template đã chọn và các tài nguyên COM trong project mới. Nếu thiếu template, xin vị trí tệp. Với dự án đang vẽ, đối chiếu tên/đường dẫn tài liệu đích trước khi sửa.
4. Đọc các level, grid, family/type, host, view và sheet liên quan. Lấy ID thực từ mô hình. Kiểm tra dữ liệu quyết định hình học như kích thước nhà, nhịp trục, chiều cao tầng và vị trí cửa từ đề bài, bản vẽ hoặc mô hình. Nếu còn thiếu, làm phần xác định được rồi hỏi đúng thông số cần thiết.
5. Dựng theo quan hệ phụ thuộc: level và trục → cột, tường, dầm, sàn → cửa và nội thất → view và sheet. Kích thước mặc định tính bằng mm. Chuyển đổi theo giao diện lệnh đúng một lần. Dùng tham số instance nếu có; nếu kích thước là tham số type, tái dùng type đúng kích thước hoặc nhân bản type trước khi đổi để bảo toàn các phần tử khác.
6. Sau mỗi nhóm, đọc lại ID, loại, level, kích thước và vị trí. Khi kết nối gián đoạn, truy vấn trạng thái dự án trước khi thử lại; đối chiếu ID hoặc vị trí, host và type để tránh vẽ trùng. Nếu MCP thiếu chức năng, chỉ dùng phương thức khác có trong phiên tạo đúng đối tượng Revit yêu cầu. Ghi rõ phần còn thiếu nếu chưa thực hiện được.
7. Trước khi bàn giao bộ sheet, xuất một PDF kiểm tra riêng, đọc từng trang theo [danh sách kiểm tra PDF](references/kiem-tra.md), sửa rồi xuất lại. Bản giao đặt tên mới, không ghi đè bản cũ.
8. Bàn giao tên dự án, tầng/view/sheet đã xử lý, các sai khác hoặc mục còn chờ. Tôn trọng yêu cầu xem trước hoặc chưa lưu. Khi được yêu cầu chụp ảnh, mở đúng view/sheet trên Revit và gửi ảnh thực tế.
