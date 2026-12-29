# Com-skill-

Kho skill dùng chung cho các nhân viên AI của **COM Design**: Claude, ChatGPT và Codex dùng chung một bộ, theo chuẩn mở Agent Skills (mỗi skill là một thư mục có tệp `SKILL.md`).

> Kho đang để **công khai**. Không đưa vào đây mật khẩu, token, khóa API, dữ liệu khách hàng hay tài liệu nội bộ.

## Danh sách skill

| Skill | Phòng ban | Làm gì | Cần gì | Trạng thái |
|---|---|---|---|---|
| [com-brand](skills/com-brand) | Chung | Thông tin thương hiệu, liên hệ, logo, giọng văn, những điều không được bịa | — | Đã kiểm thử 29/11/2026 (skill-creator, 8/8) |
| [com-video-edit](skills/com-video-edit) | 08 Edit video | Cắt im lặng, phụ đề tiếng Việt, chuẩn âm -14 LUFS, khung dọc 1080x1920, logo | Python 3.8+, FFmpeg | Đã kiểm thử 29/11/2026 (skill-creator, 11/11) |
| [social](skills/social) | 05 Marketing | Bài mạng xã hội: Facebook, TikTok, Instagram, kịch bản video ngắn | — | Đã kiểm thử 29/11/2026 |
| [copywriting](skills/copywriting) | 05 Marketing | Viết nội dung trang web, quảng cáo, tiêu đề | — | Đã kiểm thử 29/11/2026 |
| [content-strategy](skills/content-strategy) | 05 Marketing | Lên kế hoạch, chủ đề, lịch nội dung | — | Chưa kiểm thử |
| [seo-audit](skills/seo-audit) | 04 SEO | Kiểm tra SEO kỹ thuật, on-page, SEO địa phương | Địa chỉ website | Đã kiểm thử 29/11/2026 |
| [find-skills](skills/find-skills) | Chung | Tìm và cài skill mới từ kho mở skills.sh khi thiếu năng lực | Node.js (lệnh `npx skills`) | Chưa kiểm thử |
| [skill-installer](skills/skill-installer) | Chung | Liệt kê và cài skill cho Codex từ kho OpenAI hoặc repo GitHub | Python 3.10+, mạng; Git khi dùng phương án dự phòng | Bản gốc hệ thống Codex xuất 08/12/2026; đã kiểm tra đóng gói, chưa chạy cài đặt thực tế |
| [ads](skills/ads) | 05 Marketing | Lên kế hoạch, chạy, sửa quảng cáo trả phí Meta/Google; chia ngân sách | — | Chưa kiểm thử |
| [ad-creative](skills/ad-creative) | 05 Marketing | Viết và chấm mẫu quảng cáo Facebook/TikTok/Google, góc tiếp cận mới | — | Chưa kiểm thử |
| [copy-editing](skills/copy-editing) | 05 Marketing | Biên tập, rút gọn, soát lỗi nội dung đã có | — | Chưa kiểm thử |
| [image](skills/image) | 05 Marketing | Ảnh marketing: banner, ảnh bài viết, ảnh mạng xã hội, ảnh OG | — | Chưa kiểm thử |
| [schema](skills/schema) | 04 SEO | Thêm, sửa, kiểm tra schema JSON-LD (LocalBusiness, FAQ...) | Địa chỉ website | Chưa kiểm thử |
| [ai-seo](skills/ai-seo) | 04 SEO | Để website được ChatGPT, Perplexity, Google AI trích dẫn | Địa chỉ website | Chưa kiểm thử |
| [site-architecture](skills/site-architecture) | 04 SEO | Cấu trúc trang, menu, URL, liên kết nội bộ | Địa chỉ website | Chưa kiểm thử |
| [com-capcut](skills/com-capcut) | 08 Edit video | Dựng bản nháp CapCut: bóc lời tiếng Việt (Whisper), phụ đề, video dọc 1080x1920, đưa thẳng vào CapCut qua MCP; kèm bộ cài MCP | Windows, Claude Desktop, CapCut; bộ cài tự cài Python, FFmpeg, Node | Chạy thật 04/12/2026 trên máy Giám đốc; chưa chạy skill-creator |
| [vectcut-api](skills/vectcut-api) | 08 Edit video | Tạo bản nháp CapCut bằng VectCutAPI: video, âm thanh, ảnh, chữ, phụ đề, hiệu ứng, keyframe | MCP CapCut (cài qua com-capcut) | Đã dùng 04/12/2026 |
| [capcut-director](skills/capcut-director) | 08 Edit video | Chuẩn dựng 9:16: cỡ chữ, vùng an toàn, âm thanh nhiều lớp, Timelines CapCut 9.x | — | Chưa kiểm thử |
| [capcut-edit](skills/capcut-edit) | 08 Edit video | Sửa dự án CapCut có sẵn bằng lệnh `capcut`: chữ, tốc độ, âm lượng, animation, cắt short | capcut-cli 0.38 (cài qua com-capcut) | Đã cài 04/12/2026, chưa kiểm thử |
| [com-revit-mcp](skills/com-revit-mcp) | 03 Thiết kế | Dựng, sửa mô hình Revit qua MCP theo COM TEMPLATE; lập và kiểm tra bộ sheet KT | Revit + Revit MCP | Chưa chạy skill-creator |
| [com-congnang](skills/com-congnang) | 03 Thiết kế | Thiết kế, phân tích, kiểm tra mặt bằng công năng nhà ở Việt Nam; tính cầu thang (`stair.py`) | Python 3 (tùy chọn) | v1.0.0 06/12/2026; dựa trên Cẩm nang bản A chờ thẩm định, chưa chạy skill-creator |
| [com-sketchup-mat-bang](skills/com-sketchup-mat-bang) | 03 Thiết kế | Dựng, sửa mô hình SketchUp qua MCP từ mặt bằng (một hay nhiều tầng): tường liền khối, cửa nhôm kính, sàn, cầu thang, nội thất khối bo cong | SketchUp + MCP SketchUp | v2.0.0 08/12/2026; bản 1.0.0 đã kiểm thử skill-creator (19/19 khi có skill, 82% khi không có); tình huống cầu thang mới chưa chạy |
| [com-revit-bo-tro](skills/com-revit-bo-tro) | 03 Thiết kế | Bổ trợ com-revit-mcp: đo ảnh phác, dựng từ CAD, bẫy API Revit, rà lỗi mô hình, bóc khối lượng ra Excel, chỉnh mô hình theo ảnh concept | Revit + Revit MCP + com-revit-mcp | Chưa chạy skill-creator, chưa thử trên mô hình thật |
| [com-dien-nuoc](skills/com-dien-nuoc) | 03 Thiết kế | Bố trí và dựng điện nước nhà ở trong Revit qua MCP: cấp, thoát nước, đèn, ổ cắm, tủ điện, điều hòa; sheet MEP, thống kê, kiểm tra hở ống và va chạm | Revit + Revit MCP + com-revit-mcp | Chưa chạy skill-creator, chưa thử trên mô hình thật; số mặc định là đề xuất, cần kỹ sư duyệt |
| [com-ket-cau](skills/com-ket-cau) | 03 Thiết kế | Dựng kết cấu bê tông cốt thép nhà ở trong Revit qua MCP theo thiết kế được cấp: móng, cột, dầm, sàn, thang, thép; sheet KC, thống kê thép. Không tính nội lực | Revit + Revit MCP + com-revit-mcp | Chưa chạy skill-creator, chưa thử trên mô hình thật; số mặc định là đề xuất, cần kỹ sư duyệt |

