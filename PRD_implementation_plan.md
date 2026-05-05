# PRD: 건설 하자 소송 판결문 AI 분석 시스템

**프로젝트**: Construction Defect Litigation Intelligence  
**버전**: v1.0  
**작성일**: 2026-04-30  
**작성자**: Ninetynine Inc.

---

## 1. 프로젝트 개요

### 1.1 목표
106건(119개 PDF)의 건설 하자 소송 판결문을 AI가 질의응답할 수 있는 지식 시스템으로 변환한다.

**예시 질의**: *"방수공사에서 하자 소송이 가장 많이 제기된 공법은?"*

### 1.2 시스템 아키텍처

```
PDF 106건 → [가공 파이프라인] → 저장소 3종 → [서비스 파이프라인] → AI 서비스
                                 ├─ SQLite (집계·통계)
                                 ├─ Graphify/Neo4j (관계 탐색)
                                 └─ FAISS + Gemini Embedding (유사도 검색)
```

### 1.3 핵심 결정사항

| 항목 | 결정 | 근거 |
|------|------|------|
| PDF 추출 방식 | **Gemini 멀티모달 직접 추출** | OCR 별도 구현 불필요, 비용 최소 |
| Knowledge Graph | **Graphify** | 프로토타입 용이 |
| Vector Embedding | **Gemini Embedding 모델** | 통일된 API 생태계 |
| LLM | **Gemini** | API 키 보유, 비용 효율 |
| 관계형 DB | **SQLite → PostgreSQL** | 106건 규모에서 SQLite로 시작 |

---

## 2. 온톨로지 설계 (7개 클래스)

### 2.1 클래스 관계도

```mermaid
graph TD
    P[Project] -->|has_party 1:N| PA[Party]
    P -->|has_defect 1:N| D[DefectItem ★]
    P -->|has_bond 1:N| WB[WarrantyBond]
    D -->|has_cause 1:1| CP[CauseProfile]
    D -->|has_cost 1:N| CR[CostRecord]
    PA -->|responsible_for 1:N| D
    WB -->|covers N:M| D
    CP -->|informs N:1| LA[LiabilityAggregation]
    CR -->|contributes_to N:1| LA
    LA -->|charged_to N:1| PA
```

### 2.2 클래스별 속성 정의

#### [Class 1] Project

| 속성명 | 타입 | 필수 | 설명 | 예시 |
|--------|------|:----:|------|------|
| project_id | String | ✓ | 내부 식별자 | P001 |
| case_no | String | ✓ | 사건번호 | 2013가합6976 |
| case_name | String | | 사건명 | 하자보수보증금 등 |
| project_name | String | ✓ | 아파트 단지명 | 프라이어팰리스아파트 |
| location | String | ✓ | 소재지 주소 | 서울 강동구 고덕로 130 |
| total_units | Integer | | 총 세대수 | 1,622 |
| total_buildings | Integer | | 총 동수 | 22 |
| use_approval_date | Date | ✓ | 사용승인일 | 2007-07-09 |
| lawsuit_date | Date | | 소 제기일 | 2013-01-28 |
| judgment_date | Date | ✓ | 판결선고일 | 2014-11-26 |
| court_name | String | | 법원명 | 서울중앙지방법원 |
| court_division | String | | 재판부 | 제23민사부 |

#### [Class 2] Party

| 속성명 | 타입 | 필수 | 설명 | 예시 |
|--------|------|:----:|------|------|
| party_id | String | ✓ | 내부 식별자 | PA001-01 |
| party_name | String | ✓ | 당사자명 | 현대건설(주) |
| party_role | Enum | ✓ | `시공사` / `발주자` / `보증기관` / `원고` | 피고_시공사 |
| representative | String | | 대표자명 | 정수현 |
| law_firm | String | | 소송대리인 | 법무법인 양헌 |
| construction_scope | String[] | | 시공 동 목록 | [101, 102, 103, ...] |
| liability_ratio | Float | ✓ | 판결 책임제한 비율 (0~1) | 0.75 |
| area_assignment_ratio | Float | | 채권양도 전유면적 비율 | 0.6223 |

#### [Class 3] DefectItem ★ 핵심 클래스

**3-1. 기본 식별 속성**

| 속성명 | 타입 | 필수 | 설명 | 예시 |
|--------|------|:----:|------|------|
| defect_id | String | ✓ | 하자 항목 ID | D-공용001, D-전유031 |
| project_id | FK → Project | ✓ | 소속 프로젝트 | P001 |
| responsible_party_id | FK → Party | ✓ | 귀책 시공사 | PA001-03 |

