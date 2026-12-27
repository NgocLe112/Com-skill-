---
name: lu-sketchup-trimble
description: Hướng dẫn cài và sử dụng skill LU AI dựng nhà phố, nhà vườn với Trimble SketchUp Connector chính hãng trên Claude Cloud. Dùng khi cần tạo SKP không phụ thuộc PC; không điều khiển SketchUp Ruby cục bộ.
---

# LU AI SketchUp - Trimble Cloud

Đây là mục chỉ dẫn của COM tới gói gốc của LU Studio, không phải bản sao mã nguồn LU.

1. Tải bản gốc trực tiếp từ [LU Studio AI](https://lustudio.vn/ai): [dung-nha-pho-sketchup.skill](https://lustudio.vn/skills/dung-nha-pho-sketchup.skill). Kiểm tra nguồn, tên và nội dung gói trước khi cài; upload vào Skills của Claude. Giữ nguyên tên `dung-nha-pho-sketchup`, các tệp references và ghi nguồn. Nếu phiên bản thay đổi, kiểm lại.
2. Kích hoạt connector đã xác minh qua [Claude Marketplace - Trimble SketchUp](https://claude.com/marketplace/plugins/sketchup). Tài liệu [chính hãng Trimble](https://help.sketchup.com/en/sketchup-claude-connector). Endpoint MCP chính thức: `https://api.sketchup.com/mcp/v1/sketchup/mcp`. Cần tài khoản Claude và Trimble ID; chỉ đăng nhập theo quy trình chính hãng, không gửi token/mật khẩu lên GitHub. Hãng hiện công bố Claude là AI được hỗ trợ. Không thay MCP Ruby của COM.
3. Trong chat Claude đã kết nối, dùng skill gốc, kiểm tra danh sách công cụ thật và khả năng tạo SKP. Lập đề bài, duyệt công năng trước nếu người dùng yêu cầu. Dùng các script Python đúng thứ tự của skill gốc, chỉ khởi tạo mô hình mới trong phạm vi được yêu cầu, xác minh từng bước, lưu và tải file SKP. Không tự mua gói hoặc vượt hạn mức.
4. Connector tạo file mới; không chỉnh sửa trực tiếp SKP đang mở trên HomePC. Hiện bản miễn phí theo tài liệu hãng có giới hạn số mô hình; kiểm tra hạn mức tài khoản trước khi thử hàng loạt.
5. Nếu cần dựng/sửa trực tiếp trên HomePC, dùng `com-sketchup-nha-ruby` + `com-sketchup-mat-bang` + `com-congnang`, không gửi lệnh Python Trimble sang `eval_ruby`.

Không đưa dữ liệu khách hàng vào kho công khai. Đây là phương án dựng ý tưởng, không thay hồ sơ kỹ thuật được thẩm định.