`social`, `copywriting`, `content-strategy`, `seo-audit`, `ads`, `ad-creative`, `copy-editing`, `image`, `schema`, `ai-seo`, `site-architecture` lấy nguyên bản từ [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (giấy phép MIT, commit `2bf95ed`, kèm tệp LICENSE). `find-skills` lấy nguyên bản từ [vercel-labs/skills](https://github.com/vercel-labs/skills) (giấy phép MIT). Khi dùng các skill này cho COM, luôn cài kèm **com-brand** để có bối cảnh thương hiệu. `vectcut-api` và `capcut-director` lấy nguyên bản từ [sun-guannan/VectCutAPI](https://github.com/sun-guannan/VectCutAPI) (giấy phép Apache-2.0, commit `32f5c80`); `capcut-edit` từ [renezander030/capcut-cli](https://github.com/renezander030/capcut-cli) (giấy phép MIT, commit `01010f3`); mỗi skill kèm tệp LICENSE. Ba skill này dùng cùng **com-capcut** (bộ cài MCP, bản vá `com_ext.py` và quy trình riêng của COM).

`com-revit-bo-tro` rút chọn và viết lại từ HP-skill-revit-VN của [HuuPhucGL](https://github.com/HuuPhucGL). Chủ kho xác nhận đã được tác giả cho phép đăng. Không bổ sung giấy phép mới cho phần của tác giả gốc.

`com-dien-nuoc` và `com-ket-cau` do COM soạn cho Revit, có tham khảo [andyluu98/vn-autocad-skill](https://github.com/andyluu98/vn-autocad-skill) (giấy phép Apache-2.0); không chép mã nguồn của bộ này.

`skill-installer` được sao chép nguyên bộ từ skill hệ thống đi kèm Codex ngày 08/12/2026, có nguồn tại [openai/skills](https://github.com/openai/skills/tree/main/skills/.system/skill-installer), giữ nguyên `LICENSE.txt` (Apache-2.0). Codex đã có sẵn skill này; bản trong kho phục vụ lưu trữ và chia sẻ. Script cài vào `$CODEX_HOME/skills` (mặc định `~/.codex/skills`). Gói `dist-claude/skill-installer.zip` chỉ rút ngắn mô tả theo quy ước đóng gói của kho; chức năng cài đặt vẫn dành cho Codex.

Tệp cài sẵn cho từng skill nằm trong thư mục [`dist/`](dist): `dist/<tên-skill>.zip`.

## Cài đặt

### ChatGPT

1. Tải tệp zip của skill trong thư mục [`dist/`](dist) (bấm vào tệp → **Download raw file**), hoặc lấy bản sao trên Google Drive `COM DESIGN AI OFFICE/KHO_SKILL_CHUNG`.
2. Trong ChatGPT, mở mục **Skills** rồi tải tệp zip lên. OpenAI hỗ trợ tạo skill bên ngoài ChatGPT rồi tải lên. Skill rời hiện dùng được trên **app ChatGPT cho máy tính**.
3. Nếu chưa thấy nút tải lên: gửi cho ChatGPT đường link thư mục skill trên GitHub và yêu cầu nó tạo skill bằng `@skill-creator` theo **đúng nguyên văn** tệp `SKILL.md` và các tệp đi kèm.
4. Thử: yêu cầu "Dùng skill com-video-edit, chạy bước kiểm tra môi trường" và xem kết quả.

### Codex (CLI, tiện ích IDE, app ChatGPT máy tính)

Chép thư mục skill vào thư mục skill của người dùng, Codex tự nhận skill mới (không thấy thì khởi động lại Codex):

- Windows: `%USERPROFILE%\.agents\skills`
- macOS / Linux: `~/.agents/skills/`

```
git clone https://github.com/NgocLe112/Com-skill-.git
# Windows (PowerShell)
Copy-Item -Recurse Com-skill-\skills\* $HOME\.agents\skills\
# macOS / Linux
mkdir -p ~/.agents/skills && cp -r Com-skill-/skills/* ~/.agents/skills/
```

### Claude

- Claude trong app hoặc web: dùng tệp zip trong [`dist-claude/`](dist-claude), **không dùng `dist/`**. Claude.ai chỉ nhận mô tả skill tối đa 200 ký tự; bản `dist-claude/` giữ nguyên nội dung skill, chỉ thay mô tả bằng bản ngắn tiếng Việt.
- Cài bằng điện thoại: mở tệp zip trong `dist-claude/` trên GitHub → **Download raw file** (lưu vào Tệp). Mở claude.ai bằng trình duyệt điện thoại → Cài đặt → Skills → **+** → Tải skill lên → chọn tệp zip vừa tải.
- Claude Code: chép thư mục skill vào `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills`).

## Kiểm thử skill (skill-creator)

Skill do COM tự viết (`com-*`) được tạo và sửa bằng quy trình **skill-creator**: mỗi skill có thư mục `evals/` gồm các tình huống thử (`prompt.md`, `case.yaml`, `graders/` là các tiêu chí chấm, `files/` là tệp đầu vào) và `trigger-queries.json` (câu hỏi để kiểm tra AI có tự nhận ra lúc cần dùng skill không). Thư mục `evals/` không được đóng gói vào tệp zip.

Chạy lại trên máy có Claude Code (lệnh tính phí theo lượt chạy model), trong thư mục skill: `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold`.

## Quy tắc thêm hoặc sửa skill

1. Skill mới hoặc sửa skill `com-*`: làm qua skill-creator (viết, tạo tình huống thử, chạy so sánh, chấm điểm) trước khi đưa vào kho.
2. Ưu tiên skill có sẵn, mã nguồn mở, giấy phép rõ ràng. Rà mã nguồn trước khi đưa vào; không đưa skill tự gửi dữ liệu ra ngoài hoặc cần API trả phí.
3. Mỗi skill một thư mục trong `skills/`. Tên thư mục trùng `name` trong `SKILL.md`; `description` nói rõ **khi nào** dùng (tối đa 1024 ký tự).
4. Chỉ ghi "Đã kiểm thử" sau khi chạy thật thành công; ghi ngày và kết quả vào `SKILL.md` và sổ SKILL_REGISTRY trên CONTROL CENTER.
5. Đóng gói lại: `python scripts/build.py` (kiểm tra định dạng và tạo lại `dist/*.zip`) và `python scripts/build_claude.py` (tạo `dist-claude/*.zip`; skill mới phải có mô tả ngắn ≤ 200 ký tự trong script này), rồi commit cả thư mục skill và các tệp zip.
6. Skill bên ngoài: giữ nguyên nội dung và giấy phép gốc; điều chỉnh riêng cho COM đặt trong `com-brand` hoặc một skill `com-*` mới.

## COM Buffer (08/12/2026)

[Plugin và mã nguồn](plugins/com-buffer) · [Skill com-buffer](skills/com-buffer) · [Gói plugin](dist-plugins/com-buffer.zip).
Buffer MCP/API chính thức, OAuth, video Drive và CONTROL CENTER. 21 kiểm thử mô phỏng đạt; chưa nghiệm thu OAuth, đăng thật hay Cloud khi HomePC tắt. Giữ Metricool đến khi nghiệm thu. Không chứa khóa API hoặc ID nội bộ.

## SketchUp: hai backend riêng (27/12/2026)

| Mục | Dùng ở đâu | Cài như thế nào |
|---|---|---|
| [LU AI gốc – Trimble](skills/lu-sketchup-trimble) | Claude Cloud + Trimble ID, không bật HomePC | Tải [gói chính chủ LU Studio](https://lustudio.vn/skills/dung-nha-pho-sketchup.skill) và cài connector [Trimble SketchUp](https://claude.com/marketplace/plugins/sketchup); mục trong repo là hướng dẫn, không lưu lại mã LU. |
| [COM SketchUp Nhà – Ruby](skills/com-sketchup-nha-ruby) | SketchUp Desktop HomePC + MCP Ruby đang có | Cài [ChatGPT/Codex ZIP](dist/com-sketchup-nha-ruby.zip), [Claude ZIP](dist-claude/com-sketchup-nha-ruby.zip), ứng dụng kèm com-sketchup-mat-bang và com-congnang. Có helper mái, bảng kiểm tọa độ, scene và bố trí nội thất; chưa nghiệm thu trên SketchUp thực. |

MCP chính hãng Trimble: `https://api.sketchup.com/mcp/v1/sketchup/mcp`. Không thay cầu nối Ruby COM; không gửi credential vào repo. Bản LU gốc do tác giả phân phối. Hai mục là hai cách dùng độc lập, không phải một công cụ dùng được mọi backend.