**3-2. 공종 (work_type)**

| 속성명 | 타입 | 코드값 |
|--------|------|--------|
| work_type_major | Enum | `철근콘크리트` / `방수` / `조경` / `마감` / `설비` / `토목` / `도장` / `창호` / `잡공사` / `기타` |
| work_type_detail | String | "옥탑층 파라펫 방수감기" |

**3-3. 위치 계층 구조**

```
location_category → location_sub → location_detail → building_no → unit_no
```

| 속성명 | 타입 | 코드값 / 예시 |
|--------|------|---------------|
| location_category | Enum | `공용부분` / `전유부분` |
| location_sub | Enum | `외벽` / `지하층` / `지붕` / `옥탑` / `계단실` / `복도` / `단지내` / `세대내부` / `발코니` / `기타` |
| location_detail | String | "층이음부 균열 (지상 3~5층)" |
| building_no | String | "101동" / "전체" |
| unit_no | String | 전유부분 한정 시 세대번호 |

**3-4. 하자 내용**

| 속성명 | 타입 | 코드값 / 예시 |
|--------|------|---------------|
| defect_description | String | "폭 0.3mm 미만 균열 발생" |
| defect_type | Enum | `균열` / `누수` / `결로` / `미시공` / `변경시공` / `부실시공` / `고사` / `파손` / `침하` / `기타` |
| defect_severity | Enum[] | `기능상` / `안전상` / `미관상` (복수 허용) |

**3-5. 담보연차**

| 속성명 | 타입 | 코드값 |
|--------|------|--------|
| warranty_year | Enum | `사용승인전` / `1년차` / `2년차` / `3년차` / `5년차` / `10년차` |

**3-6. 판단 결과**

| 속성명 | 타입 | 코드값 / 예시 |
|--------|------|---------------|
| judgment_result | Enum | `ACCEPTED` / `REJECTED_DESIGN` / `REJECTED_USER` / `PARTIAL` |
| exclusion_reason | String | "사용승인도면 기준 적합으로 제외" |

#### [Class 4] CauseProfile — 귀책사유 다층 구조

> 단일 값이 아닌 **복합 원인 구조**로 설계한다.

| 속성명 | 타입 | 필수 | 설명 | 예시 |
|--------|------|:----:|------|------|
| cause_id | String | ✓ | 내부 식별자 | C001 |
| defect_id | FK → DefectItem | ✓ | 대상 하자 항목 | D-공용001 |
| primary_cause | Enum | ✓ | `시공불량` / `설계변경` / `도면불일치` / `미시공` / `자재불량` | 시공불량 |
| secondary_causes | Enum[] | | `자연노화` / `사용자과실` / `환경요인` (복수 허용) | [자연노화, 환경요인] |
| liability_limit_applied | Boolean | ✓ | 책임제한 적용 여부 | true |
| liability_ratio | Float | ✓ | 책임제한 비율 (0~1) | 0.75 |
| cause_note | String | | 판단 근거 요약 | "콘크리트 미세균열 불가피성 인정" |

#### [Class 5] CostRecord — 비용 이중 구조

> 당초 감정과 추가 감정을 **별개 레코드**로 관리한다.

| 속성명 | 타입 | 필수 | 설명 | 예시 |
|--------|------|:----:|------|------|
| cost_id | String | ✓ | 내부 식별자 | CR001 |
| defect_id | FK → DefectItem | ✓ | 대상 하자 항목 | D-공용001 |
| cost_type | Enum | ✓ | `original` / `additional` | original |
| warranty_year | Enum | ✓ | 담보연차 | 3년차 |
| area_type | Enum | ✓ | `공용부분` / `전유부분` | 공용부분 |
| repair_cost_raw | Float | ✓ | 감액 전 하자보수비 | 1998920 |
| repair_cost_adjusted | Float | ✓ | repair_cost_raw × liability_ratio | 1499190 |
| area_assignment_ratio | Float | | 전유면적 비율 적용 시 | 0.6223 |

#### [Class 6] WarrantyBond

| 속성명 | 타입 | 필수 | 설명 | 예시 |
|--------|------|:----:|------|------|
| bond_id | String | ✓ | 내부 식별자 | WB001 |
| bond_type | Enum | ✓ | `하자보수보증서` / `하자보증보험증권` | 하자보수보증서 |
| issuer_id | FK → Party | ✓ | 발급기관 | 건설공제조합 |
| beneficiary_id | FK → Party | ✓ | 수익자 (시공사) | 현대건설(주) |
| warranty_year | Enum | ✓ | 담보연차 | 10년차 |
| bond_period_start | Date | ✓ | 보증 시작일 | 2007-07-09 |
| bond_period_end | Date | ✓ | 보증 종료일 | 2017-07-08 |
| bond_amount | Float | ✓ | 보증금액 | 374507179 |
| work_scope | String | | 보증 대상 공사 범위 | "기둥, 내력벽" |

