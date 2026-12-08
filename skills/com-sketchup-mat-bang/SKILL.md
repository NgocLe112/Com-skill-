---
name: com-sketchup-mat-bang
description: Dựng hoặc sửa mô hình kiến trúc trong SketchUp qua MCP (eval_ruby) từ mặt bằng của COM Design (ảnh, PDF, ảnh chụp CAD, phác tay hay kích thước đọc miệng; một hay nhiều tầng): tường liền khối, cửa nhôm kính, sàn, sảnh, ban công, cầu thang, nội thất khối sơ bộ. Dùng cả khi người dùng chỉ ra lỗi trên mô hình SketchUp đang mở.
---

# Dựng mô hình SketchUp từ mặt bằng (COM Design)

Phiên bản 2.0.0 (08/12/2026), đã được Giám đốc duyệt. Bản 1.0.0 rút từ một công trình cụ thể; bản này viết lại thành quy tắc chung cho mọi loại nhà, bổ sung nhiều tầng và cầu thang.

Áp dụng cho nhà cấp 4, nhà ống, nhà phố, biệt thự, căn hộ, nhà nhiều tầng.
Công cụ: MCP `sketchup-mcp2` (`eval_ruby`, `get_model_info`, `get_viewport_screenshot`).
Trả lời bằng ngôn ngữ của người dùng.

## 1. Thứ tự ưu tiên

1. Yêu cầu riêng của người dùng trong lần giao việc (chiều cao, độ dày, bỏ nội thất phòng nào...).
2. Số liệu ghi trên bản vẽ (dim, cao độ, ký hiệu).
3. Số đo được từ hình (quy đổi px → mm).
4. Quy ước mặc định ở mục 4.

Khi hai nguồn mâu thuẫn, dùng nguồn ưu tiên cao hơn và báo lại chỗ mâu thuẫn.

## 2. Đọc bản vẽ trước khi dựng (bắt buộc)

Lỗi hay gặp nhất là đoán từ hình nhỏ. Vì vậy:

- **Phóng to từng vùng** (cắt ảnh bằng Python/PIL, phóng 4–6 lần, `Read` để xem). Soi lần lượt mọi cạnh của mọi phòng. Bản vẽ nhiều trang/nhiều tầng: soi từng trang.
- **Quy đổi px → mm** từ các trục có dim, tính riêng theo hai phương. Kiểm tra lại bằng diện tích phòng ghi trên bản vẽ (nếu có): lệch trên 5% là đọc sai.
- **Phân biệt nét:**
  - nét đậm liền = tường; dày/mỏng → tường chính/vách;
  - nét chấm gạch = trục, không phải tường;
  - chỉ có cột hoặc đầu tường mà không có nét nối = ô hở, không dựng tường;
  - 2–3 nét mảnh song song trong tường = cửa sổ / vách kính;
  - cung tròn = cửa mở quay (bản lề ở tâm cung); hai cung = cửa 2 cánh; nét song song lệch nhau = cửa trượt; khoảng trống không cung = ô cửa không cánh.
- **Mỗi cửa phải xác định:** nằm trên tường nào, bản lề bên nào, mở vào phòng nào, mép cửa cách tường giao bao nhiêu. Không đặt cửa "giữa phòng" theo cảm tính.
- **Không mặc định** phòng nào cũng có tường kín, có cửa sổ, cửa sổ nằm giữa tường. Kiểm tra lối vào từng phòng (WC riêng có thể mở từ phòng ngủ, phòng có thể mở thông).
- **Cầu thang:** đọc theo mục 7.1.
- Có phối cảnh 3D thì dùng để xác nhận chỗ mơ hồ.
- **Lập bảng trước khi viết code:** trục; tường (điểm đầu, điểm cuối, dày, cao); ô mở (tường, khoảng cách từ đầu tường đến tâm, rộng, bậu, cao, loại, số cánh); cao độ sàn từng tầng; cầu thang (loại, điểm bắt đầu, hướng lên, số bậc, rộng vế, chiếu nghỉ).
- Chỗ không đọc được: nội suy hợp lý và ghi vào danh sách cần xác nhận.

## 3. Hệ toạ độ

- Trục = tim tường (trừ khi bản vẽ ghi khác). Gốc tại giao trục đầu tiên ở góc mặt tiền trái; X dọc mặt tiền, Y vào trong nhà, Z lên trên.
- Tổng các nhịp lệch kích thước tổng người dùng cho → phân bù vào nhịp không ghi rõ, báo lại.
- Tường không theo trục (xiên, gãy) vẫn dựng được: tường định nghĩa bằng hai điểm đầu–cuối bất kỳ.
- Nhiều tầng: mỗi tầng một group `TANG <n>` đặt ở cao độ mặt sàn tầng; tường tầng trên đặt từ mặt sàn.

