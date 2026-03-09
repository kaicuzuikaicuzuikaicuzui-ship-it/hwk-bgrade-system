#!/usr/bin/env python3
"""
HWK B-Grade System Hướng dẫn sử dụng chi tiết PPTX - Phiên bản Tiếng Việt
Giải thích chi tiết về mục đích, sự cần thiết và phương pháp tính toán của từng tính năng
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Định nghĩa màu sắc
ADIDAS_GREEN = RGBColor(0x00, 0xAA, 0x55)
DARK_GRAY = RGBColor(0x1F, 0x29, 0x37)
LIGHT_GRAY = RGBColor(0xF3, 0xF4, 0xF6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
YELLOW_BG = RGBColor(0xFE, 0xF3, 0xC7)
YELLOW_TEXT = RGBColor(0x92, 0x40, 0x0E)
BLUE_BG = RGBColor(0xDB, 0xEA, 0xFE)
BLUE_TEXT = RGBColor(0x1E, 0x40, 0xAF)

def add_title_slide(prs, title, subtitle, footer=""):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    background.fill.solid()
    background.fill.fore_color.rgb = DARK_GRAY
    background.line.fill.background()

    logo_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4), Inches(1.2), Inches(2), Inches(1))
    logo_box.fill.solid()
    logo_box.fill.fore_color.rgb = ADIDAS_GREEN
    logo_tf = logo_box.text_frame
    logo_tf.paragraphs[0].text = "HWK"
    logo_tf.paragraphs[0].font.size = Pt(48)
    logo_tf.paragraphs[0].font.bold = True
    logo_tf.paragraphs[0].font.color.rgb = WHITE
    logo_tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.8), Inches(9), Inches(1))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(44)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(0.5))
    tf = subtitle_box.text_frame
    tf.paragraphs[0].text = subtitle
    tf.paragraphs[0].font.size = Pt(20)
    tf.paragraphs[0].font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    if footer:
        footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.5))
        tf = footer_box.text_frame
        tf.paragraphs[0].text = footer
        tf.paragraphs[0].font.size = Pt(12)
        tf.paragraphs[0].font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    return slide

def add_section_slide(prs, title, icon=""):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    background.fill.solid()
    background.fill.fore_color.rgb = ADIDAS_GREEN
    background.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    tf.paragraphs[0].text = f"{icon} {title}" if icon else title
    tf.paragraphs[0].font.size = Pt(48)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    return slide

def add_content_slide(prs, title, content_items, tip="", info=""):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.1))
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_GRAY
    header.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(26)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE

    content_top = Inches(1.3)
    content_height = Inches(4.5) if (tip or info) else Inches(5.5)

    content_box = slide.shapes.add_textbox(Inches(0.5), content_top, Inches(9), content_height)
    tf = content_box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(content_items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()

        if isinstance(item, tuple):
            text, level = item
            p.text = "  " * level + text
            p.font.size = Pt(16 if level > 0 else 17)
        else:
            p.text = f"• {item}" if item and not item.startswith(("─", "  ", "→")) else item
            p.font.size = Pt(17)

        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(6)

    box_top = Inches(5.9)

    if tip:
        tip_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), box_top, Inches(9), Inches(0.7))
        tip_box.fill.solid()
        tip_box.fill.fore_color.rgb = YELLOW_BG
        tip_tf = tip_box.text_frame
        tip_tf.paragraphs[0].text = f"💡 MẸO: {tip}"
        tip_tf.paragraphs[0].font.size = Pt(14)
        tip_tf.paragraphs[0].font.color.rgb = YELLOW_TEXT

    if info:
        info_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), box_top, Inches(9), Inches(0.7))
        info_box.fill.solid()
        info_box.fill.fore_color.rgb = BLUE_BG
        info_tf = info_box.text_frame
        info_tf.paragraphs[0].text = f"ℹ️ {info}"
        info_tf.paragraphs[0].font.size = Pt(14)
        info_tf.paragraphs[0].font.color.rgb = BLUE_TEXT

    return slide

def add_table_slide(prs, title, headers, rows, note=""):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.1))
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_GRAY
    header.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(26)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE

    cols = len(headers)
    table_rows = len(rows) + 1
    table_height = min(Inches(0.45 * table_rows), Inches(4.5))

    table = slide.shapes.add_table(table_rows, cols, Inches(0.5), Inches(1.4), Inches(9), table_height).table

    col_width = Inches(9) / cols
    for i in range(cols):
        table.columns[i].width = int(col_width)

    for i, header_text in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header_text
        cell.fill.solid()
        cell.fill.fore_color.rgb = ADIDAS_GREEN
        para = cell.text_frame.paragraphs[0]
        para.font.bold = True
        para.font.size = Pt(13)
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

    if note:
        note_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.2), Inches(9), Inches(0.5))
        tf = note_box.text_frame
        tf.paragraphs[0].text = note
        tf.paragraphs[0].font.size = Pt(12)
        tf.paragraphs[0].font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    return slide

def add_formula_slide(prs, title, formula, explanation, example):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.1))
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_GRAY
    header.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(26)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE

    formula_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1), Inches(1.5), Inches(8), Inches(1))
    formula_box.fill.solid()
    formula_box.fill.fore_color.rgb = RGBColor(0xF0, 0xFD, 0xF4)
    formula_tf = formula_box.text_frame
    formula_tf.paragraphs[0].text = formula
    formula_tf.paragraphs[0].font.size = Pt(24)
    formula_tf.paragraphs[0].font.bold = True
    formula_tf.paragraphs[0].font.color.rgb = ADIDAS_GREEN
    formula_tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    exp_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.8), Inches(9), Inches(1.5))
    tf = exp_box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(explanation):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {line}"
        p.font.size = Pt(16)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(6)

    example_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(4.5), Inches(9), Inches(2))
    example_box.fill.solid()
    example_box.fill.fore_color.rgb = BLUE_BG
    example_tf = example_box.text_frame
    example_tf.word_wrap = True
    example_tf.paragraphs[0].text = "📊 Ví dụ thực tế"
    example_tf.paragraphs[0].font.size = Pt(16)
    example_tf.paragraphs[0].font.bold = True
    example_tf.paragraphs[0].font.color.rgb = BLUE_TEXT

    for line in example:
        p = example_tf.add_paragraph()
        p.text = line
        p.font.size = Pt(14)
        p.font.color.rgb = BLUE_TEXT

    return slide

def create_detailed_manual():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # ========== Trang bìa ==========
    add_title_slide(prs,
        "HỆ THỐNG B-GRADE",
        "Hướng dẫn sử dụng chi tiết v2.0",
        "HWK Vietnam - Đối tác sản xuất Adidas | 2026")

    # ========== Mục lục ==========
    add_content_slide(prs, "Mục lục", [
        "1. Tổng quan hệ thống & Khái niệm chính",
        "2. Đăng nhập & Cài đặt ngôn ngữ",
        "3. Bảng điều khiển - Giám sát KPI",
        "4. Nhập B-Grade - Đăng ký dữ liệu lỗi",
        "5. Production Scan - Nhập số lượng sản xuất (★ Quan trọng)",
        "6. Daily Report - Xem tình trạng hàng ngày",
        "7. FOB Cost Report - Phân tích chi phí",
        "8. Pareto Analysis - Phân tích loại lỗi",
        "9. Line Heatmap - Hiệu suất chuyền",
        "10. Report Generator - Tạo báo cáo",
        "11. Model Management - Quản lý model"
    ])

    # ========== 1. Tổng quan hệ thống ==========
    add_section_slide(prs, "Tổng quan hệ thống", "📋")

    add_content_slide(prs, "Tại sao cần hệ thống này?", [
        "Vấn đề hiện tại:",
        ("Ghi chép B-Grade thủ công → Mất dữ liệu, không thể phân tích", 1),
        ("Khó xác định nguyên nhân lỗi → Vấn đề lặp lại", 1),
        ("Không thể theo dõi chi phí tổn thất FOB → Khó báo cáo", 1),
        "",
        "Giải pháp:",
        ("Nhập và theo dõi dữ liệu lỗi thời gian thực", 1),
        ("Tính toán KPI tự động (Mục tiêu: 0.10% trở xuống)", 1),
        ("Phân tích Pareto theo loại lỗi → Ưu tiên cải tiến", 1),
        ("Tính toán chi phí FOB tự động → Báo cáo tự động", 1)
    ])

    add_table_slide(prs, "Các chỉ số chính",
        ["Mục", "Giá trị", "Ý nghĩa"],
        [
            ["KPI mục tiêu", "≤ 0.10%", "Tỷ lệ B-Grade phải ≤ 0.10% để đạt mục tiêu"],
            ["Tác động FOB", "40%", "Mất 40% giá FOB cho mỗi đôi B-Grade"],
            ["Tòa nhà", "4", "RG A, RG B, RG C, RG D"],
            ["Chuyền/Tòa nhà", "22", "22 chuyền sản xuất mỗi tòa nhà"],
            ["Loại lỗi", "36", "36 mã lỗi tiêu chuẩn"]
        ],
        "Ví dụ: Giày FOB $50 thành B-Grade → Tổn thất $20 ($50 × 40%)"
    )

    add_content_slide(prs, "Tiêu chuẩn màu KPI", [
        "Tiêu chuẩn màu sử dụng trong Bảng điều khiển và Báo cáo:",
        "",
        "🟢 Xanh lá (Tốt)",
        ("Tỷ lệ B-Grade ≤ 0.10%", 1),
        ("Đạt mục tiêu", 1),
        "",
        "🟡 Vàng (Cảnh báo)",
        ("Tỷ lệ B-Grade 0.10% ~ 0.15%", 1),
        ("Cần chú ý, khuyến nghị cải tiến", 1),
        "",
        "🔴 Đỏ (Nghiêm trọng)",
        ("Tỷ lệ B-Grade > 0.15%", 1),
        ("Cần hành động cải tiến ngay", 1)
    ])

    # ========== 2. Đăng nhập ==========
    add_section_slide(prs, "Đăng nhập", "🔐")

    add_content_slide(prs, "Cách đăng nhập", [
        "1. Truy cập hệ thống qua trình duyệt web",
        ("URL: https://b-grade-27c8d.web.app", 1),
        "",
        "2. Nhập thông tin đăng nhập",
        ("Email: Địa chỉ email công ty", 1),
        ("Password: Mật khẩu của bạn", 1),
        "",
        "3. Nhấn nút 'Sign In'",
        "",
        "4. Chọn ngôn ngữ (góc trên bên phải)",
        ("🇺🇸 EN - Tiếng Anh", 1),
        ("🇻🇳 VI - Tiếng Việt", 1),
        ("🇰🇷 KR - Tiếng Hàn", 1)
    ], tip="Nếu đăng nhập thất bại, hãy kiểm tra lại email và mật khẩu")

    # ========== 3. Bảng điều khiển ==========
    add_section_slide(prs, "Bảng điều khiển", "📊")

    add_content_slide(prs, "Bảng điều khiển là gì?", [
        "Bảng điều khiển hiển thị tình trạng B-Grade của nhà máy một cách tổng quan.",
        "",
        "Tại sao cần?",
        ("Kiểm tra nhanh tình trạng nhà máy mỗi sáng", 1),
        ("Xem ngay tình trạng hiện tại so với mục tiêu", 1),
        ("Cảnh báo màu đỏ khi có vấn đề", 1),
        "",
        "Ai sử dụng?",
        ("Giám đốc nhà máy: Tình trạng tổng quan (1-2 lần/ngày)", 1),
        ("Quản lý chất lượng: Phân tích chi tiết (liên tục)", 1),
        ("Giám sát sản xuất: Kiểm tra tòa nhà (thường xuyên)", 1)
    ], info="Bảng điều khiển tự động làm mới mỗi 5 phút")

    add_content_slide(prs, "Giải thích các thẻ KPI", [
        "TODAY'S B-GRADE",
        ("Tổng số lượng B-Grade nhập trong ngày", 1),
        ("Ví dụ: 45 đôi → 45 đôi lỗi hôm nay", 1),
        "",
        "THIS WEEK %",
        ("Tỷ lệ B-Grade tuần hiện tại", 1),
        ("Ví dụ: 0.08% → Đang trên đà đạt mục tiêu tuần này", 1),
        "",
        "THIS MONTH %",
        ("Tỷ lệ B-Grade tháng + tiến độ đạt mục tiêu", 1),
        ("Ví dụ: 0.12% (120%) → 120% mục tiêu, vượt quá", 1),
        "",
        "MTD FOB COST",
        ("Chi phí tổn thất FOB từ đầu tháng", 1),
        ("Ví dụ: $12,500 → Số tiền tổn thất tháng này", 1)
    ])

    # ========== 4. Nhập B-Grade ==========
    add_section_slide(prs, "Nhập B-Grade", "✏️")

    add_content_slide(prs, "Nhập B-Grade là gì?", [
        "Trang ghi lại thông tin chi tiết khi có lỗi (B-Grade) xảy ra.",
        "",
        "Tại sao cần?",
        ("Theo dõi lỗi phát sinh theo thời gian thực", 1),
        ("Xác định chuyền nào, model nào, loại lỗi nào xảy ra", 1),
        ("Ưu tiên cải tiến dựa trên dữ liệu", 1),
        "",
        "Ai nhập dữ liệu?",
        ("Nhân viên QC: Nhập ngay khi phát hiện lỗi", 1),
        ("Tần suất: Hàng chục lần/ngày (mỗi khi có lỗi)", 1),
        "",
        "Khi nào nhập?",
        ("Nhập ngay khi phát hiện lỗi (thời gian thực)", 1),
        ("Hoàn thành tất cả trước khi hết ca", 1)
    ])

    add_content_slide(prs, "Cách nhập B-Grade (Bước 1)", [
        "Chọn thông tin cơ bản:",
        "",
        "1. Date (Ngày)",
        ("Chọn ngày lỗi xảy ra", 1),
        ("Mặc định: Ngày hôm nay", 1),
        "",
        "2. Building (Tòa nhà)",
        ("Chọn từ RG A / RG B / RG C / RG D", 1),
        "",
        "3. Line (Chuyền)",
        ("Chọn chuyền từ ASC 01-1 ~ ASC 11-2", 1),
        ("Tổng: 22 chuyền × 4 tòa nhà = 88 chuyền", 1)
    ])

    add_table_slide(prs, "Chi tiết các trường nhập B-Grade",
        ["Trường", "Bắt buộc", "Mô tả", "Ví dụ"],
        [
            ["Model", "✅", "Tên model bị lỗi", "ADIDAS ULTRABOOST"],
            ["Quantity", "✅", "Số lượng lỗi (đôi)", "3"],
            ["Defect Name", "✅", "Loại lỗi (chọn từ 36)", "BROKEN STITCHING"],
            ["FOB Price", "✅", "Giá FOB của model", "45.00"],
            ["Decision", "-", "Quyết định xử lý", "CAN NOT REPAIR"],
            ["Issue Part", "-", "Vị trí lỗi", "UPPER"],
            ["PIC", "-", "Bộ phận chịu trách nhiệm", "STITCHING"],
            ["Root Cause", "-", "Nguyên nhân lỗi", "MACHINE ERROR"]
        ]
    )

    add_content_slide(prs, "Các loại lỗi", [
        "Sử dụng 36 mã lỗi tiêu chuẩn.",
        "",
        "Phân loại CTQ:",
        "",
        "Durability (Độ bền) - 9 loại",
        ("BROKEN STITCHING, POOR CEMENTING, DELAMINATION, v.v.", 1),
        "",
        "Appearance (Ngoại quan) - 26 loại",
        ("DIRTY, WRINKLE, CROOKED TOE, OVER CEMENT, v.v.", 1),
        "",
        "COLOR (Màu sắc) - 1 loại",
        ("DIFFERENT COLORS", 1)
    ], tip="Lỗi phổ biến nhất: BROKEN STITCHING, POOR STITCHING, DIRTY")

    # ========== 5. Production Scan ★ ==========
    add_section_slide(prs, "Production Scan ★", "📦")

    add_content_slide(prs, "Tại sao Production Scan quan trọng?", [
        "★ Trang này CẦN THIẾT để tính B-Grade %!",
        "",
        "Hai dữ liệu cần thiết để tính B-Grade %:",
        "",
        "① Số lượng B-Grade (từ B-Grade Entry)",
        ("Ví dụ: 50 đôi B-Grade hôm nay", 1),
        "",
        "② Số lượng sản xuất (từ Production Scan) ★",
        ("Ví dụ: 50,000 đôi sản xuất hôm nay", 1),
        "",
        "→ B-Grade % = 50 ÷ 50,000 × 100 = 0.10%",
        "",
        "⚠️ Không có Production Scan:",
        ("'50 đôi B-Grade hôm nay' → Không thể biết tốt hay xấu!", 1)
    ])

    add_formula_slide(prs, "Công thức tính tỷ lệ B-Grade",
        "B-Grade % = (Số lượng B-Grade ÷ Số lượng sản xuất) × 100",
        [
            "Số lượng B-Grade: Tổng số lỗi từ B-Grade Entry",
            "Số lượng sản xuất: Tổng sản xuất từ Production Scan",
            "Kết quả ≤ 0.10% = Đạt mục tiêu (Xanh)",
            "Kết quả > 0.15% = Trạng thái nghiêm trọng (Đỏ)"
        ],
        [
            "Tình trạng hàng ngày Building RG A:",
            "• Số lượng sản xuất: 12,500 đôi",
            "• Số lượng B-Grade: 10 đôi",
            "• B-Grade % = 10 ÷ 12,500 × 100 = 0.08% ✅ Đạt mục tiêu"
        ]
    )

    add_content_slide(prs, "Cách nhập Production Scan", [
        "1. Chọn Date (Ngày)",
        ("Ngày sản xuất (Mặc định: Hôm nay)", 1),
        "",
        "2. Chọn Building (Tòa nhà)",
        ("Chọn từ RG A / RG B / RG C / RG D", 1),
        "",
        "3. Nhập Production Scan Qty",
        ("Tổng số lượng sản xuất của tòa nhà đó", 1),
        ("Ví dụ: 12500 (chỉ số, không dấu phẩy)", 1),
        "",
        "4. Nhấn nút Save Scan",
        "",
        "⏰ Khi nào nhập:",
        ("Hàng ngày, trước khi hết ca, sau khi sản xuất xong", 1),
        ("Mỗi ngày một lần cho mỗi tòa nhà", 1)
    ], tip="Không nhập Production Scan, KPI trên Dashboard sẽ không tính được!")

    add_table_slide(prs, "So sánh Production Scan và B-Grade Entry",
        ["Hạng mục", "Production Scan", "B-Grade Entry"],
        [
            ["Mục đích", "Ghi số lượng sản xuất", "Ghi chi tiết lỗi"],
            ["Ai nhập", "Giám sát sản xuất", "Nhân viên QC"],
            ["Tần suất", "1 lần/ngày (mỗi tòa nhà)", "Mỗi khi có lỗi"],
            ["Bắt buộc", "★ Cần thiết (cho KPI)", "★ Cần thiết (cho theo dõi)"],
            ["Dữ liệu", "Ngày, Tòa nhà, Số lượng", "Chuyền, Model, Loại lỗi, v.v."]
        ],
        "Cả hai dữ liệu đều phải được nhập để tính B-Grade % chính xác"
    )

    # ========== 6. Daily Report ==========
    add_section_slide(prs, "Daily Report", "📄")

    add_content_slide(prs, "Daily Report là gì?", [
        "Trang xem và xuất dữ liệu B-Grade đã nhập.",
        "",
        "Tại sao cần?",
        ("Kiểm tra tình trạng lỗi theo khoảng thời gian/tòa nhà/model", 1),
        ("Xuất dữ liệu ra Excel/CSV để phân tích thêm", 1),
        ("Chuẩn bị tài liệu báo cáo cho ban lãnh đạo", 1),
        "",
        "Chức năng chính:",
        ("Lọc: Lọc theo ngày, tòa nhà, model", 1),
        ("Sắp xếp: Nhấn tiêu đề cột để sắp xếp", 1),
        ("Xuất: Tải về CSV hoặc Excel", 1),
        "",
        "Ví dụ sử dụng:",
        ("'Tình trạng lỗi ULTRABOOST của RG A tuần trước?' → Áp dụng bộ lọc", 1)
    ])

    # ========== 7. FOB Cost Report ==========
    add_section_slide(prs, "FOB Cost Report", "💰")

    add_content_slide(prs, "FOB Cost Report là gì?", [
        "Trang phân tích tổn thất chi phí do B-Grade.",
        "",
        "Tại sao cần?",
        ("Hiểu lỗi dưới dạng 'tiền' tổn thất", 1),
        ("Giải thích nhu cầu cải tiến chất lượng bằng số liệu", 1),
        ("Phân tích xu hướng tổn thất theo tháng/tòa nhà", 1),
        "",
        "Công thức FOB Cost Impact:",
        ("Tổn thất = Số lượng B-Grade × Giá FOB × 40%", 1),
        "",
        "Tại sao 40%?",
        ("B-Grade không thể bán giá gốc, bán giảm 40%", 1),
        ("Do đó, 40% FOB là tổn thất thực tế", 1)
    ])

    add_formula_slide(prs, "Tính toán FOB Cost Impact",
        "Tổn thất chi phí = Số lượng B-Grade × Giá FOB × 40%",
        [
            "Số lượng B-Grade: Số đôi lỗi",
            "Giá FOB: Đơn giá FOB của model",
            "40%: Tỷ lệ tổn thất B-Grade (chính sách công ty)"
        ],
        [
            "Ví dụ: Model ULTRABOOST",
            "• Số lượng B-Grade: 100 đôi",
            "• Giá FOB: $50",
            "• Tổn thất = 100 × $50 × 40% = $2,000"
        ]
    )

    add_content_slide(prs, "Các thành phần FOB Cost Report", [
        "1. Thẻ tóm tắt",
        ("Tổng tổn thất năm, Tổng số B-Grade, Chi phí trung bình", 1),
        "",
        "2. Bảng theo tháng",
        ("Số lượng B-Grade, chi phí, lũy kế theo tháng", 1),
        "",
        "3. Biểu đồ xu hướng lũy kế",
        ("Xu hướng tổn thất lũy kế theo tháng (Biểu đồ đường)", 1),
        "",
        "4. Biểu đồ chi phí theo tòa nhà",
        ("So sánh chi phí theo tòa nhà (Biểu đồ cột)", 1),
        ("Xác định tòa nhà nào có tổn thất cao nhất", 1)
    ])

    # ========== 8. Pareto Analysis ==========
    add_section_slide(prs, "Pareto Analysis", "📈")

    add_content_slide(prs, "Pareto Analysis là gì?", [
        "Trang phân tích tần suất lỗi theo loại.",
        "",
        "Nguyên tắc Pareto (Quy tắc 80/20):",
        ("80% lỗi đến từ 20% loại lỗi hàng đầu", 1),
        ("→ Tập trung cải tiến vài loại lỗi để đạt hiệu quả tối đa!", 1),
        "",
        "Tại sao cần?",
        ("Trả lời 'Nên sửa lỗi nào trước?'", 1),
        ("Ưu tiên với nguồn lực hạn chế để đạt hiệu quả tối đa", 1),
        "",
        "Ví dụ:",
        ("Top 3 lỗi chiếm 60% tổng số", 1),
        ("→ Sửa 3 lỗi này có thể giảm 60% lỗi!", 1)
    ])

    add_content_slide(prs, "Cách đọc biểu đồ Pareto", [
        "Biểu đồ cột (Trục Y trái):",
        ("Số lượng theo loại lỗi", 1),
        ("Cột cao hơn = Lỗi xảy ra nhiều hơn", 1),
        "",
        "Biểu đồ đường (Trục Y phải):",
        ("Phần trăm lũy kế (%)", 1),
        ("Loại lỗi đến đường 80% là mục tiêu cải tiến chính", 1),
        "",
        "CTQ Breakdown:",
        ("Tỷ lệ Durability / Appearance / COLOR", 1),
        "",
        "Ứng dụng thực tế:",
        ("'BROKEN STITCHING chiếm 35% tháng này → Cần kiểm tra quy trình may'", 1)
    ])

    # ========== 9. Line Heatmap ==========
    add_section_slide(prs, "Line Heatmap", "🗺️")

    add_content_slide(prs, "Line Heatmap là gì?", [
        "Trang trực quan hóa tỷ lệ B-Grade hàng tuần theo chuyền bằng màu sắc.",
        "",
        "Tại sao cần?",
        ("Xác định ngay chuyền nào trong 88 chuyền có vấn đề", 1),
        ("Theo dõi hiệu suất chuyền theo thời gian", 1),
        ("Phát hiện mẫu vấn đề kéo dài ở chuyền cụ thể", 1),
        "",
        "Cấu trúc:",
        ("Hàng: Chuyền (ASC 01-1 ~ ASC 11-2)", 1),
        ("Cột: Tuần (W1 ~ W52)", 1),
        ("Màu ô: Dựa trên tỷ lệ B-Grade", 1)
    ])

    add_content_slide(prs, "Giải thích màu Heatmap", [
        "⬜ Xám: Không có dữ liệu",
        ("Không có sản xuất hoặc ghi nhận B-Grade tuần đó", 1),
        "",
        "🟩 Xanh lá: Tốt (< 0.05%)",
        ("Tốt hơn nhiều so với mục tiêu", 1),
        "",
        "🟨 Vàng: Cảnh báo (0.05% ~ 0.10%)",
        ("Gần mục tiêu, cần chú ý", 1),
        "",
        "🟥 Đỏ: Nghiêm trọng (> 0.10%)",
        ("Vượt mục tiêu, cần cải tiến", 1),
        "",
        "Ví dụ sử dụng:",
        ("'Chuyền ASC 05-2 đỏ 3 tuần liên tiếp → Tập trung kiểm tra chuyền đó'", 1)
    ])

    # ========== 10. Report Generator ==========
    add_section_slide(prs, "Report Generator", "📋")

    add_content_slide(prs, "Report Generator là gì?", [
        "Trang tự động tạo báo cáo tuần/tháng.",
        "",
        "Tại sao cần?",
        ("Giảm thời gian chuẩn bị báo cáo định kỳ", 1),
        ("Tự động tạo báo cáo theo định dạng nhất quán", 1),
        ("Tải về Excel để chỉnh sửa thêm", 1),
        "",
        "Loại báo cáo:",
        ("Weekly Report: Báo cáo tổng kết tuần", 1),
        ("Monthly Report: Báo cáo tổng kết tháng", 1),
        "",
        "Bao gồm:",
        ("Tình trạng B-Grade theo kỳ, So sánh tòa nhà, Top loại lỗi", 1)
    ])

    add_content_slide(prs, "Cách sử dụng Report Generator", [
        "1. Chọn Report Type",
        ("Weekly hoặc Monthly", 1),
        "",
        "2. Chọn Year",
        ("Năm báo cáo", 1),
        "",
        "3. Chọn Week/Month",
        ("Weekly: Chọn tuần (W1~W52)", 1),
        ("Monthly: Chọn tháng (Tháng 1~12)", 1),
        "",
        "4. Chọn Report Language",
        ("EN (Tiếng Anh) / VI (Tiếng Việt) / KR (Tiếng Hàn)", 1),
        "",
        "5. Chọn Buildings",
        ("Tòa nhà mục tiêu phân tích (chọn nhiều)", 1),
        "",
        "6. Generate Report → Xem trước → Tải Excel"
    ])

    # ========== 11. Model Management ==========
    add_section_slide(prs, "Model Management", "⚙️")

    add_content_slide(prs, "Model Management là gì?", [
        "Trang quản lý thông tin model sử dụng trong hệ thống.",
        "",
        "Tại sao cần?",
        ("Model mới phải được đăng ký trước khi sản xuất", 1),
        ("Quản lý giá FOB theo model → Tính chi phí chính xác", 1),
        ("Vô hiệu hóa model ngừng sản xuất → Tránh nhầm lẫn", 1),
        "",
        "Các trường quản lý:",
        ("Model Name: Tên model", 1),
        ("Season: Mùa (FW26, SS26, v.v.)", 1),
        ("FOB Price: Giá FOB", 1),
        ("Active: Trạng thái kích hoạt", 1)
    ], tip="Model bị vô hiệu hóa sẽ không hiển thị trong danh sách B-Grade Entry")

    add_content_slide(prs, "Chức năng Model Management", [
        "Tìm kiếm",
        ("Tìm nhanh theo tên model", 1),
        "",
        "Thêm (+ Add Model)",
        ("Đăng ký model mới", 1),
        ("Nhập Model Name, Season, FOB Price, Active", 1),
        "",
        "Sửa (Edit)",
        ("Chỉnh sửa thông tin model hiện có", 1),
        ("Thay đổi giá FOB, v.v.", 1),
        "",
        "Vô hiệu hóa (Deactivate)",
        ("Khuyến nghị thay vì xóa", 1),
        ("Giữ dữ liệu lịch sử, loại khỏi danh sách nhập", 1)
    ])

    # ========== Hướng dẫn theo vai trò ==========
    add_section_slide(prs, "Hướng dẫn theo vai trò", "👥")

    add_table_slide(prs, "Tính năng chính theo vai trò",
        ["Vai trò", "Tính năng chính", "Tần suất", "Ngôn ngữ khuyến nghị"],
        [
            ["Nhân viên QC", "B-Grade Entry", "Hàng chục/ngày", "🇻🇳 Tiếng Việt"],
            ["Giám sát sản xuất", "Production Scan, Dashboard", "2-4/ngày", "🇻🇳 Tiếng Việt"],
            ["Quản lý chất lượng", "Dashboard, Reports, Analytics", "Liên tục", "🇺🇸 Tiếng Anh"],
            ["Giám đốc nhà máy", "Dashboard, Cost Report", "1-2/ngày", "🇰🇷 Tiếng Hàn"],
            ["Quản trị hệ thống", "Model Management", "1-2/tuần", "🇺🇸 Tiếng Anh"]
        ]
    )

    # ========== Khắc phục sự cố ==========
    add_section_slide(prs, "Khắc phục sự cố", "🔧")

    add_table_slide(prs, "Vấn đề thường gặp và giải pháp",
        ["Triệu chứng", "Nguyên nhân", "Giải pháp"],
        [
            ["Đăng nhập thất bại", "Email/mật khẩu sai", "Kiểm tra thông tin, liên hệ admin"],
            ["Lưu thất bại", "Thiếu trường bắt buộc", "Điền tất cả trường có dấu *"],
            ["Danh sách model trống", "Model chưa đăng ký", "Thêm trong Model Management"],
            ["KPI không hiển thị", "Chưa nhập Production Scan", "Nhập số lượng sản xuất ngày"],
            ["Trang chậm", "Bộ nhớ đệm trình duyệt", "Làm mới với Ctrl+F5"],
            ["Tải Excel thất bại", "Popup bị chặn", "Cho phép popup trong cài đặt"]
        ]
    )

    add_content_slide(prs, "Câu hỏi thường gặp (FAQ)", [
        "H: Nếu không nhập Production Scan?",
        ("Đ: B-Grade % không thể tính, KPI Dashboard sẽ không hiển thị.", 1),
        "",
        "H: Có thể nhập dữ liệu hôm qua vào hôm nay không?",
        ("Đ: Có, chọn ngày hôm qua trong trường Date.", 1),
        "",
        "H: Làm sao sửa dữ liệu nhập sai?",
        ("Đ: Tìm dữ liệu trong Daily Report và chỉnh sửa.", 1),
        "",
        "H: Model mới không có trong danh sách?",
        ("Đ: Đăng ký model mới trong Model Management trước.", 1)
    ])

    # ========== Kết thúc ==========
    add_title_slide(prs,
        "Cảm ơn bạn",
        "Nhóm Chất lượng HWK Vietnam",
        "Liên hệ: Bộ phận Quản lý Chất lượng | Phiên bản: 2.0 | Tháng 3, 2026")

    # Lưu
    output_path = "/Users/ksmoon/Downloads/b-grade/hwk-bgrade-system/docs/manual/HWK_BGrade_Manual_Detailed_VI.pptx"
    prs.save(output_path)
    print(f"Tạo PPTX hướng dẫn chi tiết hoàn tất: {output_path}")
    return output_path

if __name__ == "__main__":
    create_detailed_manual()