#### [Class 7] LiabilityAggregation

| 속성명 | 타입 | 필수 | 설명 | 예시 |
|--------|------|:----:|------|------|
| agg_id | String | ✓ | 내부 식별자 | LA001 |
| responsible_party_id | FK → Party | ✓ | 귀책 당사자 | PA001-03 |
| area_type | Enum | ✓ | `공용부분(당초)` / `공용부분(추가)` / `전유부분` | 공용부분(당초) |
| warranty_year | Enum | ✓ | 담보연차 | 3년차 |
| repair_cost_subtotal | Float | ✓ | 소계 | 1073158130 |
| repair_cost_adjusted | Float | ✓ | 75% 적용 후 | 804868597 |
| joint_liability_amount | Float | | 부진정 연대책임 금액 | 507500179 |
| final_liability_amount | Float | ✓ | 최종 귀책 금액 (주문 기재) | 804868597 |

### 2.3 관계(Relation) 정의

| 관계명 | 방향 | 카디널리티 | 설명 |
|--------|------|:----------:|------|
| has_party | Project → Party | 1:N | 프로젝트에 참여한 당사자 |
| has_defect | Project → DefectItem | 1:N | 프로젝트의 개별 하자 항목 |
| has_bond | Project → WarrantyBond | 1:N | 프로젝트의 보증 계약 |
| responsible_for | Party → DefectItem | 1:N | 귀책자와 하자 항목 연결 |
| covers | WarrantyBond → DefectItem | N:M | 보증이 커버하는 하자 항목 |
| has_cause | DefectItem → CauseProfile | 1:1 | 하자의 귀책사유 프로파일 |
| has_cost | DefectItem → CostRecord | 1:N | 하자의 비용 레코드 (당초+추가) |
| informs | CauseProfile → LiabilityAggregation | N:1 | 귀책사유가 집계에 반영 |
| contributes_to | CostRecord → LiabilityAggregation | N:1 | 비용 레코드가 집계로 합산 |
| charged_to | LiabilityAggregation → Party | N:1 | 집계 결과의 귀책 당사자 |

### 2.4 설계 핵심 원칙

1. **CauseProfile 복합 원인** — primary + secondary[] 배열 → 75% 책임제한 근거 추적
2. **CostRecord 이중 구조** — `cost_type`(original/additional)으로 당초·추가 감정 분리 관리
3. **DefectItem 판단 이력** — `judgment_result` + `exclusion_reason`으로 하자 인정/제외 판단 보존
4. **Location 5단계 계층** — category → sub → detail → building_no → unit_no
5. **FK 기반 관계 추적** — 모든 클래스가 FK로 연결되어 Graph 노드·엣지 자동 변환 가능
6. **Enum 코드값 표준화** — work_type, defect_type, warranty_year 등 코드값을 통일하여 집계·필터 정확도 보장

---

## 3. 가공 파이프라인 (DATA PROCESSING)

### 3.0 P001 분석에서 확인된 사실

- PDF 유형: **텍스트 기반** (39/41 페이지), 단 **별지(하자목록표)는 스캔 이미지**
- 노이즈 8종 확인: 바코드, 위변조 문구, 페이지번호, 법원 URL, 음성출력 바코드 레이블(변형 10종+), URL OCR 오인식, 한자 잔여, 스캔 깨짐
- **Gemini 멀티모달**이 본문+별지를 모두 직접 읽을 수 있어 별도 OCR/노이즈 제거 불필요

### 3.1 Stage 1 — Gemini 멀티모달 구조화 추출

기존 3단계를 **1단계로 통합**:

```
기존:  PDF → OCR → 노이즈 제거 → LLM 구조화 추출  (3단계, OCR 비용)
채택:  PDF → Gemini 멀티모달 직접 JSON 추출          (1단계, 저비용)
```

**구현 방식**:
- Gemini에 PDF 파일 첨부 + 구조화 추출 프롬프트 입력
- 프롬프트: `prompts/gemini_extraction_prompt.txt` (작성 완료)
- 출력: 온톨로지 7개 클래스 준수 JSON

**처리 전략**:
1. P001 **1건 완벽 검증** → 프롬프트 조정
2. 나머지 105건 배치 처리 (Gemini API 또는 수동)
3. 다심제 사건(P009 등)은 심급별 개별 처리 후 project_id로 연결

