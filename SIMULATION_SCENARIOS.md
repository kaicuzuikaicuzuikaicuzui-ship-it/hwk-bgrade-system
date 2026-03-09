# HWK B-Grade System - User Simulation Scenarios

## User Roles & Responsibilities

### 1. Quality Inspector (QC Staff) - 품질 검사원
**위치**: 각 생산 라인 (RG A~D, ASC 01-1 ~ 11-2)
**언어**: Vietnamese (VI) 주로 사용
**사용 빈도**: 하루 수십 회 입력

**주요 업무**:
- B-Grade 불량 발생 시 즉시 데이터 입력
- 불량 유형, 원인, 담당자 기록
- 라인별 불량 현황 모니터링

**접근 페이지**:
- `/entry` - B-Grade 입력 (주 사용)
- `/dashboard` - 현황 확인

---

### 2. Production Supervisor (생산 감독자)
**위치**: 각 Building 관리 사무실
**언어**: Vietnamese (VI) / English (EN)
**사용 빈도**: 하루 2-4회 (오전/오후/야간 교대)

**주요 업무**:
- 일일 생산 스캔 수량 입력
- 라인별 B-Grade 비율 모니터링
- 문제 라인 조기 발견

**접근 페이지**:
- `/scan-entry` - 스캔 입력 (주 사용)
- `/dashboard` - KPI 확인
- `/analytics/lines` - 라인 히트맵

---

### 3. Quality Manager (품질 매니저)
**위치**: 품질 관리 사무실
**언어**: English (EN) / Korean (KR)
**사용 빈도**: 지속적 모니터링, 주 1회 리포트

**주요 업무**:
- 실시간 KPI 모니터링
- 파레토 분석으로 주요 불량 파악
- 주간/월간 리포트 생성
- 모델별 성능 분석
- 개선 활동 추적

**접근 페이지**:
- `/dashboard` - 실시간 모니터링
- `/analytics/pareto` - 파레토 분석
- `/analytics/models` - 모델 성능
- `/report/daily` - 일일 리포트
- `/reports/generate` - 리포트 생성

---

### 4. Factory Manager (공장장)
**위치**: 공장 관리 본부
**언어**: Korean (KR) / English (EN)
**사용 빈도**: 하루 1-2회 확인, 주간 회의

**주요 업무**:
- 전체 공장 KPI 확인
- 비용 영향 분석
- 경영진 보고용 데이터 확인
- Building 간 비교

**접근 페이지**:
- `/dashboard` - KPI 대시보드
- `/report/cost` - 비용 리포트
- `/reports/generate` - Excel 출력

---

### 5. System Admin (시스템 관리자)
**위치**: IT 부서
**언어**: English (EN) / Korean (KR)
**사용 빈도**: 주 1-2회, 필요시

**주요 업무**:
- 신규 모델 등록
- 모델 FOB 가격 관리
- 시스템 설정

**접근 페이지**:
- `/admin/models` - 모델 관리
- `/admin/import` - 데이터 임포트

---

## Simulation Scenarios

### Scenario 1: Morning Shift Start (오전 교대 시작)
**Actor**: Quality Inspector (QC Staff)
**Time**: 08:00 AM
**Condition**: 새로운 생산일 시작

**Steps**:
1. 로그인 (VI 언어 선택)
2. Dashboard에서 어제 현황 확인
3. B-Grade Entry 페이지 이동
4. 날짜, Building (RG A), Line (ASC 02-1) 선택
5. 첫 불량 발견 → 데이터 입력
   - Model: TENSAUR SPORT LITE K
   - Defect: BROKEN STITCHING
   - Qty: 2
   - FOB: $12.50
6. 추가 불량 발견 → Row 추가, 입력
7. 일괄 저장

**Expected Result**:
- 저장 성공 Toast 표시
- Dashboard에 실시간 반영

---

### Scenario 2: High B-Grade Alert (KPI 초과 알림)
**Actor**: Quality Manager
**Time**: 14:30 PM
**Condition**: RG B Building이 0.15% 초과

**Steps**:
1. Dashboard 자동 새로고침 (5분 간격)
2. Alert Banner 확인 - "RG B: 0.162% - Critical!"
3. Toast 알림 확인
4. Building Summary에서 RG B 상세 확인
5. Pareto Analysis로 이동
6. Building: RG B 필터 적용
7. Top 3 불량 원인 파악
8. Root Cause 분석
9. 개선 액션 결정

**Expected Result**:
- 실시간 알림 작동
- 빠른 원인 분석 가능

---

### Scenario 3: Daily Production Scan Entry (일일 스캔 입력)
**Actor**: Production Supervisor
**Time**: 17:00 PM (교대 종료)
**Condition**: 오늘 생산 완료

**Steps**:
1. Scan Entry 페이지 이동
2. 오늘 날짜 확인
3. Building: RG C 선택
4. Production Qty: 15,420 입력
5. Preview 확인:
   - B-Grade Qty 자동 표시 (from entries)
   - % 계산 및 색상 표시
6. 저장

**Expected Result**:
- B-Grade % 실시간 계산
- Dashboard KPI 업데이트

---

### Scenario 4: Weekly Report Generation (주간 리포트)
**Actor**: Quality Manager
**Time**: 금요일 16:00 PM
**Condition**: 주간 회의 준비

**Steps**:
1. Report Generator 이동
2. Report Type: Weekly 선택
3. Year: 2026, Week: W10 선택
4. Buildings: All 선택
5. Generate Report 클릭
6. Preview 확인:
   - Summary 통계
   - Building별 분석
   - Top Defects
7. Excel Export 클릭
8. 파일 다운로드 확인

