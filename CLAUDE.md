# HWK B-Grade Management System

## Communication Rules

- **모든 대화는 한국어로 진행한다** (코드와 변수명은 영어 유지)
- 기술 용어는 영어 원문 병기 가능 (예: "빌드(build) 성공")

---

## Project Overview

**Purpose**: 화성 라치아 (HWK Vietnam) 공장의 B-Grade 신발 불량 관리 시스템
**Industry**: Adidas 신발 제조 품질 관리
**Location**: Vietnam (Rach Gia)

### Key Metrics
- **Target KPI**: 0.10% B-Grade Rate
- **FOB Impact**: 40% of FOB Price per B-Grade pair
- **Buildings**: RG A, RG B, RG C, RG D (4개 공장)
- **Lines**: 각 공장당 22개 라인 (ASC 01-1 ~ ASC 11-2)
- **Defects**: 36개 표준 불량 유형

---

## Tech Stack

| Category | Technology | Version |
|----------|------------|---------|
| Frontend | React | 19.2.0 |
| Build | Vite | 7.3.1 |
| Database | Firebase Firestore | 12.10.0 |
| Auth | Firebase Authentication | - |
| Hosting | Firebase Hosting | - |
| Styling | Tailwind CSS | 3.4.19 |
| Charts | Recharts | 3.8.0 |
| Icons | Lucide React | 0.577.0 |
| Forms | React Hook Form | 7.71.2 |
| Routing | React Router DOM | 7.13.1 |
| Date | date-fns | 4.1.0 |
| UI | Headless UI | 2.2.9 |

---

## Project Structure

```
hwk-bgrade-system/
├── src/
│   ├── App.jsx                    # 메인 앱 라우팅
│   ├── main.jsx                   # 엔트리 포인트
│   ├── index.css                  # 글로벌 스타일 (Tailwind)
│   │
│   ├── data/
│   │   ├── defectMaster.js        # 36개 불량 유형 마스터
│   │   └── constants.js           # 시스템 상수 (빌딩, 라인, 결정 등)
│   │
│   ├── services/
│   │   ├── firebase.js            # Firebase 초기화
│   │   └── firestore.js           # Firestore CRUD 함수
│   │
│   ├── contexts/
│   │   └── LanguageContext.jsx    # 다국어 지원 (EN/VI/KR)
│   │
│   ├── components/
│   │   ├── layout/
│   │   │   ├── Layout.jsx         # 메인 레이아웃
│   │   │   ├── Sidebar.jsx        # 네비게이션 사이드바
│   │   │   └── Header.jsx         # 헤더 (언어 토글, 로그아웃)
│   │   └── common/
│   │       ├── KPICard.jsx        # KPI 카드 컴포넌트
│   │       └── LoadingSpinner.jsx # 로딩 스피너
│   │
│   └── pages/
│       ├── auth/
│       │   └── Login.jsx          # 로그인 페이지
│       ├── dashboard/
│       │   └── Dashboard.jsx      # 대시보드 (KPI + 차트)
│       ├── entry/
│       │   ├── BGradeEntry.jsx    # B-Grade 입력 폼
│       │   └── ScanEntry.jsx      # 생산 스캔 입력
│       ├── reports/
│       │   ├── DailyReport.jsx    # 일일 리포트
│       │   ├── CostReport.jsx     # 비용 리포트
│       │   └── RepackingTracker.jsx # 리패킹 추적
│       └── analytics/
│           ├── ParetoAnalysis.jsx # 파레토 분석
│           ├── ModelPerformance.jsx # 모델별 성능
│           └── LineHeatmap.jsx    # 라인별 히트맵
│
├── firebase.json                  # Firebase 호스팅 설정
├── firestore.rules               # Firestore 보안 규칙
├── firestore.indexes.json        # Firestore 인덱스
├── .firebaserc                   # Firebase 프로젝트 ID
├── .env                          # 환경 변수 (Firebase 설정)
├── tailwind.config.js            # Tailwind 설정
├── vite.config.js                # Vite 설정
└── package.json                  # 의존성
```

---

## Firebase Configuration

### Project Info
- **Project ID**: `b-grade-27c8d`
- **Hosting URL**: https://b-grade-27c8d.web.app
- **Region**: asia-southeast1 (Singapore)