**산출물**: `structured/P001.json` ~ `structured/P106.json`

### 3.2 Stage 2 — 수동 검수 게이트 (QC Gate)

| 검수 항목 | 기준 |
|-----------|------|
| defect_id 누락 여부 | 별지 항목 수와 JSON 항목 수 일치 |
| repair_cost_raw 숫자 오류 | 총합과 본문 기재 총액 교차 검증 |
| work_type_major 분류 정확도 | 10% 무작위 샘플 대조 |
| judgment_result 일치 여부 | 본문 판단 근거와 대조 |
| metadata.extraction_confidence | low인 항목 수동 확인 |

**통과 기준**: 오류율 5% 미만  
**미통과 시**: 프롬프트 수정 후 해당 건 재처리

### 3.3 Stage 3 — 3종 저장소 병렬 적재

#### 3.3.1 SQLite (관계형 DB)

```
structured/*.json → SQLAlchemy ORM → 7개 테이블 생성
```

- 테이블: projects, parties, defect_items, cause_profiles, cost_records, warranty_bonds, liability_aggregations
- 집계·통계 쿼리용 (공종별 하자 빈도, 평균 보수비 등)

#### 3.3.2 Graphify (Knowledge Graph)

```
structured/*.json → 노드·엣지 변환 → Graphify 적재
```

- **노드 유형**: Project, Party, DefectItem, WorkType, Location, CauseType
- **엣지 유형**: has_defect, responsible_for, caused_by, located_at, covers
- 관계 탐색 및 시각화용

#### 3.3.3 FAISS + Gemini Embedding (벡터 인덱스)

```
판결문 텍스트 → 청크 분할 → Gemini Embedding → FAISS 인덱스
```

- 청크 단위: 하자 항목별 판단 근거 텍스트 (DefectItem 단위)
- 임베딩: Gemini text-embedding 모델
- 유사 판례 검색용

---

## 4. 서비스 파이프라인 (SERVICE)

### 4.1 Layer 1 — Query Understanding

```
사용자 질문 → 질문 유형 분류 + 핵심 엔티티 추출
```

| 질문 유형 | 키워드 패턴 | 검색 경로 |
|-----------|-------------|-----------|
| **통계형** | "가장 많은", "평균", "비율" | → SQL 집계 |
| **관계형** | "원인", "귀책", "연관" | → Graph |
| **사례형** | "판례", "사례", "유사" | → FAISS |
| **복합형** | 위 키워드 혼합 | → 2~3개 동시 |

### 4.2 Layer 2 — 3-Way 병렬 검색

| 경로 | 저장소 | 출력 |
|------|--------|------|
| SQL 집계 | SQLite | 숫자/테이블 |
| Graph 탐색 | Graphify | 노드·엣지 서브그래프 |
| 유사도 검색 | FAISS | 유사 판례 청크 k개 |

### 4.3 Layer 3 — RRF 융합 + LLM 답변

3개 경로 결과를 RRF(Reciprocal Rank Fusion) 스코어로 병합 → Gemini LLM 최종 답변 생성

### 4.4 Layer 4 — UI 출력

| 메뉴 | 기능 | 구현 |
|------|------|------|
| AI 챗봇 | 자연어 Q&A + 출처 명시 | Streamlit Chat |
| 통계 대시보드 | 공종별 차트, 비용 분포 | Plotly |
| DB 검색 | 필터 검색 + CSV 다운로드 | DataTable |
| KG 시각화 | 노드·엣지 인터랙티브 | Graphify 내장 |

---

## 5. 기술 스택

| 레이어 | 도구 |
|--------|------|
| PDF 추출 + 구조화 | Gemini 멀티모달 |
| 관계형 DB | SQLite + SQLAlchemy |
| Knowledge Graph | Graphify |
| Vector Embedding | Gemini Embedding + FAISS |
| Hybrid RAG 융합 | RRF 알고리즘 (직접 구현) |
| LLM | Gemini |
| UI | Streamlit |
| 배포 | 네이버 클라우드 서버 |

---

## 6. 디렉토리 구조

```
260501_Construction_Defect_Litigation/
├── .agent/                          # 하네스 시스템
├── .raw_data_litigation/            # 원본 PDF 119파일
├── prompts/
│   └── gemini_extraction_prompt.txt # Gemini 추출 프롬프트
├── structured/                      # Stage 1 산출물 (JSON)
├── database/                        # SQLite DB
├── graph/                           # Knowledge Graph 로더
├── embeddings/                      # FAISS 인덱스
├── service/                         # 서비스 파이프라인
│   ├── query_router.py              # Layer 1
│   ├── retriever.py                 # Layer 2
│   ├── fusion.py                    # Layer 3
│   └── app.py                      # Layer 4 (Streamlit)
└── PRD_implementation_plan.md
```