**Expected Result**:
- 완전한 주간 리포트 생성
- Excel 파일 다운로드

---

### Scenario 5: New Model Registration (신규 모델 등록)
**Actor**: System Admin
**Time**: 필요시
**Condition**: 신규 모델 생산 시작

**Steps**:
1. Model Management 이동
2. Add Model 버튼 클릭
3. 정보 입력:
   - Name: SUPERSTAR XLG W
   - Season: FW26
   - FOB Price: $28.50
   - Active: Yes
4. Create 클릭
5. 목록에서 확인

**Expected Result**:
- 모델 생성 성공
- B-Grade Entry에서 선택 가능

---

### Scenario 6: Bulk Data Entry (대량 입력)
**Actor**: Quality Inspector
**Time**: 점심 후 일괄 입력
**Condition**: 오전 중 수기 기록한 10건 입력

**Steps**:
1. B-Grade Entry 이동
2. 10개 Row 추가
3. 각 Row 입력 (다양한 모델, 불량)
4. 일괄 저장
5. 결과 확인

**Expected Issue**:
- 많은 Row 입력 시 스크롤 불편
- 저장 시간 지연
- 실패 시 전체 롤백

---

### Scenario 7: Multi-Language Usage (다국어 전환)
**Actor**: Mixed team (VN Inspector + KR Manager)
**Condition**: 함께 화면 보며 논의

**Steps**:
1. Inspector가 VI로 입력 화면 설명
2. Manager가 KR로 전환
3. 같은 데이터 확인
4. Dashboard에서 현황 논의

**Expected Issue**:
- 일부 번역 누락 가능
- Defect 이름 일관성

---

### Scenario 8: End of Month Cost Analysis (월말 비용 분석)
**Actor**: Factory Manager
**Time**: 월말
**Condition**: 경영진 보고 준비

**Steps**:
1. Cost Report 이동
2. Year: 2026, Month: March 선택
3. 전체 FOB Cost 확인
4. Building별 비용 비교
5. Model별 비용 상위 5개 확인
6. Excel Export
7. 전월 대비 비교

**Expected Issue**:
- 대용량 데이터 조회 시 성능
- 전월 비교 기능 부재

---

### Scenario 9: Line Performance Investigation (라인 성능 조사)
**Actor**: Production Supervisor
**Condition**: 특정 라인 문제 의심

**Steps**:
1. Line Heatmap 이동
2. Building: RG D 선택
3. 히트맵에서 고온(빨간색) 라인 확인
4. 해당 라인 클릭 → 상세 정보
5. 최근 불량 목록 확인
6. 개선 필요 여부 판단

**Expected Issue**:
- 라인 클릭 상세 기능 미구현 가능
- 히트맵 데이터 로딩 속도

---

### Scenario 10: Model Deactivation (모델 비활성화)
**Actor**: System Admin
**Condition**: 생산 종료 모델

**Steps**:
1. Model Management 이동
2. 해당 모델 찾기 (Search)
3. Edit 버튼 클릭
4. Active: No 설정
5. Update 클릭
6. Inactive Models 섹션에서 확인
7. B-Grade Entry에서 해당 모델 선택 불가 확인

**Expected Result**:
- 비활성화 성공
- Entry 폼에서 숨김 처리

---

## Edge Cases & Error Scenarios

### Error 1: Network Disconnection
**시나리오**: 입력 중 네트워크 끊김
**기대 동작**: 에러 Toast, 재시도 안내

### Error 2: Duplicate Entry
**시나리오**: 같은 데이터 중복 입력
**기대 동작**: 경고 또는 중복 체크

### Error 3: Invalid FOB Price
**시나리오**: 음수 또는 비정상 가격 입력
**기대 동작**: 유효성 검사 오류

### Error 4: Session Timeout
**시나리오**: 오랜 시간 방치 후 저장 시도
**기대 동작**: 재로그인 안내

### Error 5: Large Data Export
**시나리오**: 1년치 데이터 Excel 출력
**기대 동작**: 진행률 표시, 부분 실패 처리

---

## Implementation Checklist

- [x] Scenario 1: Basic Entry - ✅ 테스트 완료
- [x] Scenario 2: Alert System - ✅ 테스트 완료
- [x] Scenario 3: Scan Entry - ✅ 테스트 완료
- [x] Scenario 4: Report Generation - ✅ 테스트 완료
- [x] Scenario 5: Model Management - ✅ 테스트 완료
- [x] Scenario 6: Bulk Entry - ✅ 스크롤 개선 완료
- [x] Scenario 7: Multi-Language - ✅ 번역 추가 완료
- [x] Scenario 8: Cost Analysis - ✅ 차트 수정 완료
- [x] Scenario 9: Line Heatmap - ✅ 기능 검증 완료
- [x] Scenario 10: Model Lifecycle - ✅ 테스트 완료

---

## Completed Fixes (2026-03-09)

| Issue | Fix | Status |
|-------|-----|--------|
| CostReport 차트 오류 | Cell 컴포넌트 추가 | ✅ |
| RepackingTracker 피드백 | Toast 알림 추가 | ✅ |
| ModelPerformance key 경고 | Fragment key 추가 | ✅ |
| DailyReport Excel 출력 | exportUtils 연동 | ✅ |
| BGradeEntry 스크롤 | 고정 헤더, max-height 추가 | ✅ |
| 번역 누락 | 15개 키 추가 (EN/VI/KR) | ✅ |

---

## Remaining Improvements (Future)

1. **Medium**: 전월 비교 기능 추가
2. **Medium**: 라인 상세 클릭 → 상세 모달
3. **Low**: 다크 모드 지원
4. **Low**: 키보드 단축키
5. **Low**: 데이터 임포트 기능 구현