### Collections
```
firestore/
├── bgrade_entries/          # B-Grade 입력 데이터
│   ├── date (timestamp)
│   ├── building (string)
│   ├── line (string)
│   ├── modelCode (string)
│   ├── defectNo (number)
│   ├── quantity (number)
│   ├── decision (string)
│   ├── issuePart (string)
│   ├── pic (string)
│   ├── foundFrom (string)
│   └── rootCause (string)
│
├── daily_scans/             # 일일 생산 스캔
│   ├── date (timestamp)
│   ├── building (string)
│   ├── line (string)
│   └── scanQty (number)
│
└── models_master/           # 모델 마스터
    ├── modelCode (string)
    ├── modelName (string)
    ├── season (string)
    ├── fobPrice (number)
    └── isActive (boolean)
```

### Environment Variables
```
VITE_FIREBASE_API_KEY=
VITE_FIREBASE_AUTH_DOMAIN=
VITE_FIREBASE_PROJECT_ID=
VITE_FIREBASE_STORAGE_BUCKET=
VITE_FIREBASE_MESSAGING_SENDER_ID=
VITE_FIREBASE_APP_ID=
```

---

## Key Features

### 1. Dashboard
- 4개 KPI 카드 (총 B-Grade, 비율, 목표 달성, 비용 영향)
- 주간 트렌드 차트 (Line Chart)
- 빌딩별 분포 (Pie Chart)
- CTQ별 분포 (Bar Chart)
- 최근 입력 목록

### 2. Data Entry
- **B-Grade Entry**: 테이블 기반 불량 입력 (여러 건 동시 입력)
- **Scan Entry**: 일일 생산 수량 입력

### 3. Reports
- **Daily Report**: 일별 B-Grade 현황
- **Cost Report**: FOB 비용 영향 분석
- **Repacking Tracker**: 리패킹 진행 추적

### 4. Analytics
- **Pareto Analysis**: 불량 유형별 파레토 차트
- **Model Performance**: 모델별 B-Grade 비율
- **Line Heatmap**: 라인별 불량 히트맵

### 5. Multi-language Support
- English (EN)
- Vietnamese (VI)
- Korean (KR)

---

## Development Commands

```bash
# 개발 서버 실행
npm run dev

# 프로덕션 빌드
npm run build

# 빌드 미리보기
npm run preview

# Firebase 배포 (호스팅)
npm run deploy

# Firebase 규칙만 배포
npm run deploy:rules

# 린트 검사
npm run lint
```

---

## Defect Categories (CTQ)

| CTQ | 한국어 | Count |
|-----|--------|-------|
| Durability | 내구성 | 9개 |
| Appearance | 외관 | 26개 |
| COLOR | 색상 | 1개 |

### Top 10 Common Defects
1. BROKEN STITCHING (봉제 끊어짐)
2. POOR STITCHING (봉제 불량)
3. MATERIAL DAMAGED (자재 손상)
4. DIRTY (오염)
5. WRINKLE (주름)
6. CROOKED TOE (토우 기울어짐)
7. POOR ATTACHING (접착 불량)
8. DIFFERENT COLORS (색상 차이)
9. YELLOWING (황변)
10. OVER CEMENT (접착제 과다)

---

## Agent Team Structure

### 🏗️ Team Overview

이 프로젝트는 9명의 전문 AI 에이전트 팀이 협업하여 개발되었습니다.

```
┌─────────────────────────────────────────────────────────────┐
│                    HWK B-Grade Dev Team                     │
├─────────────────────────────────────────────────────────────┤
│  Phase 1: Core Development                                  │
│  🔷 Agent 1: Schema Architect    │  데이터 구조 및 스키마 설계 │
│  🔶 Agent 2: Data Entry Agent    │  폼 UI 및 입력 기능 개발   │
│  🔴 Agent 3: Dashboard Agent     │  대시보드 및 시각화 개발   │
│  🟢 Agent 4: Analytics Agent     │  분석 기능 및 리포트 개발  │
│  🟣 Agent 5: Integration Agent   │  시스템 통합 및 배포       │
├─────────────────────────────────────────────────────────────┤
│  Phase 2: Enhancement (v2.0)                                │
│  🟤 Agent 6: Schema Fixer        │  스키마 수정 및 데이터 무결성│
│  🟡 Agent 7: UX Designer         │  UI/UX 품질 개선           │
│  🔵 Agent 8: Report Generator    │  리포트 생성 및 Excel 출력 │
│  ⚫ Agent 9: Realtime Alert      │  실시간 KPI 알림 시스템    │
└─────────────────────────────────────────────────────────────┘
```