---

## 7. 실행 일정

| 단계 | 기간 | 작업 내용 | 완료 기준 |
|------|------|-----------|-----------|
| **Week 1** | | **데이터 가공** | |
| Day 1 | 0.5일 | 환경 구성 | Gemini API 호출 정상 |
| Day 2 | 1일 | P001 추출 + 검증 | JSON 정확도 95%+ |
| Day 3 | 1일 | P002~P010 배치 + 프롬프트 조정 | 10건 검증 통과 |
| Day 4~5 | 2일 | 나머지 96건 + QC | 전체 JSON 생성 |
| **Week 2** | | **저장소 구축** | |
| Day 6 | 1일 | SQLite 스키마 + 적재 | SQL 쿼리 정상 |
| Day 7 | 1일 | Graphify 그래프 구축 | 시각화 확인 |
| Day 8 | 1일 | Gemini Embedding + FAISS | 검색 정상 |
| Day 9 | 1일 | 통합 테스트 | 10개 질문 검증 |
| **Week 3** | | **서비스 구축** | |
| Day 10 | 1일 | Hybrid RAG 엔진 | 정답률 확인 |
| Day 11 | 1일 | Streamlit UI | 4개 메뉴 동작 |
| Day 12 | 1일 | 네이버 클라우드 배포 | 외부 접속 확인 |

---

## 8. 프론트엔드 UI/UX 구축 및 콘텐츠 구성

> **기존 코드**: `251123_NNHomepage/src/app/repair_insight_law/` (Ninetynine 홈페이지 서브 라우트)  
> **기존 구성**: page.tsx(445줄) + Dashboard.tsx + Dashboard2.tsx + 세부탭 7개 + AI 챗봇 (3탭)  
> **데이터**: dashboard_data.json / dashboard2_data.json (하드코딩) + parsed_chunks.json (벡터)  
> **목표**: 기존 코드에 **KG 탐색기 탭**, **판례 검색 탭**을 추가하고, 하드코딩 JSON → **실제 SQLite/FAISS/KG 실시간 연동**으로 전환. 기존 3-Way RAG 백엔드(`retriever.py`) 통합

### 8.1 기술 스택

| 계층 | 기술 | 역할 |
|------|------|------|
| **Framework** | Next.js 14 (App Router) | SSR, 파일 기반 라우팅, API Route |
| **Styling** | Tailwind CSS v3.x | SaaS Design Skill 토큰 적용 |
| **Typography** | Pretendard (한글) + Outfit (영문/숫자) | `.rule.md` §4.2 준수 |
| **통계 차트** | Recharts / ECharts | Donut, Bar, Area, Treemap |
| **KG 시각화** | D3.js Force Layout | N-hop BFS 인터랙티브 그래프 |
| **AI 통신** | API Route → Python retriever.py | 3-Way RAG + RRF + Gemini LLM |
| **상태 관리** | React Context + SWR | 경량 캐싱, 서버 상태 관리 |
| **배포** | 네이버 클라우드 (110.165.17.170) | Nginx reverse proxy + PM2 |

### 8.2 디자인 시스템 (SaaS Design Skill 준수)

```
색상 토큰:
  --color-primary:     #2563EB  (Professional Blue)
  --color-secondary:   #F97316  (Highlight Orange — CTA)
  --color-accent:      #10B981  (Success Green — 긍정 지표)
  --color-danger:      #EF4444  (Danger Red — 경고)
  --color-bg-deep:     #ffffff  (화이트 모드 기본)
  --color-bg-surface:  #f8fafc  (카드/패널 배경)
  --color-text-primary: #0f172a (주요 텍스트)

카드: Level 1 (bg-white, border-gray-200, shadow-sm, rounded)
금지: 과도한 Glow/네온, 큰 border-radius, 원색 단색 배경
헤더: Ninetynine 3D Cube 로고 + 다크 네이비 (#1e3a5f)
```

### 8.3 전체 레이아웃 구조

```
┌──────────────────────────────────────────────────────────┐
│  Global Header (Ninetynine 로고 + 홈/회사소개/솔루션/FAQ) │
├──────────────────────────────────────────────────────────┤
│  Tab Navigation                                          │
│  [종합분석 대시보드] [세부분석 대시보드] [AI 법률자문]      │
│  [KG 탐색기] [판례 검색]                                  │
├────────┬─────────────────────────────────────────────────┤
│Sidebar │  Main Content Area                              │
│(세부탭 │  (max-w-7xl, px-6)                              │
│ 메뉴)  │                                                 │
│        │  KPI Cards → Charts → Tables → Details          │
│        │                                                 │
└────────┴─────────────────────────────────────────────────┘
```

