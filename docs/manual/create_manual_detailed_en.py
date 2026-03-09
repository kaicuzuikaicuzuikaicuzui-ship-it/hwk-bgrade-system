#!/usr/bin/env python3
"""
HWK B-Grade System Detailed User Manual PPTX - English Version
Detailed explanation of each feature's purpose, necessity, and calculation methods
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Color definitions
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
        tip_tf.paragraphs[0].text = f"💡 TIP: {tip}"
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
    example_tf.paragraphs[0].text = "📊 Real Example"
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

    # ========== Cover ==========
    add_title_slide(prs,
        "B-GRADE SYSTEM",
        "Detailed User Manual v2.0",
        "HWK Vietnam - Adidas Manufacturing Partner | 2026")

    # ========== Table of Contents ==========
    add_content_slide(prs, "Table of Contents", [
        "1. System Overview & Key Concepts",
        "2. Login & Language Settings",
        "3. Dashboard - KPI Monitoring",
        "4. B-Grade Entry - Defect Data Registration",
        "5. Production Scan - Production Quantity Input (★ Important)",
        "6. Daily Report - Daily Status View",
        "7. FOB Cost Report - Cost Impact Analysis",
        "8. Pareto Analysis - Defect Type Analysis",
        "9. Line Heatmap - Line Performance",
        "10. Report Generator - Report Creation",
        "11. Model Management - Model Administration"
    ])

    # ========== 1. System Overview ==========
    add_section_slide(prs, "System Overview", "📋")

    add_content_slide(prs, "Why Do We Need This System?", [
        "Current Problems:",
        ("Manual recording of B-Grade → Data loss, unable to analyze", 1),
        ("Difficult to identify defect causes → Same problems repeat", 1),
        ("Unable to track FOB loss cost → Hard to report to management", 1),
        "",
        "Solutions:",
        ("Real-time defect data entry and tracking", 1),
        ("Automatic KPI calculation (Target: 0.10% or below)", 1),
        ("Pareto analysis by defect type → Prioritize improvements", 1),
        ("Automatic FOB cost impact calculation → Automated reporting", 1)
    ])

    add_table_slide(prs, "Key Metrics",
        ["Item", "Value", "Meaning"],
        [
            ["Target KPI", "≤ 0.10%", "B-Grade rate must be 0.10% or below to meet target"],
            ["FOB Impact", "40%", "40% of FOB price is lost per B-Grade pair"],
            ["Buildings", "4", "RG A, RG B, RG C, RG D"],
            ["Lines/Building", "22", "22 production lines per building"],
            ["Defect Types", "36", "36 standardized defect codes"]
        ],
        "Example: $50 FOB shoe becomes B-Grade → $20 loss ($50 × 40%)"
    )

    add_content_slide(prs, "KPI Color Standards", [
        "Color standards used in Dashboard and Reports:",
        "",
        "🟢 Green (Good)",
        ("B-Grade Rate ≤ 0.10%", 1),
        ("Target achieved", 1),
        "",
        "🟡 Yellow (Warning)",
        ("B-Grade Rate 0.10% ~ 0.15%", 1),
        ("Attention needed, improvement recommended", 1),
        "",
        "🔴 Red (Critical)",
        ("B-Grade Rate > 0.15%", 1),
        ("Immediate improvement action required", 1)
    ])

    # ========== 2. Login ==========
    add_section_slide(prs, "Login", "🔐")

    add_content_slide(prs, "How to Login", [
        "1. Access the system via web browser",
        ("URL: https://b-grade-27c8d.web.app", 1),
        "",
        "2. Enter login credentials",
        ("Email: Company email address", 1),
        ("Password: Your password", 1),
        "",
        "3. Click 'Sign In' button",
        "",
        "4. Select Language (top right)",
        ("🇺🇸 EN - English", 1),
        ("🇻🇳 VI - Tiếng Việt", 1),
        ("🇰🇷 KR - Korean", 1)
    ], tip="If login fails, verify your email and password")

    # ========== 3. Dashboard ==========
    add_section_slide(prs, "Dashboard", "📊")

    add_content_slide(prs, "What is the Dashboard?", [
        "The Dashboard shows the factory's B-Grade status at a glance.",
        "",
        "Why do we need it?",
        ("Quick factory status check every morning", 1),
        ("Instantly see current status vs target", 1),
        ("Red color warnings when problems occur", 1),
        "",
        "Who uses it?",
        ("Factory Manager: Overall status (1-2 times/day)", 1),
        ("Quality Manager: Detailed analysis (continuously)", 1),
        ("Production Supervisor: Own building check (frequently)", 1)
    ], info="Dashboard auto-refreshes every 5 minutes")

    add_content_slide(prs, "Dashboard KPI Cards Explained", [
        "TODAY'S B-GRADE",
        ("Total B-Grade quantity entered today", 1),
        ("Example: 45 pairs → 45 defective pairs today", 1),
        "",
        "THIS WEEK %",
        ("B-Grade rate for current week", 1),
        ("Example: 0.08% → On track to meet target this week", 1),
        "",
        "THIS MONTH %",
        ("Monthly B-Grade rate + target achievement", 1),
        ("Example: 0.12% (120%) → 120% of target, exceeded", 1),
        "",
        "MTD FOB COST",
        ("Month-to-date FOB loss cost", 1),
        ("Example: $12,500 → Loss amount this month", 1)
    ])

    # ========== 4. B-Grade Entry ==========
    add_section_slide(prs, "B-Grade Entry", "✏️")

    add_content_slide(prs, "What is B-Grade Entry?", [
        "Page for recording detailed information when defects (B-Grade) occur.",
        "",
        "Why do we need it?",
        ("Track defect occurrences in real-time", 1),
        ("Identify which line, model, and defect type is occurring", 1),
        ("Data-driven improvement prioritization", 1),
        "",
        "Who enters data?",
        ("QC Inspectors: Enter immediately when defects are found", 1),
        ("Frequency: Dozens of times per day (whenever defects occur)", 1),
        "",
        "When to enter?",
        ("Enter immediately when defect is found (real-time)", 1),
        ("Complete all entries before end of shift", 1)
    ])

    add_content_slide(prs, "B-Grade Entry Method (Step 1)", [
        "Select Basic Information:",
        "",
        "1. Date",
        ("Select the date when defect occurred", 1),
        ("Default: Today's date", 1),
        "",
        "2. Building",
        ("Select from RG A / RG B / RG C / RG D", 1),
        "",
        "3. Line",
        ("Select the line from ASC 01-1 ~ ASC 11-2", 1),
        ("Total: 22 lines × 4 buildings = 88 lines", 1)
    ])

    add_table_slide(prs, "B-Grade Entry Fields Detail",
        ["Field", "Required", "Description", "Example"],
        [
            ["Model", "✅", "Defect model name", "ADIDAS ULTRABOOST"],
            ["Quantity", "✅", "Defect quantity (pairs)", "3"],
            ["Defect Name", "✅", "Defect type (select from 36)", "BROKEN STITCHING"],
            ["FOB Price", "✅", "Model FOB price", "45.00"],
            ["Decision", "-", "Processing decision", "CAN NOT REPAIR"],
            ["Issue Part", "-", "Defect location", "UPPER"],
            ["PIC", "-", "Responsible department", "STITCHING"],
            ["Root Cause", "-", "Defect cause", "MACHINE ERROR"]
        ]
    )

    add_content_slide(prs, "Defect Types", [
        "36 standardized defect codes are used.",
        "",
        "CTQ Classification:",
        "",
        "Durability - 9 types",
        ("BROKEN STITCHING, POOR CEMENTING, DELAMINATION, etc.", 1),
        "",
        "Appearance - 26 types",
        ("DIRTY, WRINKLE, CROOKED TOE, OVER CEMENT, etc.", 1),
        "",
        "COLOR - 1 type",
        ("DIFFERENT COLORS", 1)
    ], tip="Most common defects: BROKEN STITCHING, POOR STITCHING, DIRTY")

    # ========== 5. Production Scan ★ ==========
    add_section_slide(prs, "Production Scan ★", "📦")

    add_content_slide(prs, "Why is Production Scan Important?", [
        "★ This page is ESSENTIAL for B-Grade % calculation!",
        "",
        "Two data points needed for B-Grade % calculation:",
        "",
        "① B-Grade Quantity (from B-Grade Entry)",
        ("Example: 50 pairs B-Grade today", 1),
        "",
        "② Production Quantity (from Production Scan) ★",
        ("Example: 50,000 total pairs produced today", 1),
        "",
        "→ B-Grade % = 50 ÷ 50,000 × 100 = 0.10%",
        "",
        "⚠️ Without Production Scan:",
        ("'50 B-Grade pairs today' → Cannot determine if good or bad!", 1)
    ])

    add_formula_slide(prs, "B-Grade Rate Calculation Formula",
        "B-Grade % = (B-Grade Qty ÷ Production Qty) × 100",
        [
            "B-Grade Qty: Sum of defect quantities from B-Grade Entry",
            "Production Qty: Total production quantity from Production Scan",
            "Result ≤ 0.10% = Target achieved (Green)",
            "Result > 0.15% = Critical status (Red)"
        ],
        [
            "Building RG A daily status:",
            "• Production Qty: 12,500 pairs",
            "• B-Grade Qty: 10 pairs",
            "• B-Grade % = 10 ÷ 12,500 × 100 = 0.08% ✅ Target achieved"
        ]
    )

    add_content_slide(prs, "How to Enter Production Scan", [
        "1. Select Date",
        ("Production date (Default: Today)", 1),
        "",
        "2. Select Building",
        ("Select from RG A / RG B / RG C / RG D", 1),
        "",
        "3. Enter Production Scan Qty",
        ("Total production quantity for that building", 1),
        ("Example: 12500 (numbers only, no commas)", 1),
        "",
        "4. Click Save Scan button",
        "",
        "⏰ When to enter:",
        ("Daily, before end of shift, after production complete", 1),
        ("Once per day per building", 1)
    ], tip="Dashboard KPIs will not calculate without Production Scan entry!")

    add_table_slide(prs, "Production Scan vs B-Grade Entry Comparison",
        ["Category", "Production Scan", "B-Grade Entry"],
        [
            ["Purpose", "Record production quantity", "Record defect details"],
            ["Who enters", "Production Supervisor", "QC Inspector"],
            ["Frequency", "Once/day (per building)", "Every time defect occurs"],
            ["Required", "★ Essential (for KPI)", "★ Essential (for tracking)"],
            ["Data entered", "Date, Building, Quantity", "Line, Model, Defect type, etc."]
        ],
        "Both data must be entered for accurate B-Grade % calculation"
    )

    # ========== 6. Daily Report ==========
    add_section_slide(prs, "Daily Report", "📄")

    add_content_slide(prs, "What is Daily Report?", [
        "Page for viewing and exporting B-Grade data entries.",
        "",
        "Why do we need it?",
        ("Check defect status for specific period/building/model", 1),
        ("Export data to Excel/CSV for additional analysis", 1),
        ("Prepare materials for management reports", 1),
        "",
        "Key functions:",
        ("Filtering: Filter by date, building, model", 1),
        ("Sorting: Click column headers to sort", 1),
        ("Export: Download as CSV or Excel", 1),
        "",
        "Usage example:",
        ("'What was RG A's ULTRABOOST defect status last week?' → Apply filters", 1)
    ])

    # ========== 7. FOB Cost Report ==========
    add_section_slide(prs, "FOB Cost Report", "💰")

    add_content_slide(prs, "What is FOB Cost Report?", [
        "Page for analyzing cost losses due to B-Grade.",
        "",
        "Why do we need it?",
        ("Understand defects in terms of 'money' lost", 1),
        ("Explain quality improvement need to management with numbers", 1),
        ("Analyze monthly/building loss trends", 1),
        "",
        "FOB Cost Impact Formula:",
        ("Loss = B-Grade Qty × FOB Price × 40%", 1),
        "",
        "Why 40%?",
        ("B-Grade cannot be sold at full price, sold at 40% discount", 1),
        ("Therefore, 40% of FOB is the actual loss", 1)
    ])

    add_formula_slide(prs, "FOB Cost Impact Calculation",
        "Cost Loss = B-Grade Qty × FOB Price × 40%",
        [
            "B-Grade Qty: Number of defective pairs",
            "FOB Price: FOB unit price of the model",
            "40%: B-Grade loss ratio (company policy)"
        ],
        [
            "Example: ULTRABOOST model",
            "• B-Grade Qty: 100 pairs",
            "• FOB Price: $50",
            "• Cost Loss = 100 × $50 × 40% = $2,000"
        ]
    )

    add_content_slide(prs, "FOB Cost Report Components", [
        "1. Summary Cards",
        ("Annual total loss, Total B-Grade count, Average cost", 1),
        "",
        "2. Monthly Table",
        ("Monthly B-Grade quantity, cost, cumulative", 1),
        "",
        "3. Cumulative Trend Chart",
        ("Monthly cumulative loss trend (Line chart)", 1),
        "",
        "4. Cost by Building Chart",
        ("Building-wise cost comparison (Bar chart)", 1),
        ("Identify which building has highest losses", 1)
    ])

    # ========== 8. Pareto Analysis ==========
    add_section_slide(prs, "Pareto Analysis", "📈")

    add_content_slide(prs, "What is Pareto Analysis?", [
        "Page for analyzing defect frequency by type.",
        "",
        "Pareto Principle (80/20 Rule):",
        ("80% of defects come from top 20% of defect types", 1),
        ("→ Focus on improving just a few defect types for maximum impact!", 1),
        "",
        "Why do we need it?",
        ("Answers 'Which defects should we fix first?'", 1),
        ("Prioritize with limited resources for maximum effect", 1),
        "",
        "Example:",
        ("Top 3 defects account for 60% of total", 1),
        ("→ Fixing just these 3 can reduce defects by 60%!", 1)
    ])

    add_content_slide(prs, "How to Read Pareto Chart", [
        "Bar Graph (Left Y-axis):",
        ("Quantity by defect type", 1),
        ("Higher bars = More frequent defects", 1),
        "",
        "Line Graph (Right Y-axis):",
        ("Cumulative percentage (%)", 1),
        ("Defect types up to 80% line are key improvement targets", 1),
        "",
        "CTQ Breakdown:",
        ("Durability / Appearance / COLOR ratio", 1),
        "",
        "Practical use:",
        ("'BROKEN STITCHING is 35% this month → Need stitching process review'", 1)
    ])

    # ========== 9. Line Heatmap ==========
    add_section_slide(prs, "Line Heatmap", "🗺️")

    add_content_slide(prs, "What is Line Heatmap?", [
        "Page visualizing weekly B-Grade rates by line using colors.",
        "",
        "Why do we need it?",
        ("Instantly identify which of 88 lines has problems", 1),
        ("Track line performance over time", 1),
        ("Discover persistent problem patterns in specific lines", 1),
        "",
        "Structure:",
        ("Rows: Lines (ASC 01-1 ~ ASC 11-2)", 1),
        ("Columns: Weeks (W1 ~ W52)", 1),
        ("Cell Color: Based on B-Grade rate", 1)
    ])

    add_content_slide(prs, "Heatmap Color Interpretation", [
        "⬜ Gray: No data",
        ("No production or B-Grade records for that week", 1),
        "",
        "🟩 Green: Good (< 0.05%)",
        ("Much better than target", 1),
        "",
        "🟨 Yellow: Warning (0.05% ~ 0.10%)",
        ("Near target, needs attention", 1),
        "",
        "🟥 Red: Critical (> 0.10%)",
        ("Exceeds target, needs improvement", 1),
        "",
        "Usage example:",
        ("'ASC 05-2 line is red for 3 consecutive weeks → Focus inspection on that line'", 1)
    ])

    # ========== 10. Report Generator ==========
    add_section_slide(prs, "Report Generator", "📋")

    add_content_slide(prs, "What is Report Generator?", [
        "Page for automatically generating weekly/monthly reports.",
        "",
        "Why do we need it?",
        ("Reduce time spent on regular report preparation", 1),
        ("Generate consistent format reports automatically", 1),
        ("Download as Excel for additional editing", 1),
        "",
        "Report Types:",
        ("Weekly Report: Weekly summary report", 1),
        ("Monthly Report: Monthly summary report", 1),
        "",
        "Includes:",
        ("Period B-Grade status, Building comparison, Top defect types", 1)
    ])

    add_content_slide(prs, "How to Use Report Generator", [
        "1. Select Report Type",
        ("Weekly or Monthly", 1),
        "",
        "2. Select Year",
        ("Report target year", 1),
        "",
        "3. Select Week/Month",
        ("Weekly: Select week (W1~W52)", 1),
        ("Monthly: Select month (Jan~Dec)", 1),
        "",
        "4. Select Report Language",
        ("EN (English) / VI (Vietnamese) / KR (Korean)", 1),
        "",
        "5. Select Buildings",
        ("Target buildings for analysis (multiple selection)", 1),
        "",
        "6. Generate Report → Preview → Download Excel"
    ])

    # ========== 11. Model Management ==========
    add_section_slide(prs, "Model Management", "⚙️")

    add_content_slide(prs, "What is Model Management?", [
        "Page for managing model information used in the system.",
        "",
        "Why do we need it?",
        ("New models must be registered before production", 1),
        ("Manage FOB prices by model → Accurate cost calculation", 1),
        ("Deactivate discontinued models → Prevent input confusion", 1),
        "",
        "Fields managed:",
        ("Model Name: Model name", 1),
        ("Season: Season (FW26, SS26, etc.)", 1),
        ("FOB Price: FOB price", 1),
        ("Active: Activation status", 1)
    ], tip="Deactivated models will not appear in B-Grade Entry selection list")

    add_content_slide(prs, "Model Management Functions", [
        "Search",
        ("Quick search by model name", 1),
        "",
        "Add (+ Add Model)",
        ("Register new model", 1),
        ("Enter Model Name, Season, FOB Price, Active", 1),
        "",
        "Edit",
        ("Modify existing model information", 1),
        ("Change FOB price, etc.", 1),
        "",
        "Deactivate",
        ("Recommended over deletion", 1),
        ("Preserve historical data while excluding from input list", 1)
    ])

    # ========== Role-based Guide ==========
    add_section_slide(prs, "Role-based Usage Guide", "👥")

    add_table_slide(prs, "Key Features by Role",
        ["Role", "Main Features", "Frequency", "Recommended Language"],
        [
            ["QC Inspector", "B-Grade Entry", "Dozens/day", "🇻🇳 Vietnamese"],
            ["Production Supervisor", "Production Scan, Dashboard", "2-4/day", "🇻🇳 Vietnamese"],
            ["Quality Manager", "Dashboard, Reports, Analytics", "Continuously", "🇺🇸 English"],
            ["Factory Manager", "Dashboard, Cost Report", "1-2/day", "🇰🇷 Korean"],
            ["System Admin", "Model Management", "1-2/week", "🇺🇸 English"]
        ]
    )

    # ========== Troubleshooting ==========
    add_section_slide(prs, "Troubleshooting", "🔧")

    add_table_slide(prs, "Common Issues and Solutions",
        ["Symptom", "Cause", "Solution"],
        [
            ["Login failed", "Wrong email/password", "Verify credentials, contact admin"],
            ["Save failed", "Missing required fields", "Fill all fields marked with *"],
            ["Model list empty", "Models not registered", "Add in Model Management"],
            ["KPI not showing", "Production Scan not entered", "Enter daily production quantity"],
            ["Page slow", "Browser cache", "Refresh with Ctrl+F5"],
            ["Excel download failed", "Popup blocked", "Allow popups in browser settings"]
        ]
    )

    add_content_slide(prs, "Frequently Asked Questions (FAQ)", [
        "Q: What if Production Scan is not entered?",
        ("A: B-Grade % cannot be calculated, Dashboard KPIs won't show.", 1),
        "",
        "Q: Can I enter yesterday's data today?",
        ("A: Yes, select yesterday's date in the Date field.", 1),
        "",
        "Q: How to fix incorrectly entered data?",
        ("A: Find the data in Daily Report and edit it.", 1),
        "",
        "Q: What if new model is not in the list?",
        ("A: Register the new model in Model Management first.", 1)
    ])

    # ========== Closing ==========
    add_title_slide(prs,
        "Thank You",
        "HWK Vietnam Quality Team",
        "Contact: Quality Management Team | Version: 2.0 | March 2026")

    # Save
    output_path = "/Users/ksmoon/Downloads/b-grade/hwk-bgrade-system/docs/manual/HWK_BGrade_Manual_Detailed_EN.pptx"
    prs.save(output_path)
    print(f"Detailed Manual PPTX created: {output_path}")
    return output_path

if __name__ == "__main__":
    create_detailed_manual()