---

### 🔷 Agent 1: Schema Architect

**역할**: 데이터베이스 스키마 및 시스템 아키텍처 설계

**담당 영역**:
- Firestore 컬렉션 구조 설계
- 36개 불량 유형 마스터 데이터 정의
- 시스템 상수 및 설정 값 정의
- 다국어 데이터 구조 설계

**산출물**:
- `src/data/defectMaster.js` - 불량 마스터 (36개 항목, EN/VI/KR)
- `src/data/constants.js` - 시스템 상수 (빌딩, 라인, 결정 등)
- `firestore.rules` - 보안 규칙
- `firestore.indexes.json` - 인덱스 설정

**기술 스택**: Firestore, JavaScript

---

### 🔶 Agent 2: Data Entry Agent

**역할**: 데이터 입력 폼 및 CRUD 기능 개발

**담당 영역**:
- B-Grade 입력 폼 (테이블 기반)
- 생산 스캔 입력 폼
- Firestore CRUD 서비스
- 폼 검증 및 에러 처리

**산출물**:
- `src/pages/entry/BGradeEntry.jsx` - B-Grade 입력 페이지
- `src/pages/entry/ScanEntry.jsx` - 스캔 입력 페이지
- `src/services/firestore.js` - Firestore 서비스 함수
- React Hook Form 통합

**기술 스택**: React, React Hook Form, Firestore

---

### 🔴 Agent 3: Dashboard Agent

**역할**: 대시보드 UI 및 실시간 KPI 시각화

**담당 영역**:
- 메인 대시보드 레이아웃
- KPI 카드 컴포넌트
- 실시간 차트 (Recharts)
- 레이아웃 컴포넌트 (Sidebar, Header)

**산출물**:
- `src/pages/dashboard/Dashboard.jsx` - 메인 대시보드
- `src/components/common/KPICard.jsx` - KPI 카드
- `src/components/layout/Sidebar.jsx` - 사이드바 네비게이션
- `src/components/layout/Header.jsx` - 헤더
- `src/components/layout/Layout.jsx` - 메인 레이아웃

**기술 스택**: React, Recharts, Tailwind CSS, Lucide React

---

### 🟢 Agent 4: Analytics Agent

**역할**: 분석 기능 및 리포트 페이지 개발

**담당 영역**:
- 파레토 분석 차트
- 모델별 성능 분석
- 라인별 히트맵
- 일일/비용 리포트

**산출물**:
- `src/pages/analytics/ParetoAnalysis.jsx` - 파레토 분석
- `src/pages/analytics/ModelPerformance.jsx` - 모델 성능
- `src/pages/analytics/LineHeatmap.jsx` - 라인 히트맵
- `src/pages/reports/DailyReport.jsx` - 일일 리포트
- `src/pages/reports/CostReport.jsx` - 비용 리포트
- `src/pages/reports/RepackingTracker.jsx` - 리패킹 추적

**기술 스택**: React, Recharts, date-fns

---

### 🟣 Agent 5: Integration Agent

**역할**: 시스템 통합, 인증, 다국어 지원, 배포

**담당 영역**:
- Firebase Authentication 통합
- 라우팅 및 보호된 경로
- 다국어 컨텍스트 (EN/VI/KR)
- Firebase Hosting 배포

**산출물**:
- `src/App.jsx` - 메인 라우팅 및 인증
- `src/services/firebase.js` - Firebase 초기화
- `src/contexts/LanguageContext.jsx` - 다국어 컨텍스트
- `src/pages/auth/Login.jsx` - 로그인 페이지
- `firebase.json` - 호스팅 설정
- `.firebaserc` - 프로젝트 설정

**기술 스택**: Firebase Auth, React Router, Firebase Hosting

---

### 🟤 Agent 6: Schema Fixer

**역할**: 스키마 수정 및 Firestore 데이터 무결성 관리