### 8.4 페이지별 상세 콘텐츠

#### 8.4.1 랜딩 페이지 (Hero)

| 요소 | 내용 |
|------|------|
| 히어로 타이틀 | "건설 하자 소송 AI 분석 시스템" |
| 서브타이틀 | "106건 판결문 · 824개 하자항목 · 3-Way RAG 기반 법률 자문" |
| KPI 배너 | 분석 판례 `106건` / 하자항목 `824건` / 평균 책임비율 `76%` / 평균 판결금 `20억원` |
| RAG 프로세스 | STEP 01 질문 입력 → STEP 02 벡터 검색 → STEP 03 AI 분석 → STEP 04 출처 제공 |
| CTA 버튼 | `분석 시작하기 →` (종합 대시보드로 이동) |

#### 8.4.2 종합분석 대시보드 (Tab 1)

> **데이터 소스**: SQLite `construction_defect_v3.db` 실시간 쿼리

| 영역 | 차트 타입 | 데이터 |
|------|----------|--------|
| **KPI 카드 4개** | 숫자 카드 | 분석 판례 / 건당 평균 판결금 / 평균 책임제한율 / 청구 대비 판결률 |
| **연도별 소송 건수 & 판결금액 추이** | Line + Area (듀얼 축) | `projects.judgment_date` 기준 집계 |
| **수도권 VS 비수도권 / 규모별 비교** | Donut × 2 | `projects.location` + `projects.total_units` |
| **연도별 청구금 VS 판결금** | Stacked Bar | `liability_aggregation` 집계 |
| **사이드바 메뉴** | — | 종합 현황 / 시공사 분석 / 지역별 분석 / 비용 분석 / 책임제한 분석 / 소송기간 분석 / 판례 목록 |

#### 8.4.3 세부분석 대시보드 (Tab 2)

> **사이드바**: 11개 분석 뷰 (기존 repair_insight_law 구조 유지)

| 사이드바 메뉴 | 콘텐츠 | 차트 |
|-------------|--------|------|
| **종합 오버뷰** | 총 분석 항목수(31,871건), 아파트 수(106곳), 총 하자보수비, 건당 평균 수선비 | KPI 카드 4개 |
| **공종별 분석** | 6대 공종(건축/조경/소방/전기/기계설비/토목) 비용 비중 | Donut + Horizontal Bar |
| **원인·결과 분석** | 1차 원인(시공불량/미시공/설계변경…) × 하자유형 매트릭스 | Heatmap + Sankey |
| **연차별 비용 추이** | 담보연차(1년~10년)별 보수비 변화 | Stacked Area |
| **공간·부위 취약점** | 위치(외벽/지하/지붕/옥탑) × 하자유형 교차 | Treemap |
| **공사별 소송원인 교차분석** | 시공사별 하자 패턴 | Grouped Bar |
| **원인별 시기 분석** | 원인 유형의 시간적 추이 | Timeline + Line |
| **위험도(Risk) Top 10** | 종합 위험 스코어 상위 10 프로젝트 | Ranked List + Radar |
| **프로젝트 프로파일** | 개별 프로젝트 상세 카드 | Profile Card + 관련 KG 미니뷰 |
| **사용자 맞춤형 탐색기** | 다차원 필터 → 동적 차트 | Filter Panel + Dynamic Chart |

#### 8.4.4 AI 법률자문 (Tab 3) ★ 핵심

> **백엔드**: `retriever.py` → API Route `/api/ask` 프록시

| 요소 | 구현 |
|------|------|
| **채팅 UI** | 메시지 버블 (사용자/AI 구분), 마크다운 렌더링 (marked.js) |
| **대화 히스토리** | 최근 6턴 유지, 후속 질문 가능 |
| **출처 표시** | 프로젝트 ID 클릭 → KG 탐색기로 이동 (`/kg?node=P001`) |
| **검색 통계** | FAISS / SQL / Graph 검색 건수 + RRF 융합 결과 표시 |
| **예시 질문** | 4개 프리셋 (방수, 균열, 책임비율, 시공사별) |
| **초기화** | 🗑️ 대화 초기화 버튼 |
| **3-Way RAG 파이프라인** | FAISS(의미) + SQL(구조) + KG(관계) → RRF 융합 → Gemini LLM |

#### 8.4.5 KG 탐색기 (Tab 4) ★ 신규

