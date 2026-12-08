---
name: com-sketchup-mat-bang
description: Dựng lại mặt bằng nhà từ ảnh bản vẽ 2D (kèm hoặc không kèm phối cảnh 3D) vào SketchUp đang mở qua MCP (eval_ruby) cho COM Design; dùng khi được giao dựng, sửa hoặc kiểm tra mô hình SketchUp từ mặt bằng: đọc trục và kích thước, tường 220/110 liền khối, chỗ giao tường, cửa đi và cửa sổ khung nhôm kính, sàn và sảnh, nội thất sơ bộ bằng khối bo cong.
---

# Dựng mặt bằng SketchUp từ ảnh bản vẽ (COM Design)

Phiên bản 1.0.0 (08/12/2026). Rút ra từ lần dựng thật đầu tiên (nhà 1 tầng 13000 × 9000), đã được Giám đốc duyệt nội dung. Đã chạy skill-creator 08/12/2026: 19/19 tiêu chí đạt khi có skill, 82% khi không có skill (3 tình huống thử trong `evals/`).

Dùng khi người dùng gửi ảnh mặt bằng (2D, có thể kèm phối cảnh 3D) và yêu cầu dựng lại trong SketchUp đang mở, qua MCP `sketchup-mcp2` (công cụ chính: `eval_ruby`, `get_model_info`, `get_viewport_screenshot`). Trả lời bằng tiếng Việt.

## 0. Những lỗi người dùng đã bắt sửa — KHÔNG được lặp lại

1. **Sai vị trí cửa (cửa phòng ngủ 1 đặt giữa phòng, thực tế ở góc sát tường).** Nguyên nhân: đoán từ ảnh thu nhỏ. Khi soi kỹ còn phát hiện sai thêm: dựng tường ở chỗ bản vẽ để hở (khách–bếp, phòng thờ–khách), sai khu WC (WC riêng mở từ phòng ngủ, WC chung vào từ lối đi bếp), sai bề rộng và tường chứa cửa sổ. → Luôn làm mục 1 (soi phóng to) trước khi dựng, cho **mọi** cửa và **mọi** đoạn tường.
2. **Phần tường trên cửa bị tách thành khối riêng.** Không ghép tường từ nhiều hộp (đoạn trái, đoạn phải, đoạn trên cửa, đoạn dưới cửa sổ). → Mỗi tường là một khối liền, cửa khoét vào (mục 3).
3. **Chỗ giao tường sai (tường chồng lên nhau, mặt trên hiện vạch/ô thừa).** Nguyên nhân: tường nhánh chạy tới tim tường chính. → Cắt tường dừng đúng mặt tường giao, rồi gộp toàn bộ bằng `outer_shell` thành một solid (mục 3).
4. **Va chạm nội thất với cửa:** tủ bếp cao 850 nằm dưới cửa sổ bậu 800; tủ đặt chắn cửa đi. → Kiểm tra trước khi giao, báo và hỏi người dùng cách xử lý (ví dụ nâng bậu cửa sổ bếp lên 900–1000).

## 1. Đọc bản vẽ cho đúng TRƯỚC khi dựng

1. Mở ảnh gốc bằng Python/PIL, **cắt và phóng to 4–6 lần từng vùng** (hàng phòng trên, cụm WC, phòng khách–bếp, mặt tiền, sảnh, phòng thờ, dải tường sau) rồi `Read` ảnh cắt để soi.
2. Lập quy đổi px → mm: lấy toạ độ px của các trục và kích thước tổng để ra mm/px (tính riêng theo X và theo Y).
3. Với từng cửa: xác định **bản lề ở đâu, cung mở quét vào phòng nào, nằm trên tường nào** → tâm và bề rộng (đo từ hai mép ô cửa, không ước theo tâm phòng). Cửa hai cánh = hai cung đối xứng.
4. Phân biệt **nét đậm liền = tường**, **nét chấm gạch = trục / không có tường**. Chỗ chỉ có nét trục hoặc chỉ có cột/đầu tường là ô hở, không dựng tường.
5. Cửa sổ = đoạn tường thay bằng 2–3 nét mảnh song song. Kiểm tra cả 4 cạnh mỗi phòng (cửa sổ có thể ở tường hông). Không mặc định phòng nào cũng có cửa sổ, không mặc định cửa sổ nằm giữa phòng.
6. Đối chiếu ảnh phối cảnh 3D để xác nhận chỗ mơ hồ.
7. Chỗ vẫn không rõ: nội suy hợp lý và **liệt kê rõ trong câu trả lời** để người dùng kiểm tra.
8. Lập bảng trục + danh sách tường (tim, điểm đầu/cuối, dày) + danh sách cửa (tường, tâm, rộng, cao, bậu, số cánh) trước khi viết code.

