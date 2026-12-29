"""Đóng gói bản riêng cho Claude (claude.ai / app) vào dist-claude/<name>.zip.

Claude.ai chỉ nhận description tối đa 200 ký tự. Script này giữ nguyên toàn bộ
skill trong skills/, chỉ thay dòng description trong SKILL.md của bản zip bằng
mô tả ngắn trong CLAUDE_DESC. Bản gốc (dist/) vẫn dùng cho ChatGPT và Codex.

Chạy: python scripts/build_claude.py
"""
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
OUT = os.path.join(ROOT, "dist-claude")

CLAUDE_DESC = {
    "sketchup-nha-pho": "Dựng và sửa mô hình nhà phố trong SketchUp qua MCP từ hồ sơ CAD/PDF/ảnh; kiểm tra đơn vị, cao độ, tường, sàn, cửa, cầu thang và mặt đứng.",
    "com-sketchup-nha-ruby": "Dựng nhà phố, nhà vườn bằng SketchUp MCP Ruby trên HomePC; công năng, mái Nhật/Thái, nội thất, scene và kiểm tra theo chuẩn COM.",
    "lu-sketchup-trimble": "Cài skill LU AI gốc và kết nối Trimble SketchUp chính hãng trên Claude để tạo file SKP trên cloud; không dùng Ruby cục bộ.",
    "skill-installer": "Liệt kê và cài skill cho Codex từ kho OpenAI hoặc repo GitHub (kể cả repo riêng tư). Dùng khi cần tìm skill có thể cài hoặc cài từ tên, đường dẫn hay URL GitHub.",
    "com-buffer": "Đăng video Facebook Reels, TikTok, YouTube Shorts bằng Buffer; lên lịch, sửa/hủy lịch, chống trùng và ghi kết quả vào CONTROL CENTER. Chỉ dùng bài đã duyệt, giữ Metricool tới nghiệm thu.",
    "com-brand": "Thương hiệu COM Design: tên, SĐT/Zalo, địa chỉ, web, logo, màu, giọng văn, điều không được bịa. Dùng trước khi viết bất kỳ nội dung nào mang tên COM Design.",
    "com-video-edit": "Edit video ngắn cho COM Design bằng FFmpeg: cắt im lặng, phụ đề tiếng Việt, chuẩn âm -14 LUFS, khung dọc 1080x1920, logo. Dùng khi được giao edit, cắt hay làm video TikTok/Reels.",
    "social": "Bài mạng xã hội tự nhiên (Facebook, TikTok, Instagram...): bài đăng, carousel, kịch bản video ngắn, lịch đăng. Dùng khi cần viết hoặc chọn nội dung để đăng.",
    "copywriting": "Viết hoặc viết lại nội dung trang web (trang chủ, landing, bảng giá, dịch vụ), chọn tiêu đề và thông điệp chính. Lời hứa phải có bằng chứng.",
    "content-strategy": "Lên kế hoạch nội dung: chọn chủ đề, cụm chủ đề, lịch nội dung gắn với khách hàng và tìm kiếm; khi bài đăng không ra khách.",
    "seo-audit": "Kiểm tra, chẩn đoán SEO: kỹ thuật, index, on-page, tiêu đề, Core Web Vitals, SEO địa phương; khi traffic giảm hoặc trang không lên top.",
    "find-skills": "Tìm và cài skill mới khi hỏi 'có skill nào cho X', 'tìm skill để làm X' hoặc muốn mở rộng khả năng cho nhân viên AI.",
    "ads": "Lên kế hoạch, chạy, sửa quảng cáo trả phí Google, Meta: có nên chạy, chia ngân sách, vì sao CPA tăng, giữ hay tắt chiến dịch.",
    "ad-creative": "Viết và chấm mẫu quảng cáo Google, Meta, TikTok: tiêu đề, nội dung, biến thể, góc tiếp cận mới khi mẫu cũ hết hiệu quả.",
    "copy-editing": "Biên tập, rút gọn, soát lỗi, làm mới nội dung đã có mà không viết lại từ đầu; quyết định giữ, cắt hay sửa từng câu.",
    "image": "Tạo, sửa, tối ưu ảnh marketing: ảnh bài viết, ảnh mạng xã hội, mockup, banner, ảnh OG; chọn tạo bằng AI, thiết kế hay chụp.",
    "schema": "Thêm, sửa, kiểm tra schema JSON-LD (LocalBusiness, FAQ, review...) cho website; chọn loại schema phù hợp từng trang.",
    "ai-seo": "Để website được ChatGPT, Perplexity, Google AI Overviews trích dẫn và giới thiệu (AEO/GEO); vì sao AI trích đối thủ.",
    "site-architecture": "Lên hoặc sắp xếp lại cấu trúc website: trang cần có, menu, URL, liên kết nội bộ, chuyển nền tảng.",
    "com-capcut": "Dựng bản nháp CapCut cho COM Design: bóc lời tiếng Việt, phụ đề, video dọc 1080x1920, đưa thẳng vào CapCut qua MCP. Dùng khi làm video bằng CapCut hoặc cài/sửa MCP CapCut.",
    "vectcut-api": "Tạo bản nháp CapCut bằng VectCutAPI (HTTP/MCP): thêm video, âm thanh, ảnh, chữ, phụ đề SRT, hiệu ứng, keyframe, chuyển cảnh.",
    "capcut-director": "Chuẩn dựng video CapCut 9:16: cỡ chữ cho điện thoại, vùng an toàn, âm thanh nhiều lớp, cấu trúc Timelines của CapCut 9.x, đóng CapCut trước khi sửa.",
    "capcut-edit": "Sửa dự án CapCut có sẵn bằng lệnh capcut: chữ, thời gian, tốc độ, âm lượng, animation, Ken Burns, cắt video dài thành short, phụ đề karaoke.",
    "com-revit-mcp": "Dựng hoặc sửa mô hình Autodesk Revit qua MCP theo COM TEMPLATE của COM Design. Dùng khi mở dự án mới, vẽ kiến trúc, kết cấu, nội thất, đặt thiết bị hoặc lập, kiểm tra bộ sheet KT.",
    "com-congnang": "Thiết kế, phân tích, kiểm tra mặt bằng công năng nhà ở Việt Nam: phân phòng, zoning, cầu thang, bếp, WC, giếng trời, nhà ống, nhà phố, biệt thự, căn hộ. Tính kích thước thực, không thay thẩm định.",
    "com-sketchup-mat-bang": "Dựng, sửa mô hình SketchUp qua MCP từ mặt bằng COM Design: tường liền khối, cửa nhôm kính, sàn, cầu thang, nhiều tầng, nội thất khối bo cong.",
    "com-revit-bo-tro": "Bổ trợ com-revit-mcp của COM Design: đo ảnh phác, dựng từ CAD, bẫy API Revit, rà lỗi mô hình, bóc khối lượng ra Excel, chỉnh mô hình theo ảnh concept. Dùng kèm, không thay com-revit-mcp.",
    "com-dien-nuoc": "Vẽ điện nước nhà ở trong Revit qua MCP cho COM Design: cấp nước, thoát nước, đèn, ổ cắm, tủ điện, ống luồn dây, điều hòa, sheet MEP, thống kê vật tư và kiểm tra hở ống, va chạm.",
    "com-ket-cau": "Dựng kết cấu bê tông cốt thép nhà ở trong Revit qua MCP cho COM Design: móng, cột, dầm, sàn, thang, cốt thép, sheet KC, thống kê thép và đối chiếu khối lượng.",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    errors = []
    names = sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))
    for name in names:
        desc = CLAUDE_DESC.get(name)
        if not desc:
            errors.append(f"{name}: chưa có mô tả ngắn trong CLAUDE_DESC")
            continue
        if len(desc) > 200:
            errors.append(f"{name}: mô tả ngắn {len(desc)} ký tự (> 200)")
            continue
        folder = os.path.join(SKILLS, name)
        skill_md = open(os.path.join(folder, "SKILL.md"), encoding="utf-8").read()
        safe = desc.replace('"', "'")
        new_md, n = re.subn(r'^description:.*$', f'description: "{safe}"', skill_md, count=1, flags=re.M)
        if n != 1:
            errors.append(f"{name}: không tìm thấy dòng description")
            continue
        zpath = os.path.join(OUT, f"{name}.zip")
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for dirpath, dirnames, filenames in os.walk(folder):
                dirnames[:] = sorted(d for d in dirnames if d != "evals" and not d.startswith("."))
                for fn in sorted(filenames):
                    if fn.startswith("."):
                        continue
                    full = os.path.join(dirpath, fn)
                    arc = os.path.join(name, os.path.relpath(full, folder))
                    info = zipfile.ZipInfo(arc, date_time=(2026, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    if fn == "SKILL.md" and dirpath == folder:
                        z.writestr(info, new_md)
                    else:
                        z.writestr(info, open(full, "rb").read())
        print(f"OK  {name:<20} {len(desc):>3} ký tự  dist-claude/{name}.zip")
    if errors:
        print("\n".join("LỖI " + e for e in errors))
        sys.exit(1)


if __name__ == "__main__":
    main()