> **데이터**: `construction_defect_kg.graphml` (1,456노드, 5,449엣지)

| 요소 | 구현 |
|------|------|
| **D3.js Force Graph** | 인터랙티브 노드-엣지 시각화, 드래그/줌 |
| **N-hop 슬라이더** | 1-hop ~ 3-hop BFS 탐색 깊이 조절 |
| **노드 필터** | 11종 노드 유형별 on/off 토글 |
| **노드 클릭** | 우측 상세 패널 (연결 노드 목록 + 프로젝트 링크) |
| **프로젝트 선택기** | 드롭다운으로 P001~P106 빠른 이동 |
| **검색** | 키워드 입력 → 노드 하이라이트 |
| **AI 연동** | "이 노드에 대해 질문하기" 버튼 → AI 탭으로 이동 |

#### 8.4.6 판례 검색 센터 (Tab 5)

| 요소 | 구현 |
|------|------|
| **데이터 테이블** | 106건 판례 목록, 정렬/필터/페이지네이션 |
| **필터 패널** | 법원 / 공종 / 하자유형 / 판결연도 / 금액 범위 |
| **상세 보기** | 모달 → 프로젝트 전체 정보 (당사자, 하자목록, 비용, KG 미니뷰) |
| **CSV 다운로드** | 필터된 결과 CSV 내보내기 |
| **관련 판례** | FAISS 유사도 기반 관련 판례 3건 자동 표시 |

### 8.5 API Route 설계

| Route | Method | 기능 | 백엔드 연결 |
|-------|--------|------|------------|
| `/api/ask` | POST | AI 질의응답 | → `retriever.py:8501/api/ask` 프록시 |
| `/api/stats/overview` | GET | 종합 KPI 조회 | SQLite 직접 쿼리 |
| `/api/stats/yearly` | GET | 연도별 통계 | SQLite 집계 |
| `/api/stats/defect-types` | GET | 하자유형 분포 | SQLite GROUP BY |
| `/api/stats/work-class` | GET | 공종별 분석 | SQLite GROUP BY |
| `/api/projects` | GET | 프로젝트 목록 | SQLite + 필터 |
| `/api/projects/[id]` | GET | 프로젝트 상세 | SQLite JOIN |
| `/api/kg/graph` | GET | KG 그래프 데이터 | GraphML 파싱 → JSON |
| `/api/kg/node/[id]` | GET | 노드 상세 + 이웃 | GraphML BFS |

### 8.6 디렉토리 구조 (기존 프로젝트 내 수정)

```
251123_NNHomepage/                        # 기존 Ninetynine 홈페이지
└── src/app/repair_insight_law/           # 기존 서브 라우트
    ├── page.tsx                          # [수정] 탭 5개로 확장 (기존 3 → 5)
    ├── landing-effects.css               # [유지] 랜딩 CSS
    ├── components/
    │   ├── Dashboard.tsx                 # [수정] JSON → API 연동
    │   ├── Dashboard2.tsx                # [수정] JSON → API 연동
    │   ├── DashboardSidebar.tsx          # [유지]
    │   ├── DashboardMobileMenu.tsx       # [유지]
    │   ├── KGExplorer.tsx                # [신규] D3.js Force Graph + N-hop
    │   ├── CaseSearch.tsx                # [신규] 판례 검색 테이블
    │   └── tabs/
    │       ├── OverviewTab.tsx           # [수정] API 연동
    │       ├── ConstructorTab.tsx        # [수정] API 연동
    │       ├── RegionTab.tsx             # [수정] API 연동
    │       ├── CostTab.tsx              # [수정] API 연동
    │       ├── LiabilityTab.tsx          # [수정] API 연동
    │       ├── TimelineTab.tsx           # [수정] API 연동
    │       ├── CasesTab.tsx             # [수정] API 연동
    │       ├── RiskTab.tsx              # [신규] 위험도 Top 10
    │       ├── ProfileTab.tsx            # [신규] 프로젝트 프로파일
    │       └── ExplorerTab.tsx           # [신규] 맞춤형 탐색기
    ├── data/
    │   ├── dashboard_data.json           # [삭제 예정] → API 전환
    │   ├── dashboard2_data.json          # [삭제 예정] → API 전환
    │   └── chart-config.ts              # [유지]
    └── lib/
        └── parsed_chunks.json           # [삭제 예정] → FAISS 전환

└── src/app/api/repair-insight-law/       # 기존 API Route
    ├── ask/route.ts                     # [수정] → retriever.py:8501 프록시
    ├── stats/route.ts                   # [신규] SQLite 통계 조회
    ├── projects/route.ts                # [신규] 프로젝트 목록/상세
    └── kg/route.ts                      # [신규] KG 그래프 데이터
```

