#!/usr/bin/env python3
"""
HWK B-Grade System User Manual PPTX Generator - English Version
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
    tf.paragraphs[0].text = "HWK Vietnam - Adidas Manufacturing Partner | 2026"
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
    """Create English Manual PPTX"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # 1. Cover
    add_title_slide(prs, "B-GRADE SYSTEM", "User Manual v2.0")

    # 2. Table of Contents
    add_content_slide(prs, "Table of Contents", [
        "1. System Overview",
        "2. Login",
        "3. Dashboard",
        "4. Data Entry (B-Grade / Production Scan)",
        "5. Reports (Daily / Cost / Repacking)",
        "6. Analytics (Pareto / Model / Heatmap)",
        "7. Report Generator",
        "8. Admin Functions (Model Management)",
        "9. Multi-language Support",
        "10. Troubleshooting"
    ])

    # 3. System Overview Section
    add_section_slide(prs, "System Overview", "📋")

    add_content_slide(prs, "HWK B-Grade System Overview", [
        "B-Grade shoe defect management system for HWK Vietnam factory",
        "Quality management solution for Adidas manufacturing partner",
        "Real-time KPI monitoring and analytics",
        "Multi-language support: English, Tiếng Việt, Korean"
    ], "Website: https://b-grade-27c8d.web.app")

    add_table_slide(prs, "Key Metrics",
        ["Item", "Value", "Description"],
        [
            ["Target KPI", "0.10%", "B-Grade Rate Target"],
            ["FOB Impact", "40%", "Loss ratio per B-Grade pair"],
            ["Buildings", "4", "RG A, RG B, RG C, RG D"],
            ["Lines", "88", "22 lines per building"],
            ["Defect Types", "36", "Standard defect codes"]
        ]
    )

    # 4. Login Section
    add_section_slide(prs, "Login", "🔐")

    add_content_slide(prs, "How to Login", [
        "1. Open the system URL in your web browser",
        "2. Enter your email address (company email)",
        "3. Enter your password",
        "4. Click 'Sign In' button",
        "",
        "Language Selection (top right):",
        ("🇺🇸 EN - English", 1),
        ("🇻🇳 VI - Tiếng Việt", 1),
        ("🇰🇷 KR - Korean", 1)
    ])

    # 5. Dashboard Section
    add_section_slide(prs, "Dashboard", "📊")

    add_content_slide(prs, "Dashboard KPI Cards", [
        "TODAY'S B-GRADE: B-Grade quantity entered today",
        "THIS WEEK %: B-Grade rate for current week",
        "THIS MONTH %: B-Grade rate for current month + achievement",
        "MTD FOB COST: Month-to-date FOB loss cost",
        "",
        "Color Indicators:",
        ("Green: ≤0.10% (Good)", 1),
        ("Yellow: 0.10~0.15% (Warning)", 1),
        ("Red: >0.15% (Critical)", 1)
    ], "Dashboard auto-refreshes every 5 minutes")

    # 6. B-Grade Entry Section
    add_section_slide(prs, "B-Grade Entry", "✏️")

    add_content_slide(prs, "How to Enter B-Grade Data", [
        "Step 1: Select Basic Information",
        ("Date: Date of defect occurrence", 1),
        ("Building: Select RG A / B / C / D", 1),
        ("Line: Select line (ASC 01-1 ~ 11-2)", 1),
        "",
        "Step 2: Enter Defect Details",
        ("Model, Quantity, Defect Name required (*)", 1),
        ("Enter FOB Price → 40% Cost auto-calculated", 1),
        "",
        "Step 3: Save",
        ("+ Add Row: Add more entries", 1),
        ("Save All Entries: Save all at once", 1)
    ])

    add_table_slide(prs, "Input Field Description",
        ["Field", "Required", "Description"],
        [
            ["Model", "✅", "Select model name"],
            ["Quantity", "✅", "Defect quantity"],
            ["Defect Name", "✅", "Select from 36 defect types"],
            ["FOB Price", "✅", "Enter FOB price"],
            ["Decision", "-", "CAN NOT REPAIR / CAN REPAIR / REPACKING"],
            ["Issue Part", "-", "Defect location (UPPER, BOTTOM, etc.)"],
            ["PIC", "-", "Responsible department"],
            ["Root Cause", "-", "Defect cause"]
        ]
    )

    # 7. Production Scan Entry
    add_content_slide(prs, "Production Scan Entry", [
        "Page for entering daily production quantity",
        "",
        "How to Enter:",
        ("1. Date: Select production date", 1),
        ("2. Building: Select building", 1),
        ("3. Production Scan Qty: Enter total production quantity", 1),
        ("4. Save Scan: Save", 1),
        "",
        "B-Grade % Calculation Formula:",
        ("B-Grade % = (B-Grade Qty ÷ Production Qty) × 100", 1)
    ], "Target KPI: ≤ 0.10%")

    # 8. Reports Section
    add_section_slide(prs, "Reports", "📄")

    add_content_slide(prs, "Daily Report", [
        "View and export B-Grade entry records",
        "",
        "Filter Options:",
        ("From Date / To Date: Select period", 1),
        ("Building: Select building", 1),
        ("Model: Search model name", 1),
        "",
        "Functions:",
        ("Sort: Click column headers", 1),
        ("CSV Download: Export as CSV format", 1),
        ("Excel Download: Export as XLSX format", 1)
    ])

    add_content_slide(prs, "FOB Cost Report", [
        "Monthly FOB loss cost analysis",
        "",
        "FOB Cost Impact Formula:",
        ("Cost Impact = B-Grade Qty × FOB Price × 40%", 1),
        "",
        "Components:",
        ("Summary Cards: Annual total loss, Total B-Grade, Average cost", 1),
        ("Monthly Table: Monthly quantity, cost, cumulative", 1),
        ("Cumulative Trend: Cumulative cost trend chart", 1),
        ("Cost by Building: Building-wise cost comparison chart", 1)
    ])

    # 9. Analytics Section
    add_section_slide(prs, "Analytics", "📈")

    add_content_slide(prs, "Pareto Analysis", [
        "Defect type Pareto analysis (80/20 rule)",
        "",
        "Chart Components:",
        ("Defect Pareto Chart: Quantity by defect type + cumulative %", 1),
        ("CTQ Breakdown: Distribution by CTQ category", 1),
        ("  - Durability", 2),
        ("  - Appearance", 2),
        ("  - COLOR", 2),
        ("Root Cause Analysis: Distribution by cause", 1),
        "",
        "Key Insight: Percentage of total defects from top 3 defect types"
    ])

    add_content_slide(prs, "Line Heatmap", [
        "Weekly B-Grade rate visualization by line",
        "",
        "Color Legend:",
        ("Gray: No data", 1),
        ("Green: < 0.05% (Good)", 1),
        ("Yellow: 0.05% ~ 0.10% (Warning)", 1),
        ("Red: > 0.10% (Critical)", 1),
        "",
        "Structure:",
        ("Rows: Lines (ASC 01-1 ~ ASC 11-2)", 1),
        ("Columns: Weeks (W1 ~ W52)", 1)
    ])

    # 10. Report Generator Section
    add_section_slide(prs, "Report Generator", "📋")

    add_content_slide(prs, "Report Generator", [
        "Automatic weekly/monthly report generation",
        "",
        "Configuration Options:",
        ("Report Type: Weekly / Monthly", 1),
        ("Year: Select year", 1),
        ("Week/Month: Select week or month", 1),
        ("Report Language: EN / VI / KR", 1),
        ("Buildings: Select target buildings", 1),
        "",
        "Output:",
        ("Generate Report → Preview → Excel Download", 1)
    ])

    # 11. Admin Functions Section
    add_section_slide(prs, "Admin Functions", "⚙️")

    add_content_slide(prs, "Model Management", [
        "Model master data management",
        "",
        "Functions:",
        ("Search: Quick search by model name", 1),
        ("Add: + Add Model button", 1),
        ("Edit: Edit button", 1),
        ("Deactivate: Deactivate (recommended over delete)", 1),
        "",
        "Input Fields:",
        ("Model Name: Model name", 1),
        ("Season: Season (FW26, SS26, etc.)", 1),
        ("FOB Price: FOB price", 1),
        ("Active: Activation status", 1)
    ], "Deactivated models cannot be selected in B-Grade entry")

    # 12. Multi-language Support
    add_section_slide(prs, "Multi-language Support", "🌐")

    add_table_slide(prs, "Recommended Language by Role",
        ["Role", "Recommended Language", "Usage Frequency"],
        [
            ["QC Staff", "🇻🇳 Vietnamese", "Dozens of times/day"],
            ["Production Supervisor", "🇻🇳 Vietnamese / 🇺🇸 English", "2-4 times/day"],
            ["Quality Manager", "🇺🇸 English / 🇰🇷 Korean", "Continuously"],
            ["Factory Manager", "🇰🇷 Korean", "1-2 times/day"],
            ["System Admin", "🇺🇸 English", "1-2 times/week"]
        ]
    )

    # 13. Troubleshooting
    add_section_slide(prs, "Troubleshooting", "🔧")

    add_table_slide(prs, "Common Issues",
        ["Symptom", "Cause", "Solution"],
        [
            ["Login failed", "Wrong credentials", "Check email/password"],
            ["Save failed", "Missing required fields", "Check * marked fields"],
            ["No model list", "Models not registered", "Add in Model Management"],
            ["Slow page", "Cache issue", "Ctrl+F5 refresh"],
            ["Excel download failed", "Popup blocked", "Allow popups"]
        ]
    )

    # 14. Closing
    add_title_slide(prs, "Thank You", "HWK Vietnam Quality Team")

    # Save
    output_path = "/Users/ksmoon/Downloads/b-grade/hwk-bgrade-system/docs/manual/HWK_BGrade_System_Manual_EN.pptx"
    prs.save(output_path)
    print(f"PPTX file created: {output_path}")
    return output_path

if __name__ == "__main__":
    create_manual_pptx()