## 2. Quy ước mặc định (khi người dùng không nói khác)

- Trục = tim tường. X1 = 0, Y1 = 0 (Y1 là mặt tiền, Y tăng vào trong nhà).
- Tổng nhịp đọc được lệch kích thước tổng người dùng cho → chỉnh nhịp lớn cho khớp và **báo lại**.
- Tường ngoài và tường trên trục dày **220**; vách phụ (WC, phòng thờ…) dày **110**. Tường cao **3800**.
- Cửa sảnh chính cao **3000**, cửa phòng cao **2400**; cửa sổ bậu **800**, cao **1400**.
- Cửa là **khung nhôm kính**: khung 50 mm, sâu 60 mm, đặt giữa bề dày tường; kính 8 mm; ray chân cửa đi 100 mm; rộng ≥ 1200 → 2 cánh (hoặc theo bản vẽ).
- Sàn ±0.000, tấm sàn dày 450 hướng xuống; sảnh, bậc bằng khối đá.
- **Nội thất vẽ cho tất cả các phòng**, kể cả phòng ngủ và WC (mục 4). Chỉ bỏ phòng nào khi người dùng yêu cầu riêng trong lần giao việc đó.
- Yêu cầu riêng của từng lần (chiều cao khác, bỏ nội thất phòng nào…) luôn thắng quy ước mặc định.
- Ruby trong SketchUp tính bằng inch → luôn dùng `.mm`.

## 3. Quy tắc dựng tường

- **Mỗi tường là MỘT khối liền**: vẽ biên dạng mặt đứng (dài × 3800), cửa đi là khấc từ chân tường, cửa sổ là lỗ trong biên dạng, rồi pushpull theo bề dày.
- **Chỗ giao không chồng nhau**: tường nhánh dừng đúng **mặt** tường chính (ví dụ tường ngăn phòng ngủ chạy từ Y3+110 đến Y4−110). Góc nhà: một tường ôm góc (−110…L+110), tường kia dừng ở mặt trong.
- Kiểm tra `manifold?` từng tường, rồi **gộp toàn bộ bằng `outer_shell`** thành một solid tên `TUONG` để mặt trên liền mạch ở chỗ giao chữ T và góc.
- Khung cửa ở group riêng `CUA - KHUNG NHOM KINH`, mỗi ô một group tên `D-<tường>-<rộng>x<cao>` / `CS-...`.
- Tag: `KT-Tuong`, `KT-Cua`, `KT-San`, `NT - Noi that`. Vật liệu tiền tố `COM_` (COM_Tuong, COM_NhomKhung, COM_Kinh alpha 0.35, COM_San, COM_DaSanh, COM_Go, COM_Ni, COM_TuToi, COM_Trang, COM_Tham).

### Mẫu hàm tường liền khối

```ruby
# dir :h = tường chạy theo X tại y=c ; :v = tường chạy theo Y tại x=c
# a..b đã cắt vừa mặt tường giao ; ops: [tam, rong, bau, cao] (bau=0 là cửa đi)
wall = lambda do |dir,c,a,b,th,ops,name|
  g=root.add_group; g.name=name; e=g.entities; off=c-th/2.0
  pt=lambda{|s,z| dir==:h ? Geom::Point3d.new(s.mm,off.mm,z.mm) : Geom::Point3d.new(off.mm,s.mm,z.mm)}
  poly=[pt.(a,0)]
  ops.select{|o| o[2]==0}.sort_by{|o| o[0]}.each{|o| s0=o[0]-o[1]/2.0; s1=o[0]+o[1]/2.0
    poly+=[pt.(s0,0),pt.(s0,o[3]),pt.(s1,o[3]),pt.(s1,0)]}
  poly+=[pt.(b,0),pt.(b,H),pt.(a,H)]
  e.add_face(poly)
  ops.select{|o| o[2]>0}.each{|o| s0=o[0]-o[1]/2.0; s1=o[0]+o[1]/2.0
    hf=e.add_face(pt.(s0,o[2]),pt.(s1,o[2]),pt.(s1,o[2]+o[3]),pt.(s0,o[2]+o[3])); hf.erase! if hf && hf.valid?}
  f=e.grep(Sketchup::Face).max_by(&:area); n=f.normal
  f.reverse! if (dir==:h ? n.y : n.x)<0
  f.pushpull(th.mm); parts<<g
end
# sau khi gọi wall.() cho mọi tường:
res=parts.first; parts[1..-1].each{|p| res=res.outer_shell(p)}
res.name='TUONG'
```

