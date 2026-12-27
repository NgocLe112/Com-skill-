# Ánh xạ MCP và cách dựng bằng primitive

Đây là khả năng quan sát được khi tạo skill ngày 2026-11-05. Luôn khám phá và đọc schema hiện hành trước khi dùng. Tên bên dưới là hậu tố tool; namespace có thể khác giữa các môi trường.

## AICOMPLEX MCP (cập nhật 0.5.1)

Đọc status và schema thực tế trước khi dùng; file extension đã cài chưa chắc đã được nạp. Công cụ mới yêu cầu SketchUp và kết nối MCP được khởi động lại. Tài liệu bên dưới phần này là ánh xạ bridge cũ, không phải danh sách giới hạn của AICOMPLEX.

- Dựng native: `create_polygon_face`, `extrude_polygon`, `pushpull_face`; ưu tiên mặt/pushpull trực tiếp thay lưới DXF 3DFACE để tránh cạnh chéo trên mặt phẳng. Kiểm tra lỗ, thể tích và solid thật.
- `import_dwg(..., merge_coplanar_faces=True)` từ 0.5.1: khi cần nhập khối 3D DWG/DXF đã hợp hình học, bật hợp mặt đồng phẳng bằng importer gốc để bỏ cạnh chia tam giác. Mặc định `False` giữ hành vi nhập CAD tham chiếu cũ. Tùy chọn này không union các khối; không thay thế xử lý cột–tường liền trước khi import. Đổi tùy chọn dùng request_key mới; không retry sau timeout khi chưa đọc model. Kiểm tra phiên bản đang chạy và schema trước khi bật, không chỉ phiên bản file đã cài. Sau import kiểm tra đơn vị, bounds, solid và Hidden Geometry.
- `soften_edges` làm mềm/smooth cạnh cong, không xóa cạnh hoặc hợp mặt đồng phẳng. Không dùng để tuyên bố đã làm sạch topology.
- `list_materials`: đọc tên chính xác, màu hex, opacity, có texture hay không.
- `create_material(name, color_hex, opacity)`: màu `#RRGGBB`, opacity 0..1; trùng tên khác thuộc tính bị từ chối để không đổi màu hàng loạt ngoài ý muốn. Dùng tên mới cho biến thể.
- `apply_material(persistent_id, material_name, child_path=[], mode="instance")`: ID group/component root, đường dẫn ID các nhóm con. `instance` giữ màu mặt đã có; `faces` gán cả hai phía tất cả mặt con và ghi đè màu trong phạm vi. Không sửa khi đang mở group; từ chối tổ tiên/nhánh dùng chung definition theo giới hạn schema. Kết quả trả material đã đọc lại và số mặt được gán.
- `make_component(persistent_id, request_key, name)`: chuyển root Group thành Component có outer definition riêng, giữ placement; cập nhật ID mới. Không tự Make Unique toàn bộ con. Chỉ dùng khi yêu cầu Component; quy ước hiện tại của người dùng là Group riêng từng tầng, dùng `combine_groups` mà không tự chuyển sang Component.
- `get_entity`/`list_group_children`: đọc material trực tiếp, definition name/count khi là component; material null có thể nghĩa là kế thừa, không nhất thiết không có màu hiển thị.

### Các bridge cũ (tham khảo lịch sử)

## Bộ công cụ bridge cũ

| Tool | Cách dùng cho nhà phố | Giới hạn cần nhớ |
|---|---|---|
| `sketchup_status` | Kiểm tra kết nối đầu phiên | Không cung cấp toàn bộ model hoặc chứng minh đơn vị |
| `sketchup_get_selection` | Lấy ID và dữ liệu cơ bản của component được chọn | Không phải liệt kê toàn model |
| `sketchup_create_component` | Tạo `cube`, `cylinder`, `sphere`, `cone`; `dimensions`, `position` | Cube có thể là khối hộp chữ nhật; cần xác minh điểm đặt |
| `sketchup_transform_component` | `id`, `position`, `rotation`, `scale` | Position được mô tả là vị trí mới; không tự coi là vector dịch. Pivot và cách cộng góc cần xác minh |
| `sketchup_boolean_operation` | `target_id`, `tool_id`, `operation`, `delete_originals` | Hai solid kín; difference giữ target trừ tool; kết quả có ID mới |
| `sketchup_set_material` | `id`, `material` là tên/màu | Không có tham số texture UV hay độ trong suốt trong schema hiện tại |
| `sketchup_delete_component` | Xóa đúng `id` | Chỉ xóa ID thuộc phạm vi tác vụ đã xác định |
| `sketchup_export_scene` | `format`: skp/dae/obj/stl/png/jpg | Không có trường chọn path hoặc camera; khả năng định dạng phụ thuộc phiên bản |

Tool chamfer/fillet có thể hữu ích cho chi tiết được yêu cầu, không cần cho dựng thô. Tool mộng gỗ không dùng thay công cụ kiến trúc.

Hiện chưa có tool import DWG/DXF, đọc mọi entity, đặt tên, tạo Tags/group lồng nhau, copy instance, Make Unique, vẽ polygon tùy ý, tạo scene/camera, đo bounding box hoặc thực thi Ruby tùy ý. Không suy ra các khả năng đó từ tên server.

