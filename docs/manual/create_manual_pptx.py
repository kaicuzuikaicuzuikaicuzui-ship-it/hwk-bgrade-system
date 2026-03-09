#!/usr/bin/env python3
"""
HWK B-Grade System 사용자 매뉴얼 PPTX 생성 스크립트
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# 색상 정의
ADIDAS_GREEN = RGBColor(0x00, 0xAA, 0x55)
DARK_GRAY = RGBColor(0x1F, 0x29, 0x37)
LIGHT_GRAY = RGBColor(0xF3, 0xF4, 0xF6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = RGBColor(0xEF, 0x44, 0x44)
YELLOW = RGBColor(0xF5, 0x9E, 0x0B)

def add_title_slide(prs, title, subtitle):
    """표지 슬라이드 추가"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # 배경색
    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    background.fill.solid()
    background.fill.fore_color.rgb = DARK_GRAY
    background.line.fill.background()

    # 로고 영역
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

    # 제목
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(44)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 부제목
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(0.5))
    tf = subtitle_box.text_frame
    tf.paragraphs[0].text = subtitle
    tf.paragraphs[0].font.size = Pt(20)
    tf.paragraphs[0].font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 하단 정보
    footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.5))
    tf = footer_box.text_frame
    tf.paragraphs[0].text = "HWK Vietnam - Adidas Manufacturing Partner | 2026"
    tf.paragraphs[0].font.size = Pt(12)
    tf.paragraphs[0].font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    return slide