## 4. Nội thất sơ bộ

- Khối hộp **bo cong ở góc** (đa giác 4 cung, 6 đoạn/cung, bán kính 60–200) pushpull lên; bàn tròn dùng `add_circle` 32 cạnh. Ghế = mặt ngồi cao 450 + tựa lưng dày 60 phía đối diện hướng nhìn.
- Đặt theo đúng ký hiệu trên bản vẽ (đo từ ảnh cắt phóng to), không tự sắp theo thói quen.
- Gợi ý kích thước khi bản vẽ không rõ:
  - Phòng khách: sofa sâu 800–900, cao ngồi 420, tựa 800; bàn trà cao 400; kệ TV sâu 400 cao 450.
  - Bếp ăn: tủ dưới sâu 600 cao 850; tủ trên sâu 350 từ cao 1500; tủ lạnh 700×700 cao 1850; bàn ăn cao 750.
  - Phòng ngủ: giường 1600×2000 hoặc 1800×2000 cao 450, đầu giường cao 1000; tủ áo sâu 600 cao 2400; bàn làm việc/bàn trang điểm sâu 500 cao 750; tủ đầu giường 450×400.
  - WC: bồn cầu ~400×700; lavabo ~500×450 cao 850; khu tắm có vách kính. Theo thói quen COM Design: tâm thiết bị cách mặt tường gần nhất 450 mm, các thiết bị cách nhau 800–900 mm (tâm đến tâm) khi phòng đủ rộng.
  - Phòng thờ: bàn thờ sát tường cao 1100 + tầng trên, đôn/lọ hai bên, bàn trà giữa phòng.
- Kiểm tra va chạm trước khi giao (mục 0.4).

## 5. Quy trình làm việc

1. `get_model_info` (đơn vị, model trống hay không).
2. Soi bản vẽ theo mục 1, lập bảng trục / tường / cửa.
3. Một lệnh `eval_ruby` dựng tường liền khối + gộp `outer_shell` + khung cửa + sàn/sảnh, bọc trong `start_operation … commit_operation` **trong cùng lệnh**. Câu cuối trả về chuỗi kiểm tra (số tường, `manifold?`).
4. `get_viewport_screenshot` góc `top` và `iso` (shaded, zoom_extents); soi kỹ vị trí cửa và chỗ giao tường; có thể tạm tắt tag `KT-Tuong` để xem nội thất (nhớ bật lại).
5. Lệnh thứ hai dựng nội thất, rồi chụp kiểm tra lại.
6. Khi sửa: xoá group cũ theo tên rồi dựng lại, giữ nguyên phần không liên quan. Nếu lúc sửa phát hiện lỗi khác thì sửa luôn và báo rõ.
7. Báo cáo ngắn: đã dựng gì, kích thước đã nội suy, chỗ mơ hồ cần xác nhận.

## 6. Lưu ý kỹ thuật

- `eval_ruby` trả về `.to_s` của biểu thức cuối; `puts` không hiện.
- `def` và hằng số trong eval thành toàn cục → dùng lambda cục bộ; mỗi lệnh eval mới khai báo lại lambda.
- Mặt mới tạo có thể ngược pháp tuyến: kiểm tra `normal` rồi `reverse!` trước khi pushpull.
- Không xoá thực thể có sẵn của người dùng (ví dụ hình người mặc định) nếu không được yêu cầu.