## 4. Quy ước mặc định (người dùng không nói thì dùng)

| Hạng mục | Mặc định |
|---|---|
| Tường bao, tường trên trục | 220 |
| Vách ngăn phụ (WC, kho, phòng thờ...) | 110 |
| Cao tường tầng trệt / tầng trên | 3800 / 3600 (đến đáy sàn trên) |
| Sàn | tầng trên dày 120; tầng trệt khối nền dày 450 hướng xuống |
| Cửa chính / cửa phòng / cửa WC | cao 3000 / 2400 / 2400 |
| Cửa sổ | bậu 800, cao 1400; cửa sổ trên bếp hoặc bàn: bậu ≥ 1000 (báo) |
| Cửa | khung nhôm kính: khung 50, sâu 60, giữa bề dày tường; kính 8; ray chân 100; rộng ≥ 1200 → 2 cánh |
| Lan can ban công, sảnh, mép lỗ thông tầng | cao 1100 |
| Cầu thang | xem mục 7.2 |

Đơn vị: Ruby trong SketchUp tính bằng inch → luôn dùng `.mm`.

## 5. Quy tắc dựng tường (rút từ lỗi đã bị sửa)

- **Mỗi tường là MỘT khối liền:** vẽ biên dạng mặt đứng, cửa đi là khấc từ chân tường, cửa sổ là lỗ, rồi đẩy theo bề dày. Không ghép tường từ nhiều hộp (sẽ có khối rời trên cửa).
- **Chỗ giao không chồng nhau:** ở mọi chỗ giao L, T, X, một tường chạy suốt, tường kia dừng đúng mặt tường chạy suốt (không chạy tới tim). Ở góc nhà, một tường ôm góc thêm nửa bề dày.
- **Gộp:** kiểm tra `manifold?` từng tường, rồi gộp tất cả tường một tầng bằng `outer_shell` thành solid `TUONG`. Không gộp được (bản không có Solid Tools hoặc lỗi hình) thì để từng tường trong group `TUONG` và báo.
- Mép cửa sát tường giao: để lại tối thiểu 50 mm, ít hơn thì báo.
- Khung cửa, kính, lan can để group riêng, không gộp vào tường.

### Mẫu hàm tường (mọi hướng)

```ruby
# p1, p2: [x, y] mm (điểm đầu/cuối đã cắt vừa mặt tường giao)
# ops: [[khoang_cach_tu_p1_den_tam, rong, bau, cao], ...]  bau = 0 là cửa đi
wall = lambda do |p1,p2,th,ops,name,z0=0,h=H|
  ax,ay=p1; bx,by=p2; len=Math.hypot(bx-ax,by-ay)
  ux,uy=(bx-ax)/len,(by-ay)/len; nx,ny=-uy,ux
  ox,oy=ax-nx*th/2.0, ay-ny*th/2.0
  g=parent.add_group; g.name=name; e=g.entities
  pt=lambda{|s,z| Geom::Point3d.new((ox+ux*s).mm,(oy+uy*s).mm,(z0+z).mm)}
  poly=[pt.(0,0)]
  ops.select{|o| o[2]==0}.sort_by{|o| o[0]}.each{|o| s0=o[0]-o[1]/2.0; s1=o[0]+o[1]/2.0
    poly+=[pt.(s0,0),pt.(s0,o[3]),pt.(s1,o[3]),pt.(s1,0)]}
  poly+=[pt.(len,0),pt.(len,h),pt.(0,h)]
  e.add_face(poly)
  ops.select{|o| o[2]>0}.each{|o| s0=o[0]-o[1]/2.0; s1=o[0]+o[1]/2.0
    f=e.add_face(pt.(s0,o[2]),pt.(s1,o[2]),pt.(s1,o[2]+o[3]),pt.(s0,o[2]+o[3])); f.erase! if f && f.valid?}
  f=e.grep(Sketchup::Face).max_by(&:area)
  f.reverse! if f.normal.dot(Geom::Vector3d.new(nx,ny,0))<0
  f.pushpull(th.mm); parts<<g; g
end
# gộp: res=parts.first; parts[1..-1].each{|p| res=res.outer_shell(p) || res}
```

## 6. Sàn, sảnh, ban công, tầng trên

- Sàn theo đường bao mặt ngoài tường; ô thông tầng, giếng trời, lỗ cầu thang khoét khỏi sàn tầng trên (lỗ cầu thang theo mục 7.4).
- Sảnh, bậc tam cấp, ban công: khối đơn giản theo bản vẽ; không có số đo thì ước lượng và báo.
- Mép ban công, mép lỗ thông tầng, mép lỗ cầu thang ở tầng trên: lan can cao 1100.

