#!/usr/bin/env python3
"""
HWK B-Grade System User Manual PPTX Generator - Vietnamese Version
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Color definitions
ADIDAS_GREEN = RGBColor(0x00, 0xAA, 0x55)
DARK_GRAY = RGBColor(0x1F, 0x29, 0x37)
LIGHT_GRAY = RGBColor(0xF3, 0xF4, 0xF6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

def add_title_slide(prs, title, subtitle):
    """Add title slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    background.fill.solid()
    background.fill.fore_color.rgb = DARK_GRAY
    background.line.fill.background()

    logo_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4), Inches(1.5), Inches(2), Inches(1)
    )
    logo_box.fill.solid()
    logo_box.fill.fore_color.rgb = ADIDAS_GREEN
    logo_tf = logo_box.text_frame
    logo_tf.paragraphs[0].text = "HWK"
    logo_tf.paragraphs[0].font.size = Pt(48)
    logo_tf.paragraphs[0].font.bold = True
    logo_tf.paragraphs[0].font.color.rgb = WHITE
    logo_tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(44)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(0.5))
    tf = subtitle_box.text_frame
    tf.paragraphs[0].text = subtitle
    tf.paragraphs[0].font.size = Pt(20)
    tf.paragraphs[0].font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.5))
    tf = footer_box.text_frame
    tf.paragraphs[0].text = "HWK Vietnam - Đối tác sản xuất Adidas | 2026"
    tf.paragraphs[0].font.size = Pt(12)
    tf.paragraphs[0].font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    return slide

def add_section_slide(prs, title, icon=""):
    """Add section divider slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    background.fill.solid()
    background.fill.fore_color.rgb = ADIDAS_GREEN
    background.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    if icon:
        tf.paragraphs[0].text = f"{icon} {title}"
    else:
        tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(48)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    return slide

def add_content_slide(prs, title, content_items, note=""):
    """Add content slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_GRAY
    header.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(28)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE

    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    tf = content_box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(content_items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        if isinstance(item, tuple):
            text, level = item
            p.text = text
            p.level = level
        else:
            p.text = f"• {item}"

        p.font.size = Pt(18)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(8)

    if note:
        note_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(6), Inches(9), Inches(0.8)
        )
        note_box.fill.solid()
        note_box.fill.fore_color.rgb = RGBColor(0xFE, 0xF3, 0xC7)
        note_tf = note_box.text_frame
        note_tf.paragraphs[0].text = f"💡 {note}"
        note_tf.paragraphs[0].font.size = Pt(14)
        note_tf.paragraphs[0].font.color.rgb = RGBColor(0x92, 0x40, 0x0E)

    return slide