def add_section_slide(prs, title, icon=""):
    """섹션 구분 슬라이드"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # 배경
    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    background.fill.solid()
    background.fill.fore_color.rgb = ADIDAS_GREEN
    background.line.fill.background()

    # 제목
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
    """내용 슬라이드 추가"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # 헤더 바
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_GRAY
    header.line.fill.background()

    # 제목
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(28)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE

    # 내용
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    tf = content_box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(content_items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        if isinstance(item, tuple):
            # (텍스트, 들여쓰기 레벨)
            text, level = item
            p.text = text
            p.level = level
        else:
            p.text = f"• {item}"

        p.font.size = Pt(18)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(8)

    # 노트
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
    """테이블 슬라이드 추가"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # 헤더 바
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = DARK_GRAY
    header.line.fill.background()

    # 제목
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    tf.paragraphs[0].text = title
    tf.paragraphs[0].font.size = Pt(28)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = WHITE

    # 테이블
    cols = len(headers)
    table_rows = len(rows) + 1  # 헤더 포함

    table_width = Inches(9)
    table_height = Inches(0.4 * table_rows)
    left = Inches(0.5)
    top = Inches(1.6)

    table = slide.shapes.add_table(table_rows, cols, left, top, table_width, table_height).table

    # 열 너비 설정
    col_width = table_width / cols
    for i in range(cols):
        table.columns[i].width = int(col_width)

    # 헤더 행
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

    # 데이터 행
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
    """매뉴얼 PPTX 생성"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # 1. 표지
    add_title_slide(prs, "B-GRADE SYSTEM", "사용자 매뉴얼 v2.0")

    # 2. 목차
    add_content_slide(prs, "목차", [
        "1. 시스템 소개",
        "2. 로그인",
        "3. 대시보드",
        "4. 데이터 입력 (B-Grade / Production Scan)",
        "5. 리포트 (Daily / Cost / Repacking)",
        "6. 분석 (Pareto / Model / Heatmap)",
        "7. 리포트 생성",
        "8. 관리 기능 (Model Management)",
        "9. 다국어 지원",
        "10. 문제 해결"
    ])

    # 3. 시스템 소개 섹션
    add_section_slide(prs, "시스템 소개", "📋")

    add_content_slide(prs, "HWK B-Grade System 개요", [
        "화성 라치아(HWK Vietnam) 공장의 B-Grade 신발 불량 관리 시스템",
        "Adidas 제조 파트너를 위한 품질 관리 솔루션",
        "실시간 KPI 모니터링 및 분석 기능 제공",
        "다국어 지원: English, Tiếng Việt, 한국어"
    ], "웹사이트: https://b-grade-27c8d.web.app")

    add_table_slide(prs, "핵심 지표",
        ["항목", "값", "설명"],
        [
            ["목표 KPI", "0.10%", "B-Grade Rate 목표"],
            ["FOB 영향", "40%", "B-Grade 1켤레당 손실 비율"],
            ["Building", "4개", "RG A, RG B, RG C, RG D"],
            ["Line", "88개", "Building당 22개 라인"],
            ["불량 유형", "36개", "표준 불량 코드"]
        ]
    )

    # 4. 로그인 섹션
    add_section_slide(prs, "로그인", "🔐")

    add_content_slide(prs, "로그인 방법", [
        "1. 웹 브라우저에서 시스템 URL 접속",
        "2. 이메일 주소 입력 (회사 이메일)",
        "3. 비밀번호 입력",
        "4. 'Sign In' 버튼 클릭",
        "",
        "언어 선택 (우측 상단):",
        ("🇺🇸 EN - English", 1),
        ("🇻🇳 VI - Tiếng Việt", 1),
        ("🇰🇷 KR - 한국어", 1)
    ])

    # 5. 대시보드 섹션
    add_section_slide(prs, "대시보드", "📊")

    add_content_slide(prs, "대시보드 KPI 카드", [
        "TODAY'S B-GRADE: 오늘 입력된 B-Grade 수량",
        "THIS WEEK %: 금주 B-Grade 비율",
        "THIS MONTH %: 이번 달 B-Grade 비율 + 달성률",
        "MTD FOB COST: 월간 누적 FOB 손실 비용",
        "",
        "색상 기준:",
        ("초록: ≤0.10% (Good)", 1),
        ("노랑: 0.10~0.15% (Warning)", 1),
        ("빨강: >0.15% (Critical)", 1)
    ], "대시보드는 5분마다 자동 새로고침됩니다")

    # 6. B-Grade 입력 섹션
    add_section_slide(prs, "B-Grade 입력", "✏️")

    add_content_slide(prs, "B-Grade 입력 방법", [
        "Step 1: 기본 정보 선택",
        ("Date: 불량 발생 날짜", 1),
        ("Building: RG A / B / C / D 선택", 1),
        ("Line: 라인 선택 (ASC 01-1 ~ 11-2)", 1),
        "",
        "Step 2: 불량 상세 정보 입력",
        ("Model, Quantity, Defect Name 필수(*)", 1),
        ("FOB Price 입력 → 40% Cost 자동 계산", 1),
        "",
        "Step 3: 저장",
        ("+ Add Row: 추가 행 입력", 1),
        ("Save All Entries: 일괄 저장", 1)
    ])

    add_table_slide(prs, "입력 필드 설명",
        ["필드", "필수", "설명"],
        [
            ["Model", "✅", "모델명 선택"],
            ["Quantity", "✅", "불량 수량"],
            ["Defect Name", "✅", "36개 불량 유형 중 선택"],
            ["FOB Price", "✅", "FOB 가격 입력"],
            ["Decision", "-", "CAN NOT REPAIR / CAN REPAIR / REPACKING"],
            ["Issue Part", "-", "불량 부위 (UPPER, BOTTOM 등)"],
            ["PIC", "-", "담당 부서"],
            ["Root Cause", "-", "불량 원인"]
        ]
    )

    # 7. Production Scan 입력
    add_content_slide(prs, "Production Scan 입력", [
        "일일 생산 수량을 입력하는 페이지",
        "",
        "입력 방법:",
        ("1. Date: 생산 날짜 선택", 1),
        ("2. Building: Building 선택", 1),
        ("3. Production Scan Qty: 총 생산 수량 입력", 1),
        ("4. Save Scan: 저장", 1),
        "",
        "B-Grade % 계산 공식:",
        ("B-Grade % = (B-Grade Qty ÷ Production Qty) × 100", 1)
    ], "목표 KPI: ≤ 0.10%")

    # 8. 리포트 섹션
    add_section_slide(prs, "리포트", "📄")

    add_content_slide(prs, "Daily Report (일일 리포트)", [
        "B-Grade 입력 내역 조회 및 내보내기",
        "",
        "필터 옵션:",
        ("From Date / To Date: 기간 선택", 1),
        ("Building: Building 선택", 1),
        ("Model: 모델명 검색", 1),
        "",
        "기능:",
        ("정렬: 컬럼 헤더 클릭", 1),
        ("CSV 다운로드: CSV 형식 내보내기", 1),
        ("Excel 다운로드: XLSX 형식 내보내기", 1)
    ])

    add_content_slide(prs, "FOB Cost Report (비용 리포트)", [
        "월별 FOB 손실 비용 분석",
        "",
        "FOB Cost Impact 공식:",
        ("Cost Impact = B-Grade Qty × FOB Price × 40%", 1),
        "",
        "구성 요소:",
        ("요약 카드: 연간 총 손실, 총 B-Grade, 평균 비용", 1),
        ("월별 테이블: 월별 수량, 비용, 누적", 1),
        ("Cumulative Trend: 누적 비용 추이 차트", 1),
        ("Cost by Building: Building별 비용 비교 차트", 1)
    ])

    # 9. 분석 섹션
    add_section_slide(prs, "분석", "📈")

    add_content_slide(prs, "Pareto Analysis (파레토 분석)", [
        "불량 유형별 파레토 분석 (80/20 법칙)",
        "",
        "차트 구성:",
        ("Defect Pareto Chart: 불량 유형별 수량 + 누적 비율", 1),
        ("CTQ Breakdown: CTQ 카테고리별 분포", 1),
        ("  - Durability (내구성)", 2),
        ("  - Appearance (외관)", 2),
        ("  - COLOR (색상)", 2),
        ("Root Cause Analysis: 원인별 분포", 1),
        "",
        "Key Insight: 상위 3개 불량이 전체 불량에서 차지하는 비율"
    ])

    add_content_slide(prs, "Line Heatmap (라인 히트맵)", [
        "라인별 주간 B-Grade 비율 시각화",
        "",
        "색상 범례:",
        ("회색: 데이터 없음", 1),
        ("초록: < 0.05% (Good)", 1),
        ("노랑: 0.05% ~ 0.10% (Warning)", 1),
        ("빨강: > 0.10% (Critical)", 1),
        "",
        "구조:",
        ("행: 라인 (ASC 01-1 ~ ASC 11-2)", 1),
        ("열: 주차 (W1 ~ W52)", 1)
    ])

    # 10. 리포트 생성 섹션
    add_section_slide(prs, "리포트 생성", "📋")

    add_content_slide(prs, "Report Generator", [
        "주간/월간 리포트 자동 생성",
        "",
        "설정 옵션:",
        ("Report Type: Weekly / Monthly", 1),
        ("Year: 연도 선택", 1),
        ("Week/Month: 주차 또는 월 선택", 1),
        ("Report Language: EN / VI / KR", 1),
        ("Buildings: 분석 대상 Building 선택", 1),
        "",
        "출력:",
        ("Generate Report → 미리보기 → Excel 다운로드", 1)
    ])

    # 11. 관리 기능 섹션
    add_section_slide(prs, "관리 기능", "⚙️")

    add_content_slide(prs, "Model Management (모델 관리)", [
        "모델 마스터 데이터 관리",
        "",
        "기능:",
        ("검색: 모델명으로 빠른 검색", 1),
        ("추가: + Add Model 버튼", 1),
        ("수정: Edit 버튼", 1),
        ("비활성화: Deactivate (삭제 대신 권장)", 1),
        "",
        "입력 필드:",
        ("Model Name: 모델명", 1),
        ("Season: 시즌 (FW26, SS26 등)", 1),
        ("FOB Price: FOB 가격", 1),
        ("Active: 활성화 여부", 1)
    ], "비활성화된 모델은 B-Grade 입력 시 선택 불가")

    # 12. 다국어 지원
    add_section_slide(prs, "다국어 지원", "🌐")

    add_table_slide(prs, "역할별 권장 언어",
        ["역할", "권장 언어", "사용 빈도"],
        [
            ["품질 검사원 (QC Staff)", "🇻🇳 베트남어", "하루 수십 회"],
            ["생산 감독자", "🇻🇳 베트남어 / 🇺🇸 영어", "하루 2-4회"],
            ["품질 매니저", "🇺🇸 영어 / 🇰🇷 한국어", "지속적"],
            ["공장장", "🇰🇷 한국어", "하루 1-2회"],
            ["시스템 관리자", "🇺🇸 영어", "주 1-2회"]
        ]
    )

    # 13. 문제 해결
    add_section_slide(prs, "문제 해결", "🔧")

    add_table_slide(prs, "일반적인 문제 해결",
        ["증상", "원인", "해결 방법"],
        [
            ["로그인 실패", "잘못된 계정 정보", "이메일/비밀번호 확인"],
            ["저장 실패", "필수 항목 누락", "* 표시 필드 확인"],
            ["모델 목록 없음", "모델 미등록", "Model Management에서 추가"],
            ["페이지 느림", "캐시 문제", "Ctrl+F5 새로고침"],
            ["Excel 다운로드 실패", "팝업 차단", "팝업 허용 설정"]
        ]
    )

    # 14. 마무리
    add_title_slide(prs, "감사합니다", "HWK Vietnam Quality Team")

    # 저장
    output_path = "/Users/ksmoon/Downloads/b-grade/hwk-bgrade-system/docs/manual/HWK_BGrade_System_Manual_KR.pptx"
    prs.save(output_path)
    print(f"PPTX 파일 생성 완료: {output_path}")
    return output_path

if __name__ == "__main__":
    create_manual_pptx()