**담당 영역**:
- Firestore 인덱스 최적화
- 스키마 문서화 (BGRADE_ENTRY_SCHEMA)
- 분석용 쿼리 함수 추가
- 데이터 일관성 보장

**산출물**:
- `firestore.indexes.json` - 복합 인덱스 추가
- `src/data/constants.js` - BGRADE_ENTRY_SCHEMA 추가
- `src/services/firestore.js` - 분석 함수 추가 (getMonthlyFobCost, getBGradeByCTQ 등)

**기술 스택**: Firestore, JavaScript

---

### 🟡 Agent 7: UX Designer

**역할**: UI/UX 품질 개선 및 사용자 경험 최적화

**담당 영역**:
- 공통 UI 컴포넌트 개발
- Toast 알림 시스템
- 로딩 상태 (Skeleton)
- 알림 배너

**산출물**:
- `src/components/common/Toast.jsx` - 토스트 알림 (Context API)
- `src/components/common/Skeleton.jsx` - 스켈레톤 로딩
- `src/components/common/EmptyState.jsx` - 빈 상태 컴포넌트
- `src/components/common/ConfirmModal.jsx` - 확인 모달
- `src/components/common/AlertBanner.jsx` - 알림 배너
- `src/index.css` - 애니메이션 추가

**기술 스택**: React, Tailwind CSS, Context API

---

### 🔵 Agent 8: Report Generator

**역할**: 주간/월간 리포트 생성 및 Excel 출력

**담당 영역**:
- 리포트 생성 페이지
- 모델 관리 (CRUD)
- Excel 출력 기능

**산출물**:
- `src/pages/reports/ReportGenerator.jsx` - 리포트 생성 페이지
- `src/pages/admin/ModelManagement.jsx` - 모델 관리 페이지
- `src/utils/exportUtils.js` - Excel 출력 유틸리티

**기술 스택**: React, XLSX, date-fns

---

### ⚫ Agent 9: Realtime Alert Agent

**역할**: 실시간 KPI 모니터링 및 알림 시스템

**담당 영역**:
- 대시보드 자동 새로고침 (5분)
- KPI 초과 시 Toast 알림
- 입력 폼 피드백 개선
- 전역 Toast 시스템 통합

**산출물**:
- `src/pages/dashboard/Dashboard.jsx` - 자동 새로고침, 알림 통합
- `src/pages/entry/BGradeEntry.jsx` - Toast 통합, 피드백 개선
- `src/pages/entry/ScanEntry.jsx` - Toast 통합, 피드백 개선

**기술 스택**: React, Context API

---

## Collaboration Workflow

```
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Schema     │───▶│  Data Entry  │───▶│  Dashboard   │
│  Architect   │    │    Agent     │    │    Agent     │
└──────────────┘    └──────────────┘    └──────────────┘
       │                   │                   │
       │                   │                   │
       ▼                   ▼                   ▼
┌──────────────────────────────────────────────────────┐
│                  Integration Agent                    │
│         (인증, 라우팅, 다국어, 배포 통합)              │
└──────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────┐
│  Analytics   │
│    Agent     │
└──────────────┘
```

---

## User Accounts

### Test Account
- **Email**: ksmoon@hsvina.com
- **Password**: ksmoon1!

---

## Production URLs

- **Web App**: https://b-grade-27c8d.web.app
- **Firebase Console**: https://console.firebase.google.com/project/b-grade-27c8d

---

## Completed Enhancements (v2.0)

- [x] Report Generator (주간/월간 리포트 자동 생성) ✅
- [x] Model Management (모델 추가/수정/비활성화) ✅
- [x] Excel Export (데이터 내보내기) ✅
- [x] Real-time Alerts (KPI 알림) ✅
- [x] Toast Notification System ✅
- [x] Auto-refresh Dashboard (5분) ✅

## Future Enhancements (Coming Soon)

- [ ] Data Import (CSV 임포트)
- [ ] Push Notifications (브라우저 알림)
- [ ] Offline Support (PWA)
- [ ] Email Reports (자동 이메일 발송)

---

## Support

**Maintainer**: HWK Vietnam Quality Team
**Project Start**: March 2026
**Last Updated**: March 9, 2026
**Version**: 2.0