def add_table_slide(prs, title, headers, rows):
    """Add table slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_GRAY
    header.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(28)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE

    cols = len(headers)
    table_rows = len(rows) + 1

    table_width = Inches(9)
    table_height = Inches(0.4 * table_rows)
    left = Inches(0.5)
    top = Inches(1.6)

    table = slide.shapes.add_table(table_rows, cols, left, top, table_width, table_height).table

    col_width = table_width / cols
    for i in range(cols):
        table.columns[i].width = int(col_width)

    for i, header_text in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header_text
        cell.fill.solid()
        cell.fill.fore_color.rgb = ADIDAS_GREEN
        para = cell.text_frame.paragraphs[0]
        para.font.bold = True
        para.font.size = Pt(14)
        para.font.color.rgb = WHITE
        para.alignment = PP_ALIGN.CENTER

    for row_idx, row_data in enumerate(rows):
        for col_idx, cell_text in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = str(cell_text)
            para = cell.text_frame.paragraphs[0]
            para.font.size = Pt(12)
            para.font.color.rgb = DARK_GRAY
            if row_idx % 2 == 1:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT_GRAY

    return slide

def create_manual_pptx():
    """Create Vietnamese Manual PPTX"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # 1. Trang bìa
    add_title_slide(prs, "HỆ THỐNG B-GRADE", "Hướng dẫn sử dụng v2.0")

    # 2. Mục lục
    add_content_slide(prs, "Mục lục", [
        "1. Tổng quan hệ thống",
        "2. Đăng nhập",
        "3. Bảng điều khiển",
        "4. Nhập dữ liệu (B-Grade / Production Scan)",
        "5. Báo cáo (Hàng ngày / Chi phí / Đóng gói lại)",
        "6. Phân tích (Pareto / Model / Heatmap)",
        "7. Tạo báo cáo",
        "8. Chức năng quản trị (Quản lý Model)",
        "9. Hỗ trợ đa ngôn ngữ",
        "10. Khắc phục sự cố"
    ])

    # 3. Phần tổng quan hệ thống
    add_section_slide(prs, "Tổng quan hệ thống", "📋")

    add_content_slide(prs, "Tổng quan hệ thống HWK B-Grade", [
        "Hệ thống quản lý lỗi giày B-Grade cho nhà máy HWK Vietnam",
        "Giải pháp quản lý chất lượng cho đối tác sản xuất Adidas",
        "Giám sát KPI thời gian thực và phân tích",
        "Hỗ trợ đa ngôn ngữ: English, Tiếng Việt, Tiếng Hàn"
    ], "Website: https://b-grade-27c8d.web.app")

    add_table_slide(prs, "Các chỉ số chính",
        ["Mục", "Giá trị", "Mô tả"],
        [
            ["KPI mục tiêu", "0.10%", "Tỷ lệ B-Grade mục tiêu"],
            ["Tác động FOB", "40%", "Tỷ lệ tổn thất mỗi đôi B-Grade"],
            ["Tòa nhà", "4", "RG A, RG B, RG C, RG D"],
            ["Chuyền", "88", "22 chuyền mỗi tòa nhà"],
            ["Loại lỗi", "36", "Mã lỗi tiêu chuẩn"]
        ]
    )

    # 4. Phần đăng nhập
    add_section_slide(prs, "Đăng nhập", "🔐")

    add_content_slide(prs, "Cách đăng nhập", [
        "1. Mở URL hệ thống trong trình duyệt web",
        "2. Nhập địa chỉ email (email công ty)",
        "3. Nhập mật khẩu",
        "4. Nhấn nút 'Sign In'",
        "",
        "Chọn ngôn ngữ (góc trên bên phải):",
        ("🇺🇸 EN - Tiếng Anh", 1),
        ("🇻🇳 VI - Tiếng Việt", 1),
        ("🇰🇷 KR - Tiếng Hàn", 1)
    ])

    # 5. Phần bảng điều khiển
    add_section_slide(prs, "Bảng điều khiển", "📊")

    add_content_slide(prs, "Thẻ KPI trên bảng điều khiển", [
        "TODAY'S B-GRADE: Số lượng B-Grade nhập trong ngày",
        "THIS WEEK %: Tỷ lệ B-Grade tuần hiện tại",
        "THIS MONTH %: Tỷ lệ B-Grade tháng + tiến độ đạt được",
        "MTD FOB COST: Chi phí tổn thất FOB từ đầu tháng",
        "",
        "Chỉ báo màu sắc:",
        ("Xanh: ≤0.10% (Tốt)", 1),
        ("Vàng: 0.10~0.15% (Cảnh báo)", 1),
        ("Đỏ: >0.15% (Nghiêm trọng)", 1)
    ], "Bảng điều khiển tự động làm mới mỗi 5 phút")

    # 6. Phần nhập B-Grade
    add_section_slide(prs, "Nhập B-Grade", "✏️")

    add_content_slide(prs, "Cách nhập dữ liệu B-Grade", [
        "Bước 1: Chọn thông tin cơ bản",
        ("Ngày: Ngày xảy ra lỗi", 1),
        ("Tòa nhà: Chọn RG A / B / C / D", 1),
        ("Chuyền: Chọn chuyền (ASC 01-1 ~ 11-2)", 1),
        "",
        "Bước 2: Nhập chi tiết lỗi",
        ("Model, Số lượng, Tên lỗi là bắt buộc (*)", 1),
        ("Nhập giá FOB → Chi phí 40% tự động tính", 1),
        "",
        "Bước 3: Lưu",
        ("+ Add Row: Thêm dòng mới", 1),
        ("Save All Entries: Lưu tất cả", 1)
    ])

    add_table_slide(prs, "Mô tả các trường nhập",
        ["Trường", "Bắt buộc", "Mô tả"],
        [
            ["Model", "✅", "Chọn tên model"],
            ["Quantity", "✅", "Số lượng lỗi"],
            ["Defect Name", "✅", "Chọn từ 36 loại lỗi"],
            ["FOB Price", "✅", "Nhập giá FOB"],
            ["Decision", "-", "CAN NOT REPAIR / CAN REPAIR / REPACKING"],
            ["Issue Part", "-", "Vị trí lỗi (UPPER, BOTTOM, v.v.)"],
            ["PIC", "-", "Bộ phận chịu trách nhiệm"],
            ["Root Cause", "-", "Nguyên nhân lỗi"]
        ]
    )

    # 7. Nhập Production Scan
    add_content_slide(prs, "Nhập Production Scan", [
        "Trang nhập số lượng sản xuất hàng ngày",
        "",
        "Cách nhập:",
        ("1. Ngày: Chọn ngày sản xuất", 1),
        ("2. Tòa nhà: Chọn tòa nhà", 1),
        ("3. Production Scan Qty: Nhập tổng số lượng sản xuất", 1),
        ("4. Save Scan: Lưu", 1),
        "",
        "Công thức tính B-Grade %:",
        ("B-Grade % = (Số lượng B-Grade ÷ Số lượng sản xuất) × 100", 1)
    ], "KPI mục tiêu: ≤ 0.10%")

    # 8. Phần báo cáo
    add_section_slide(prs, "Báo cáo", "📄")

    add_content_slide(prs, "Báo cáo hàng ngày", [
        "Xem và xuất bản ghi nhập B-Grade",
        "",
        "Tùy chọn bộ lọc:",
        ("Từ ngày / Đến ngày: Chọn khoảng thời gian", 1),
        ("Tòa nhà: Chọn tòa nhà", 1),
        ("Model: Tìm kiếm tên model", 1),
        "",
        "Chức năng:",
        ("Sắp xếp: Nhấn tiêu đề cột", 1),
        ("Tải CSV: Xuất định dạng CSV", 1),
        ("Tải Excel: Xuất định dạng XLSX", 1)
    ])

    add_content_slide(prs, "Báo cáo chi phí FOB", [
        "Phân tích chi phí tổn thất FOB hàng tháng",
        "",
        "Công thức tác động chi phí FOB:",
        ("Tác động chi phí = Số lượng B-Grade × Giá FOB × 40%", 1),
        "",
        "Các thành phần:",
        ("Thẻ tóm tắt: Tổng tổn thất năm, Tổng B-Grade, Chi phí trung bình", 1),
        ("Bảng hàng tháng: Số lượng, chi phí, lũy kế theo tháng", 1),
        ("Xu hướng lũy kế: Biểu đồ xu hướng chi phí lũy kế", 1),
        ("Chi phí theo tòa nhà: Biểu đồ so sánh chi phí theo tòa nhà", 1)
    ])

    # 9. Phần phân tích
    add_section_slide(prs, "Phân tích", "📈")

    add_content_slide(prs, "Phân tích Pareto", [
        "Phân tích Pareto loại lỗi (quy tắc 80/20)",
        "",
        "Các thành phần biểu đồ:",
        ("Biểu đồ Pareto lỗi: Số lượng theo loại lỗi + % lũy kế", 1),
        ("Phân tích CTQ: Phân bố theo danh mục CTQ", 1),
        ("  - Durability (Độ bền)", 2),
        ("  - Appearance (Ngoại quan)", 2),
        ("  - COLOR (Màu sắc)", 2),
        ("Phân tích nguyên nhân gốc: Phân bố theo nguyên nhân", 1),
        "",
        "Thông tin chính: Tỷ lệ % top 3 loại lỗi trong tổng số lỗi"
    ])

    add_content_slide(prs, "Heatmap theo chuyền", [
        "Trực quan hóa tỷ lệ B-Grade hàng tuần theo chuyền",
        "",
        "Chú thích màu:",
        ("Xám: Không có dữ liệu", 1),
        ("Xanh: < 0.05% (Tốt)", 1),
        ("Vàng: 0.05% ~ 0.10% (Cảnh báo)", 1),
        ("Đỏ: > 0.10% (Nghiêm trọng)", 1),
        "",
        "Cấu trúc:",
        ("Hàng: Chuyền (ASC 01-1 ~ ASC 11-2)", 1),
        ("Cột: Tuần (W1 ~ W52)", 1)
    ])

    # 10. Phần tạo báo cáo
    add_section_slide(prs, "Tạo báo cáo", "📋")

    add_content_slide(prs, "Tạo báo cáo", [
        "Tự động tạo báo cáo tuần/tháng",
        "",
        "Tùy chọn cấu hình:",
        ("Loại báo cáo: Hàng tuần / Hàng tháng", 1),
        ("Năm: Chọn năm", 1),
        ("Tuần/Tháng: Chọn tuần hoặc tháng", 1),
        ("Ngôn ngữ báo cáo: EN / VI / KR", 1),
        ("Tòa nhà: Chọn tòa nhà mục tiêu", 1),
        "",
        "Xuất:",
        ("Tạo báo cáo → Xem trước → Tải Excel", 1)
    ])

    # 11. Phần chức năng quản trị
    add_section_slide(prs, "Chức năng quản trị", "⚙️")

    add_content_slide(prs, "Quản lý Model", [
        "Quản lý dữ liệu master model",
        "",
        "Chức năng:",
        ("Tìm kiếm: Tìm nhanh theo tên model", 1),
        ("Thêm: Nút + Add Model", 1),
        ("Sửa: Nút Edit", 1),
        ("Vô hiệu hóa: Deactivate (khuyến nghị thay vì xóa)", 1),
        "",
        "Các trường nhập:",
        ("Model Name: Tên model", 1),
        ("Season: Mùa (FW26, SS26, v.v.)", 1),
        ("FOB Price: Giá FOB", 1),
        ("Active: Trạng thái kích hoạt", 1)
    ], "Model bị vô hiệu hóa không thể chọn khi nhập B-Grade")

    # 12. Hỗ trợ đa ngôn ngữ
    add_section_slide(prs, "Hỗ trợ đa ngôn ngữ", "🌐")

    add_table_slide(prs, "Ngôn ngữ khuyến nghị theo vai trò",
        ["Vai trò", "Ngôn ngữ khuyến nghị", "Tần suất sử dụng"],
        [
            ["Nhân viên QC", "🇻🇳 Tiếng Việt", "Hàng chục lần/ngày"],
            ["Giám sát sản xuất", "🇻🇳 Tiếng Việt / 🇺🇸 Tiếng Anh", "2-4 lần/ngày"],
            ["Quản lý chất lượng", "🇺🇸 Tiếng Anh / 🇰🇷 Tiếng Hàn", "Liên tục"],
            ["Giám đốc nhà máy", "🇰🇷 Tiếng Hàn", "1-2 lần/ngày"],
            ["Quản trị hệ thống", "🇺🇸 Tiếng Anh", "1-2 lần/tuần"]
        ]
    )

    # 13. Khắc phục sự cố
    add_section_slide(prs, "Khắc phục sự cố", "🔧")

    add_table_slide(prs, "Các vấn đề thường gặp",
        ["Triệu chứng", "Nguyên nhân", "Giải pháp"],
        [
            ["Đăng nhập thất bại", "Thông tin sai", "Kiểm tra email/mật khẩu"],
            ["Lưu thất bại", "Thiếu trường bắt buộc", "Kiểm tra các trường có dấu *"],
            ["Không có danh sách model", "Model chưa đăng ký", "Thêm trong Quản lý Model"],
            ["Trang chậm", "Vấn đề bộ nhớ đệm", "Làm mới Ctrl+F5"],
            ["Tải Excel thất bại", "Popup bị chặn", "Cho phép popup"]
        ]
    )

    # 14. Kết thúc
    add_title_slide(prs, "Cảm ơn bạn", "Nhóm Chất lượng HWK Vietnam")

    # Lưu
    output_path = "/Users/ksmoon/Downloads/b-grade/hwk-bgrade-system/docs/manual/HWK_BGrade_System_Manual_VI.pptx"
    prs.save(output_path)
    print(f"Tạo file PPTX hoàn tất: {output_path}")
    return output_path

if __name__ == "__main__":
    create_manual_pptx()
