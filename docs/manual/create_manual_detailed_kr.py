#!/usr/bin/env python3
"""
HWK B-Grade System 상세 사용자 매뉴얼 PPTX - 한국어 버전
각 기능의 목적, 필요성, 계산 방식을 상세히 설명
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# 색상 정의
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

    # Formula box
    formula_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1), Inches(1.5), Inches(8), Inches(1))
    formula_box.fill.solid()
    formula_box.fill.fore_color.rgb = RGBColor(0xF0, 0xFD, 0xF4)
    formula_tf = formula_box.text_frame
    formula_tf.paragraphs[0].text = formula
    formula_tf.paragraphs[0].font.size = Pt(24)
    formula_tf.paragraphs[0].font.bold = True
    formula_tf.paragraphs[0].font.color.rgb = ADIDAS_GREEN
    formula_tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Explanation
    exp_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.8), Inches(9), Inches(1.5))
    tf = exp_box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(explanation):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {line}"
        p.font.size = Pt(16)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(6)

    # Example box
    example_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(4.5), Inches(9), Inches(2))
    example_box.fill.solid()
    example_box.fill.fore_color.rgb = BLUE_BG
    example_tf = example_box.text_frame
    example_tf.word_wrap = True
    example_tf.paragraphs[0].text = "📊 실제 예시"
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

    # ========== 표지 ==========
    add_title_slide(prs,
        "B-GRADE SYSTEM",
        "상세 사용자 매뉴얼 v2.0",
        "HWK Vietnam - Adidas Manufacturing Partner | 2026")

    # ========== 목차 ==========
    add_content_slide(prs, "목차", [
        "1. 시스템 개요 및 핵심 개념",
        "2. 로그인 및 언어 설정",
        "3. 대시보드 - KPI 모니터링",
        "4. B-Grade 입력 - 불량 데이터 등록",
        "5. Production Scan - 생산 수량 입력 (★ 중요)",
        "6. Daily Report - 일일 현황 조회",
        "7. FOB Cost Report - 비용 영향 분석",
        "8. Pareto Analysis - 불량 유형 분석",
        "9. Line Heatmap - 라인별 성과",
        "10. Report Generator - 리포트 생성",
        "11. Model Management - 모델 관리"
    ])

    # ========== 1. 시스템 개요 ==========
    add_section_slide(prs, "시스템 개요", "📋")

    add_content_slide(prs, "이 시스템이 왜 필요한가?", [
        "문제 상황:",
        ("B-Grade(불량품) 발생 시 수기로 기록 → 데이터 누락, 분석 불가", 1),
        ("불량 원인 파악 어려움 → 같은 문제 반복 발생", 1),
        ("FOB 손실 비용 추적 불가 → 경영진 보고 어려움", 1),
        "",
        "해결 방안:",
        ("실시간 불량 데이터 입력 및 추적", 1),
        ("자동 KPI 계산 (목표: 0.10% 이하)", 1),
        ("불량 유형별 파레토 분석 → 개선 우선순위 도출", 1),
        ("FOB 비용 영향 자동 계산 → 경영진 보고 자동화", 1)
    ])

    add_table_slide(prs, "핵심 지표 (Key Metrics)",
        ["항목", "값", "의미"],
        [
            ["목표 KPI", "≤ 0.10%", "B-Grade 비율이 0.10% 이하여야 목표 달성"],
            ["FOB Impact", "40%", "B-Grade 1켤레당 FOB 가격의 40%가 손실"],
            ["Buildings", "4개", "RG A, RG B, RG C, RG D"],
            ["Lines/Building", "22개", "각 Building당 22개 생산 라인"],
            ["불량 유형", "36개", "표준화된 36개 불량 코드 사용"]
        ],
        "예: FOB $50 신발 1켤레 B-Grade 발생 시 → $20 손실 (50 × 40%)"
    )

    add_content_slide(prs, "KPI 색상 기준", [
        "대시보드와 리포트에서 사용되는 색상 기준:",
        "",
        "🟢 초록색 (Good)",
        ("B-Grade Rate ≤ 0.10%", 1),
        ("목표 달성 상태", 1),
        "",
        "🟡 노란색 (Warning)",
        ("B-Grade Rate 0.10% ~ 0.15%", 1),
        ("주의 필요, 개선 조치 권장", 1),
        "",
        "🔴 빨간색 (Critical)",
        ("B-Grade Rate > 0.15%", 1),
        ("즉시 개선 조치 필요", 1)
    ])

    # ========== 2. 로그인 ==========
    add_section_slide(prs, "로그인", "🔐")

    add_content_slide(prs, "로그인 방법", [
        "1. 웹 브라우저에서 시스템 접속",
        ("URL: https://b-grade-27c8d.web.app", 1),
        "",
        "2. 로그인 정보 입력",
        ("Email: 회사 이메일 주소", 1),
        ("Password: 비밀번호", 1),
        "",
        "3. 'Sign In' 버튼 클릭",
        "",
        "4. 언어 선택 (우측 상단)",
        ("🇺🇸 EN - English", 1),
        ("🇻🇳 VI - Tiếng Việt", 1),
        ("🇰🇷 KR - 한국어", 1)
    ], tip="로그인 실패 시 이메일과 비밀번호를 다시 확인하세요")

    # ========== 3. 대시보드 ==========
    add_section_slide(prs, "대시보드", "📊")

    add_content_slide(prs, "대시보드란?", [
        "대시보드는 공장의 B-Grade 현황을 한눈에 파악하는 화면입니다.",
        "",
        "왜 필요한가?",
        ("매일 아침 공장 현황을 빠르게 확인", 1),
        ("목표 대비 현재 상태를 즉시 파악", 1),
        ("문제 발생 시 빨간색으로 경고 표시", 1),
        "",
        "누가 사용하는가?",
        ("공장장: 전체 현황 파악 (하루 1-2회)", 1),
        ("품질 매니저: 상세 분석 (지속적)", 1),
        ("생산 감독자: 본인 Building 확인 (수시)", 1)
    ], info="대시보드는 5분마다 자동으로 새로고침됩니다")

    add_content_slide(prs, "대시보드 KPI 카드 설명", [
        "TODAY'S B-GRADE",
        ("오늘 입력된 B-Grade 총 수량", 1),
        ("예: 45 pairs → 오늘 45켤레 불량 발생", 1),
        "",
        "THIS WEEK %",
        ("이번 주 B-Grade 비율", 1),
        ("예: 0.08% → 이번 주 목표 달성 중", 1),
        "",
        "THIS MONTH %",
        ("이번 달 B-Grade 비율 + 목표 달성률", 1),
        ("예: 0.12% (120%) → 목표의 120%, 초과 상태", 1),
        "",
        "MTD FOB COST",
        ("이번 달 누적 FOB 손실 비용", 1),
        ("예: $12,500 → 이번 달 손실 금액", 1)
    ])

    # ========== 4. B-Grade 입력 ==========
    add_section_slide(prs, "B-Grade 입력", "✏️")

    add_content_slide(prs, "B-Grade 입력이란?", [
        "불량품(B-Grade) 발생 시 상세 정보를 기록하는 페이지입니다.",
        "",
        "왜 필요한가?",
        ("불량 발생 현황을 실시간으로 추적", 1),
        ("어떤 라인에서, 어떤 모델에서, 어떤 불량이 발생하는지 파악", 1),
        ("데이터 기반으로 개선 우선순위 결정", 1),
        "",
        "누가 입력하는가?",
        ("QC 검사원: 불량 발견 즉시 입력", 1),
        ("입력 빈도: 하루 수십 회 (불량 발생 시마다)", 1),
        "",
        "언제 입력하는가?",
        ("불량 발견 즉시 입력 (실시간)", 1),
        ("늦어도 당일 퇴근 전까지 입력 완료", 1)
    ])

    add_content_slide(prs, "B-Grade 입력 방법 (Step 1)", [
        "기본 정보 선택:",
        "",
        "1. Date (날짜)",
        ("불량이 발생한 날짜 선택", 1),
        ("기본값: 오늘 날짜", 1),
        "",
        "2. Building (공장)",
        ("RG A / RG B / RG C / RG D 중 선택", 1),
        "",
        "3. Line (라인)",
        ("ASC 01-1 ~ ASC 11-2 중 해당 라인 선택", 1),
        ("총 22개 라인 × 4개 Building = 88개 라인", 1)
    ])

    add_table_slide(prs, "B-Grade 입력 필드 상세",
        ["필드명", "필수", "설명", "예시"],
        [
            ["Model", "✅", "불량 발생 모델명", "ADIDAS ULTRABOOST"],
            ["Quantity", "✅", "불량 수량 (켤레)", "3"],
            ["Defect Name", "✅", "불량 유형 (36개 중 선택)", "BROKEN STITCHING"],
            ["FOB Price", "✅", "해당 모델 FOB 가격", "45.00"],
            ["Decision", "-", "처리 결정", "CAN NOT REPAIR"],
            ["Issue Part", "-", "불량 발생 부위", "UPPER"],
            ["PIC", "-", "책임 부서", "STITCHING"],
            ["Root Cause", "-", "불량 원인", "MACHINE ERROR"]
        ]
    )

    add_content_slide(prs, "불량 유형 (Defect Types)", [
        "총 36개의 표준화된 불량 코드를 사용합니다.",
        "",
        "CTQ 분류:",
        "",
        "Durability (내구성) - 9개",
        ("BROKEN STITCHING, POOR CEMENTING, DELAMINATION 등", 1),
        "",
        "Appearance (외관) - 26개",
        ("DIRTY, WRINKLE, CROOKED TOE, OVER CEMENT 등", 1),
        "",
        "COLOR (색상) - 1개",
        ("DIFFERENT COLORS (색상 차이)", 1)
    ], tip="가장 많이 발생하는 불량: BROKEN STITCHING, POOR STITCHING, DIRTY")

    # ========== 5. Production Scan ★ ==========
    add_section_slide(prs, "Production Scan ★", "📦")

    add_content_slide(prs, "Production Scan이 왜 중요한가?", [
        "★ 이 페이지는 B-Grade 비율(%) 계산에 필수입니다!",
        "",
        "B-Grade 비율 계산에 필요한 2가지 데이터:",
        "",
        "① B-Grade 수량 (B-Grade Entry에서 입력)",
        ("예: 오늘 B-Grade 50켤레 발생", 1),
        "",
        "② 생산 수량 (Production Scan에서 입력) ★",
        ("예: 오늘 총 50,000켤레 생산", 1),
        "",
        "→ B-Grade % = 50 ÷ 50,000 × 100 = 0.10%",
        "",
        "⚠️ Production Scan 없이는:",
        ("'오늘 B-Grade 50켤레' → 많은지 적은지 판단 불가!", 1)
    ])

    add_formula_slide(prs, "B-Grade 비율 계산 공식",
        "B-Grade % = (B-Grade 수량 ÷ 생산 수량) × 100",
        [
            "B-Grade 수량: B-Grade Entry에서 입력한 불량 수량 합계",
            "생산 수량: Production Scan에서 입력한 총 생산 수량",
            "결과값이 0.10% 이하면 목표 달성 (초록색)",
            "결과값이 0.15% 초과면 위험 상태 (빨간색)"
        ],
        [
            "Building RG A의 하루 현황:",
            "• 생산 수량: 12,500 켤레",
            "• B-Grade 수량: 10 켤레",
            "• B-Grade % = 10 ÷ 12,500 × 100 = 0.08% ✅ 목표 달성"
        ]
    )

    add_content_slide(prs, "Production Scan 입력 방법", [
        "1. Date (날짜) 선택",
        ("생산 날짜 선택 (기본값: 오늘)", 1),
        "",
        "2. Building (공장) 선택",
        ("RG A / RG B / RG C / RG D 중 선택", 1),
        "",
        "3. Production Scan Qty (생산 수량) 입력",
        ("해당 Building의 총 생산 수량 입력", 1),
        ("예: 12500 (콤마 없이 숫자만)", 1),
        "",
        "4. Save Scan 버튼 클릭",
        "",
        "⏰ 입력 시점:",
        ("매일 퇴근 전, 당일 생산 완료 후 입력", 1),
        ("Building별로 1일 1회 입력", 1)
    ], tip="Production Scan을 입력하지 않으면 대시보드 KPI가 계산되지 않습니다!")

    add_table_slide(prs, "Production Scan vs B-Grade Entry 비교",
        ["구분", "Production Scan", "B-Grade Entry"],
        [
            ["목적", "생산 수량 기록", "불량 상세 정보 기록"],
            ["입력 주체", "생산 감독자", "QC 검사원"],
            ["입력 빈도", "하루 1회 (Building당)", "불량 발생 시마다"],
            ["필수 여부", "★ 필수 (KPI 계산용)", "★ 필수 (불량 추적용)"],
            ["입력 데이터", "날짜, Building, 수량", "라인, 모델, 불량유형 등"]
        ],
        "두 데이터 모두 입력되어야 정확한 B-Grade % 계산이 가능합니다"
    )

    # ========== 6. Daily Report ==========
    add_section_slide(prs, "Daily Report", "📄")

    add_content_slide(prs, "Daily Report란?", [
        "입력된 B-Grade 데이터를 조회하고 내보내는 페이지입니다.",
        "",
        "왜 필요한가?",
        ("특정 기간/Building/모델의 불량 현황 확인", 1),
        ("데이터를 Excel/CSV로 내보내 추가 분석", 1),
        ("경영진 보고자료 준비", 1),
        "",
        "주요 기능:",
        ("필터링: 날짜, Building, 모델로 데이터 필터", 1),
        ("정렬: 컬럼 헤더 클릭으로 정렬", 1),
        ("내보내기: CSV 또는 Excel 다운로드", 1),
        "",
        "사용 예시:",
        ("'지난 주 RG A의 ULTRABOOST 불량 현황은?' → 필터 적용 후 조회", 1)
    ])

    # ========== 7. FOB Cost Report ==========
    add_section_slide(prs, "FOB Cost Report", "💰")

    add_content_slide(prs, "FOB Cost Report란?", [
        "B-Grade로 인한 비용 손실을 분석하는 페이지입니다.",
        "",
        "왜 필요한가?",
        ("불량이 '돈'으로 얼마나 손실인지 파악", 1),
        ("경영진에게 품질 개선의 필요성을 숫자로 설명", 1),
        ("월별/Building별 손실 추이 분석", 1),
        "",
        "FOB Cost Impact 공식:",
        ("손실 = B-Grade 수량 × FOB 가격 × 40%", 1),
        "",
        "왜 40%인가?",
        ("B-Grade는 정가 판매 불가, 40% 할인 판매", 1),
        ("따라서 FOB의 40%가 실제 손실액", 1)
    ])

    add_formula_slide(prs, "FOB Cost Impact 계산",
        "손실 비용 = B-Grade 수량 × FOB 가격 × 40%",
        [
            "B-Grade 수량: 발생한 불량품 수량",
            "FOB 가격: 해당 모델의 FOB 단가",
            "40%: B-Grade 손실 비율 (회사 정책)"
        ],
        [
            "예시: ULTRABOOST 모델",
            "• B-Grade 수량: 100 켤레",
            "• FOB 가격: $50",
            "• 손실 비용 = 100 × $50 × 40% = $2,000"
        ]
    )

    add_content_slide(prs, "FOB Cost Report 구성 요소", [
        "1. 요약 카드",
        ("연간 총 손실액, 총 B-Grade 수량, 평균 손실 비용", 1),
        "",
        "2. 월별 테이블",
        ("월별 B-Grade 수량, 비용, 누적 금액", 1),
        "",
        "3. Cumulative Trend 차트",
        ("월별 누적 손실 비용 추이 (선 그래프)", 1),
        "",
        "4. Cost by Building 차트",
        ("Building별 손실 비용 비교 (막대 그래프)", 1),
        ("어느 Building에서 손실이 큰지 파악", 1)
    ])

    # ========== 8. Pareto Analysis ==========
    add_section_slide(prs, "Pareto Analysis", "📈")

    add_content_slide(prs, "Pareto Analysis란?", [
        "불량 유형별 발생 빈도를 분석하는 페이지입니다.",
        "",
        "파레토 법칙 (80/20 법칙):",
        ("전체 불량의 80%는 상위 20%의 불량 유형에서 발생", 1),
        ("→ 상위 몇 개 불량만 집중 개선하면 효과적!", 1),
        "",
        "왜 필요한가?",
        ("'어떤 불량을 먼저 개선해야 하는가?'에 대한 답", 1),
        ("제한된 자원으로 최대 효과를 내기 위한 우선순위 결정", 1),
        "",
        "예시:",
        ("Top 3 불량이 전체의 60% 차지", 1),
        ("→ 이 3가지만 개선해도 불량 60% 감소 가능!", 1)
    ])

    add_content_slide(prs, "Pareto Chart 읽는 방법", [
        "막대 그래프 (왼쪽 Y축):",
        ("각 불량 유형별 발생 수량", 1),
        ("높을수록 많이 발생한 불량", 1),
        "",
        "선 그래프 (오른쪽 Y축):",
        ("누적 비율 (%)", 1),
        ("80% 선까지의 불량 유형이 핵심 개선 대상", 1),
        "",
        "CTQ Breakdown:",
        ("Durability / Appearance / COLOR 비율", 1),
        "",
        "실무 활용:",
        ("'이번 달 BROKEN STITCHING이 35% → 봉제 공정 점검 필요'", 1)
    ])

    # ========== 9. Line Heatmap ==========
    add_section_slide(prs, "Line Heatmap", "🗺️")

    add_content_slide(prs, "Line Heatmap이란?", [
        "라인별 주간 B-Grade 비율을 색상으로 시각화한 페이지입니다.",
        "",
        "왜 필요한가?",
        ("88개 라인 중 어느 라인이 문제인지 한눈에 파악", 1),
        ("시간에 따른 라인별 추이 확인", 1),
        ("특정 라인의 지속적인 문제 패턴 발견", 1),
        "",
        "구조:",
        ("행(Row): 라인 (ASC 01-1 ~ ASC 11-2)", 1),
        ("열(Column): 주차 (W1 ~ W52)", 1),
        ("셀 색상: B-Grade 비율에 따른 색상", 1)
    ])

    add_content_slide(prs, "Heatmap 색상 해석", [
        "⬜ 회색: 데이터 없음",
        ("해당 주에 생산 또는 B-Grade 기록 없음", 1),
        "",
        "🟩 초록색: Good (< 0.05%)",
        ("목표보다 훨씬 양호한 상태", 1),
        "",
        "🟨 노란색: Warning (0.05% ~ 0.10%)",
        ("목표 근처, 주의 필요", 1),
        "",
        "🟥 빨간색: Critical (> 0.10%)",
        ("목표 초과, 개선 필요", 1),
        "",
        "활용 예시:",
        ("'ASC 05-2 라인이 3주 연속 빨간색 → 해당 라인 집중 점검'", 1)
    ])

    # ========== 10. Report Generator ==========
    add_section_slide(prs, "Report Generator", "📋")

    add_content_slide(prs, "Report Generator란?", [
        "주간/월간 종합 리포트를 자동 생성하는 페이지입니다.",
        "",
        "왜 필요한가?",
        ("정기 보고서 작성 시간 단축", 1),
        ("일관된 형식의 리포트 자동 생성", 1),
        ("Excel로 다운로드하여 추가 편집 가능", 1),
        "",
        "리포트 종류:",
        ("Weekly Report: 주간 종합 리포트", 1),
        ("Monthly Report: 월간 종합 리포트", 1),
        "",
        "포함 내용:",
        ("기간별 B-Grade 현황, Building별 비교, Top 불량 유형", 1)
    ])

    add_content_slide(prs, "Report Generator 사용 방법", [
        "1. Report Type 선택",
        ("Weekly 또는 Monthly", 1),
        "",
        "2. Year 선택",
        ("리포트 대상 연도", 1),
        "",
        "3. Week/Month 선택",
        ("Weekly: 주차 선택 (W1~W52)", 1),
        ("Monthly: 월 선택 (1월~12월)", 1),
        "",
        "4. Report Language 선택",
        ("EN (영어) / VI (베트남어) / KR (한국어)", 1),
        "",
        "5. Buildings 선택",
        ("분석 대상 Building 선택 (복수 선택 가능)", 1),
        "",
        "6. Generate Report → 미리보기 → Excel 다운로드"
    ])

    # ========== 11. Model Management ==========
    add_section_slide(prs, "Model Management", "⚙️")

    add_content_slide(prs, "Model Management란?", [
        "시스템에서 사용하는 모델 정보를 관리하는 페이지입니다.",
        "",
        "왜 필요한가?",
        ("새 모델 생산 시 시스템에 등록 필요", 1),
        ("모델별 FOB 가격 관리 → 정확한 비용 계산", 1),
        ("단종 모델 비활성화 → 입력 시 혼란 방지", 1),
        "",
        "관리 항목:",
        ("Model Name: 모델명", 1),
        ("Season: 시즌 (FW26, SS26 등)", 1),
        ("FOB Price: FOB 가격", 1),
        ("Active: 활성화 여부", 1)
    ], tip="비활성화된 모델은 B-Grade 입력 시 선택 목록에 표시되지 않습니다")

    add_content_slide(prs, "Model Management 기능", [
        "검색",
        ("모델명으로 빠른 검색", 1),
        "",
        "추가 (+ Add Model)",
        ("새 모델 등록", 1),
        ("Model Name, Season, FOB Price, Active 입력", 1),
        "",
        "수정 (Edit)",
        ("기존 모델 정보 수정", 1),
        ("FOB 가격 변경 등", 1),
        "",
        "비활성화 (Deactivate)",
        ("삭제 대신 비활성화 권장", 1),
        ("과거 데이터 보존하면서 입력 목록에서 제외", 1)
    ])

    # ========== 역할별 가이드 ==========
    add_section_slide(prs, "역할별 사용 가이드", "👥")

    add_table_slide(prs, "역할별 주요 사용 기능",
        ["역할", "주요 기능", "사용 빈도", "권장 언어"],
        [
            ["QC 검사원", "B-Grade Entry", "하루 수십 회", "🇻🇳 베트남어"],
            ["생산 감독자", "Production Scan, Dashboard", "하루 2-4회", "🇻🇳 베트남어"],
            ["품질 매니저", "Dashboard, Reports, Analytics", "지속적", "🇺🇸 영어"],
            ["공장장", "Dashboard, Cost Report", "하루 1-2회", "🇰🇷 한국어"],
            ["시스템 관리자", "Model Management", "주 1-2회", "🇺🇸 영어"]
        ]
    )

    # ========== 문제 해결 ==========
    add_section_slide(prs, "문제 해결", "🔧")

    add_table_slide(prs, "일반적인 문제와 해결 방법",
        ["증상", "원인", "해결 방법"],
        [
            ["로그인 실패", "잘못된 이메일/비밀번호", "계정 정보 확인, 관리자 문의"],
            ["저장 실패", "필수 항목 누락", "* 표시된 필드 모두 입력"],
            ["모델 목록 비어있음", "모델 미등록", "Model Management에서 추가"],
            ["KPI 표시 안됨", "Production Scan 미입력", "당일 생산 수량 입력"],
            ["페이지 느림", "브라우저 캐시", "Ctrl+F5로 새로고침"],
            ["Excel 다운로드 안됨", "팝업 차단", "브라우저 팝업 허용 설정"]
        ]
    )

    add_content_slide(prs, "자주 묻는 질문 (FAQ)", [
        "Q: Production Scan을 입력하지 않으면?",
        ("A: B-Grade %가 계산되지 않아 Dashboard KPI가 표시되지 않습니다.", 1),
        "",
        "Q: 어제 데이터를 오늘 입력해도 되나요?",
        ("A: 네, Date 필드에서 어제 날짜를 선택하면 됩니다.", 1),
        "",
        "Q: 잘못 입력한 데이터를 수정하려면?",
        ("A: Daily Report에서 해당 데이터를 찾아 수정 가능합니다.", 1),
        "",
        "Q: 새 모델이 목록에 없으면?",
        ("A: Model Management에서 새 모델을 먼저 등록하세요.", 1)
    ])

    # ========== 마무리 ==========
    add_title_slide(prs,
        "감사합니다",
        "HWK Vietnam Quality Team",
        "문의: 품질관리팀 | 버전: 2.0 | 2026년 3월")

    # 저장
    output_path = "/Users/ksmoon/Downloads/b-grade/hwk-bgrade-system/docs/manual/HWK_BGrade_Manual_Detailed_KR.pptx"
    prs.save(output_path)
    print(f"상세 매뉴얼 PPTX 생성 완료: {output_path}")
    return output_path

if __name__ == "__main__":
    create_detailed_manual()