Nếu CAD chưa được đọc: ưu tiên connector CAD phù hợp nếu có để trích xuất tọa độ/kích thước và giữ nguyên bản vẽ; chỉ đọc schema các tool cần thiết. Nếu không có, dùng bản xuất PDF/ảnh hoặc bảng số liệu người dùng cung cấp. CAD đã import trong SketchUp không đồng nghĩa MCP đọc được các đường CAD đó.

## Đơn vị và khối mẫu

Mô tả endpoint hiện tại nhắc cả “model units” lẫn mặc định inch. Vì vậy cần xác minh thực nghiệm hoặc tài liệu triển khai trước khi dựng hàng loạt; thay đơn vị hiển thị không đủ làm bằng chứng.

Nếu endpoint đã được xác minh dùng inch, khối rộng 1000, sâu 200, cao 3000 mm tương ứng `dimensions = [1000/25.4, 200/25.4, 3000/25.4]`. Chuyển đổi cả `position`. Không chuyển đổi `rotation` (độ) hoặc `scale` (tỷ lệ).

Tạo một khối đơn giản ở vùng không ảnh hưởng model theo gốc đã xác định; lưu ID và quan sát/đo kích thước, điểm gốc. Không tạo thử trong model khi người dùng chỉ yêu cầu xây dựng skill hoặc lập kế hoạch. Không tự sửa mô hình thật để thử các pivot xoay chưa rõ.

## Phương án chia khối tạm khi thiếu công cụ tạo lỗ

Các khối chia dưới đây chỉ là bước dựng trung gian khi đích bàn giao là tường liền: cần hợp hình học và làm sạch mặt đồng phẳng sau đó, hoặc báo rõ giới hạn chưa thực hiện được. Ví dụ tính toán thuần túy, không phải kích thước mặc định: tường chạy theo X, dài L, dày t, cao H; cửa bắt đầu tại a, rộng w, bậu s, cao h tính từ chân tường. Kiểm tra `0 <= a`, `a+w <= L`, `0 <= s`, `s+h <= H`.

Sau khi xác minh điểm đặt là góc dưới, tạo các khối từ gốc tường `(x0,y0,z0)`:

| Phần | Kích thước mm | Điểm đặt mm |
|---|---|---|
| Bên trái | `[a,t,H]` | `[x0,y0,z0]` |
| Bên phải | `[L-a-w,t,H]` | `[x0+a+w,y0,z0]` |
| Dưới bậu | `[w,t,s]` | `[x0+a,y0,z0]` |
| Trên cửa | `[w,t,H-s-h]` | `[x0+a,y0,z0+s+h]` |

Bỏ khối có kích thước bằng 0; từ chối kích thước âm. Với cửa đi s=0, không có khối dưới bậu. Nhiều cửa: chia tường thành các khoảng không chồng nhau theo tọa độ cửa, không lặp nguyên tường cho từng cửa.

Tường chạy theo Y có thể đổi cách bố trí width/depth và tọa độ, tránh xoay khi chưa biết pivot. Tường xiên phải xác minh quy ước transform hoặc dùng công cụ hình học phù hợp; không dựng bậc thang hộp thay tường xiên mà không báo mức xấp xỉ.

Sàn chữ L hoặc sàn có ô thang có thể chia thành các khối chữ nhật không chồng lấn khi hình học cho phép. Hình phức tạp cần công cụ polygon/solid khác hoặc thao tác người dùng; không che lỗ bằng vật liệu.

## Boolean và xử lý kết quả

1. Lưu target và cutter ID cùng kích thước/nguồn.
2. Gọi difference với `delete_originals=false` nếu endpoint hỗ trợ đúng như mô tả.
3. Đọc nội dung kết quả, kiểm tra `isError` và lỗi bên trong chuỗi `result`; không coi response có content là thành công.
4. Xác định ID mới và kiểm tra kết quả. Nguồn giữ lại có thể che lỗ của kết quả trong viewport; nếu không thể cô lập/quan sát, chưa được xem là đã kiểm chứng và nên ưu tiên cách chia đoạn trước đó.
5. Sau xác minh, xóa riêng nguồn cũ và cutter thuộc tác vụ; cập nhật nhật ký sang ID mới.

Không retry mù khi timeout. Giới hạn thử lại lỗi xác định: sửa nguyên nhân một lần, nếu cùng lỗi tiếp diễn thì chuyển cách dựng tương đương có thể kiểm chứng hoặc báo điểm bị chặn. Giữ dữ liệu đã dựng đúng.

## Nhịp thao tác

Lệnh thay đổi model thực hiện tuần tự, đọc kết quả trước lệnh phụ thuộc. Dựng thử một cấu kiện đại diện rồi mới triển khai lô nhỏ theo tầng/hạng mục. Lưu nhật ký sau mỗi lô để biết chính xác phần nào đã tạo nếu phiên bị ngắt.

Chỉ đánh dấu trạng thái `verified` khi có đo/đọc/quan sát tương ứng; các trạng thái hữu ích khác là `planned`, `created`, `needs-check`, `blocked`. Kiểm tra số học bảng cấu kiện không thay thế kiểm tra model.