> **변경 범위**: 신규 파일 7개 + 수정 파일 10개 + 삭제 파일 3개

### 8.7 데이터 흐름도

```
┌─────────┐    ┌──────────────┐    ┌───────────────────┐
│ Browser │◄──►│  Next.js 14  │◄──►│  Python Backend   │
│ (React) │    │  API Routes  │    │  retriever.py     │
└─────────┘    │              │    │  (Port 8501)      │
               │  /api/ask ───┼───►│  3-Way RAG + LLM  │
               │  /api/stats ─┤    └───────────────────┘
               │              │    ┌───────────────────┐
               │  SQLite ─────┼───►│  construction_    │
               │  Direct      │    │  defect_v3.db     │
               │              │    └───────────────────┘
               │  /api/kg ────┤    ┌───────────────────┐
               │              │───►│  KG GraphML       │
               └──────────────┘    │  (1,456 nodes)    │
                                   └───────────────────┘
```

### 8.8 배포 아키텍처

```
네이버 클라우드 (110.165.17.170)
├── Nginx (Port 80/443)
│   ├── /repair_insight_law  → Next.js (PM2, Port 3000)
│   └── /repair_insight_law/api/ask → Proxy to Python (Port 8501)
├── Next.js App (PM2)
│   └── SQLite 직접 접근
├── Python retriever.py (PM2)
│   ├── FAISS Index (14MB)
│   ├── KG GraphML (1.15MB)
│   └── .env (GEMINI_API_KEY)
```

### 8.9 구현 일정 (Week 4~5)

| 단계 | 기간 | 작업 | 완료 기준 |
|------|------|------|----------|
| Day 13 | 0.5일 | DB/KG/FAISS 파일을 서버에 배포 + retriever.py PM2 등록 | API 응답 확인 |
| Day 14 | 1일 | API Route 4개 신규 (stats, projects, kg, ask 수정) | 엔드포인트 동작 |
| Day 15 | 1일 | Dashboard.tsx + Dashboard2.tsx JSON→API 전환 | 실 데이터 표시 |
| Day 16 | 1일 | page.tsx 탭 5개 확장 + AI 챗봇 3-Way RAG 연동 | 채팅 답변 수신 |
| Day 17 | 1일 | KGExplorer.tsx 신규 (D3.js + N-hop) | 그래프 인터랙션 |
| Day 18 | 0.5일 | CaseSearch.tsx 신규 (테이블 + 필터 + CSV) | 필터 동작 |
| Day 19 | 0.5일 | 신규 탭 3개 (Risk, Profile, Explorer) | 차트 동작 |
| Day 20 | 0.5일 | 반응형 + 접근성 + 최종 QA | 모바일 확인 |
| Day 21 | 0.5일 | 네이버 클라우드 빌드 + PM2 재배포 | 외부 접속 확인 |

---

## 9. 리스크 및 대응

| 리스크 | 가능성 | 대응 |
|--------|--------|------|
| Gemini 별지 이미지 인식 실패 | 중간 | easyocr 대안 경로 |
| 대용량 PDF (>50MB) 업로드 제한 | 높음 | PDF 분할 후 처리 |
| 하자 항목 추출 누락 | 중간 | QC Gate + 본문 총액 교차검증 |
| Graphify 연동 이슈 | 낮음 | NetworkX 대안 |
| API 비용 초과 | 낮음 | Gemini Flash 무료 티어 활용 |
| Next.js SSR 성능 | 중간 | 정적 생성(SSG) + ISR 캐싱 |
| D3.js 대규모 노드 렌더링 | 중간 | WebGL (force-graph-3d) 대안 |

---

## 10. 핵심 원칙

1. **1건 완벽 검증 → 배치**: P001 완벽 검증 후 나머지 처리
2. **3종 저장소 역할 분리**: SQL=집계, Graph=관계, FAISS=유사도
3. **Gemini 멀티모달 단일 경로**: PDF→JSON 직행 (OCR/노이즈 제거 불필요)
4. **검수 게이트 통과 필수**: 오류율 5% 미만이어야 다음 단계 진행
5. **SaaS Design Skill 준수**: 화이트 모드 기본, Level 1 카드, Pretendard + Outfit
6. **기존 디자인 연속성**: `repair_insight_law` 기존 레이아웃·색상·네비게이션 유지

> **즉시 다음 단계**: Next.js 14 프로젝트 스캐폴딩 + 디자인 시스템 토큰 정의