## 7. Cầu thang

### 7.1 Đọc cầu thang trên bản vẽ

- **Loại:** thẳng một vế; chữ L (hai vế vuông góc, một chiếu nghỉ góc); chữ U (hai vế song song ngược chiều, chiếu nghỉ đầu); ba vế; bậc rẻ quạt ở góc; xoắn/cong.
- **Hướng lên:** theo mũi tên và chữ "LÊN"/"UP"; mũi tên bắt đầu ở bậc đầu tiên. Nét cắt chéo (zigzag) trên mặt bằng tầng dưới là chỗ cắt ngang, phần sau nét cắt thuộc tầng trên.
- **Số bậc:** đếm số nét bậc trên từng vế (cả hai tầng nếu bản vẽ chia đôi), đối chiếu số ghi trên bản vẽ nếu có. Bậc cuối thường trùng mặt sàn tầng trên nên số mặt bậc = số cổ bậc − 1 trên mỗi đường đi liền.
- **Kích thước:** rộng vế, chiều dài vế, kích thước chiếu nghỉ, khe giữa hai vế (chữ U), vị trí bậc đầu so với tường/trục.
- **Ràng buộc xung quanh:** cửa gần chân thang, cửa sổ trên vách thang, cột, dầm, gầm thang dùng làm WC/kho.

### 7.2 Thông số

| Thông số | Mặc định / giới hạn |
|---|---|
| Cổ bậc h | h = cao tầng ÷ số bậc; nằm trong 150–175 (quá 175 thì báo) |
| Mặt bậc b | 250–300; kiểm tra 2h + b trong khoảng 600–640 |
| Rộng vế | ≥ 900 (nhà ống chật cho phép 800, báo lại) |
| Chiếu nghỉ | sâu ≥ rộng vế |
| Thông thủy (từ mũi bậc đến đáy sàn/dầm trên) | ≥ 2000 |
| Bản thang (bê tông) | dày 120 dưới mũi bậc |
| Tay vịn, lan can thang | cao 900 tính từ mũi bậc; mép lỗ sàn tầng trên cao 1100 |

Số bậc tính: n = làm tròn(cao tầng ÷ 165), rồi h = cao tầng ÷ n. Không đủ chỗ cho n·b trên mặt bằng thì đề xuất thêm chiếu nghỉ, bậc rẻ quạt hoặc giảm b, và báo. Có skill `com-congnang` thì dùng `stair.py` của nó để tính và đối chiếu.

### 7.3 Dựng

- Mỗi cầu thang là một group `CAU THANG <tên>` trên tag `KT-CauThang`, đặt ở cao độ sàn tầng dưới.
- **Bậc:** mỗi bậc một khối từ mặt bản thang lên mặt bậc (hoặc khối đặc tới sàn khi gầm thang được xây kín). Bậc rẻ quạt: khối hình quạt từ tâm góc.
- **Bản thang:** khối nghiêng dày 120 dưới mũi bậc, nối chiếu nghỉ và sàn.
- **Chiếu nghỉ:** khối phẳng ở đúng cao độ (số bậc đã đi × h).
- **Lan can:** khối mỏng (dày 50) hoặc thanh tay vịn theo đường mũi bậc, cao 900; kính hoặc thanh đứng tuỳ bản vẽ, không rõ thì dùng khối kính mỏng.
- Bậc đầu và bậc cuối khớp đúng mặt sàn hai tầng; tổng chiều cao các bậc = chênh cao độ sàn.

### 7.4 Lỗ sàn tầng trên

- Khoét sàn tầng trên theo hình chiếu phần thang cần thông thủy: từ bậc mà khoảng cách mũi bậc tới đáy sàn trên còn < 2000 trở đi, cộng thêm chiếu nghỉ trên nếu nằm dưới sàn.
- Mép lỗ sàn có lan can 1100 (trừ cạnh nối tiếp vế thang).
- Kiểm tra lại thông thủy bằng cách đo từ mũi bậc dưới mép lỗ sàn tới đáy sàn; thiếu thì báo kèm số đo.

### 7.5 Kiểm tra cầu thang

- [ ] Hướng lên đúng mũi tên bản vẽ; bậc đầu ở đúng vị trí.
- [ ] Số bậc, h, b, 2h+b trong giới hạn; ghi lại các số này trong báo cáo.
- [ ] Rộng vế, chiếu nghỉ đúng bản vẽ hoặc đạt tối thiểu.
- [ ] Thông thủy ≥ 2000 dọc cả đường đi.
- [ ] Bậc đầu không chắn cửa, không đè lên tường hay cột.
- [ ] Lỗ sàn tầng trên đã khoét và có lan can.

## 8. Nội thất sơ bộ

- Mặc định vẽ cho **mọi phòng**; bỏ phòng nào chỉ khi người dùng yêu cầu.
- Khối hộp **bo góc trên mặt bằng** (bán kính 40–200), bàn tròn bằng hình tròn 32 cạnh.
- Ưu tiên đặt đúng ký hiệu trên bản vẽ. Không có ký hiệu thì đặt theo công năng, chừa lối đi ≥ 700 và không chắn cung mở cửa.
- Kích thước gợi ý:
  - Khách: sofa sâu 800–900, ngồi 420, tựa 800; bàn trà cao 400; kệ TV sâu 400.
  - Bếp: tủ dưới sâu 600 cao 850; tủ trên sâu 350 từ cao 1500; tủ lạnh 700×700×1850; bàn ăn cao 750, ghế 450.
  - Ngủ: giường 1600 hoặc 1800 × 2000, cao 450, đầu giường cao 1000; tủ áo sâu 600 cao 2400; bàn sâu 500 cao 750.
  - WC: bồn cầu ~400×700, lavabo ~500×450 cao 850, khu tắm có vách kính; tâm thiết bị cách mặt tường gần nhất 450, thiết bị cách nhau 800–900 tâm–tâm khi đủ chỗ (không đủ thì báo).
  - Thờ: bàn thờ sát tường cao 1100 + tầng trên.
  - Làm việc, kho, giặt phơi, gara, gầm thang: khối theo công năng tương ứng.
- **Kiểm tra va chạm:** đồ chắn cửa hoặc chân thang, mặt tủ cao hơn bậu cửa sổ, đầu giường chắn cửa sổ → báo và đề xuất cách xử lý.

## 9. Tổ chức mô hình

- Group: `TUONG`, `CUA - KHUNG NHOM KINH`, `SAN - SANH`, `CAU THANG <tên>`, `NOI THAT SO BO` (nhiều tầng thì lồng trong `TANG <n>`).
- Tag: `KT-Tuong`, `KT-Cua`, `KT-San`, `KT-CauThang`, `NT - Noi that`.
- Vật liệu tiền tố `COM_`: Tuong, NhomKhung, Kinh (trong suốt 0.35), San, DaSanh, Go, Ni, TuToi, Trang, Tham.
- Không xoá thứ có sẵn của người dùng. Khi sửa chỉ xoá và dựng lại group của mình theo tên.

## 10. Quy trình

1. `get_model_info` (đơn vị, có gì sẵn).
2. Đọc bản vẽ theo mục 2, lập bảng.
3. Mỗi lệnh `eval_ruby` dựng một phần (tường + cửa + sàn từng tầng; rồi cầu thang và lỗ sàn; rồi nội thất), có `start_operation … commit_operation` trong cùng lệnh và trả về chuỗi kiểm tra.
4. Sau mỗi phần: chụp `top` và `iso`, đối chiếu với bản vẽ. Soi kỹ vị trí cửa, chỗ giao tường, ô hở, hướng thang.
5. Khi người dùng chỉ ra một lỗi: sửa lỗi đó, rồi soi lại cả mô hình tìm lỗi cùng loại ở chỗ khác, sửa luôn và báo.
6. Báo cáo ngắn: đã dựng gì, kích thước nội suy, thông số cầu thang, chỗ cần xác nhận, va chạm phát hiện.

## 11. Danh sách kiểm tra trước khi giao

- [ ] Mọi cửa đúng tường, đúng phía, đúng hướng mở so với bản vẽ.
- [ ] Không có tường ở chỗ bản vẽ để hở; không thiếu tường ở chỗ bản vẽ có.
- [ ] Tường liền khối, không có khối rời trên cửa.
- [ ] Không chỗ giao nào chồng nhau; tường đã gộp thành solid.
- [ ] Chiều cao, bậu, độ dày đúng yêu cầu hoặc mặc định.
- [ ] Cầu thang đạt mục 7.5.
- [ ] Nội thất không chắn cửa, không đè cửa sổ.
- [ ] Diện tích phòng khớp bản vẽ (±5%).

## 12. Lưu ý kỹ thuật

- `eval_ruby` trả về giá trị dòng cuối; `puts` không hiện.
- Dùng lambda cục bộ (không `def`, tránh hằng số toàn cục); mỗi lệnh eval khai báo lại.
- Kiểm tra `normal` và `reverse!` trước khi `pushpull`.
- `outer_shell` có thể trả `nil`: giữ khối cũ, báo lại.
