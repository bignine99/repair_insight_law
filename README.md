# 건설 하자 소송 AI 법률자문 시스템 — 종합 보고서

## 1. 시스템 개요

106건의 실제 건설 하자 소송 판례 데이터를 기반으로, **3개의 AI 뇌(FAISS·SQL·KG)**를 통합하여
사실에 근거한 법률 자문을 제공하는 Hybrid RAG 시스템입니다.

```
PDF 판결문 (106건)
    ↓ 추출·정규화
JSON 정형 데이터 (structured_v2/)
    ↓ 저장·인덱싱
┌─────────────────────────────────────────────┐
│ 🧠 뇌 1: SQLite       → 구조화된 사실 조회 │
│ 🧠 뇌 2: Knowledge Graph → 관계 탐색       │
│ 🧠 뇌 3: FAISS 벡터    → 의미 기반 검색    │
└─────────────────────────────────────────────┘
    ↓ RRF 융합
Gemini LLM → 사실 기반 답변 + 출처 인용
```

---

## 2. 데이터 규모

| 항목 | 수치 |
|------|------|
| 원본 판결문 | 106건 |
| 프로젝트 | 106건 |
| 하자항목 | 824건 |
| 당사자 | 434명 |
| 배상책임 집계 | 222건 |
| FAISS 청크 | 1,139개 (3,072차원) |
| KG 노드 | 1,456개 |
| KG 엣지 | 5,449개 |

---

## 3. 파일 구조

```
260501_Construction_Defect_Litigation/
├── .env                           # API Key (git 제외)
├── .gitignore                     # .env 보안 제외
├── requirements.txt               # Python 의존성
├── run.bat                        # 원클릭 실행
│
├── structured_v2/                 # 정규화된 JSON (106건)
│   ├── P001_judgment.json
│   └── ...P106_judgment.json
│
├── database/
│   └── construction_defect_v3.db  # SQLite v3 (925KB)
│
├── embeddings/
│   ├── faiss_index.bin            # FAISS 벡터 인덱스 (14MB)
│   ├── chunk_metadata.json        # 청크 메타+텍스트 (967KB)
│   └── embedding_stats.json       # 빌드 통계
│
├── graph/
│   ├── construction_defect_kg.graphml  # KG 원본
│   └── kg_interactive.html        # D3.js 시각화 (1.46MB)
│
├── scripts/
│   ├── build_faiss_index.py       # FAISS 인덱스 빌더
│   └── generate_html_v2.py        # KG 시각화 빌더
│
└── service/
    └── retriever.py               # Hybrid RAG 서비스 (25KB)
```

---

## 4. 기술 스택

| 계층 | 기술 | 용도 |
|------|------|------|
| 벡터 검색 | FAISS (IndexFlatIP) | 코사인 유사도 기반 의미 검색 |
| 임베딩 | Gemini `gemini-embedding-001` | 3,072차원 텍스트 임베딩 |
| 관계 DB | SQLite3 | 구조화 쿼리 (공종, 위치, 판결결과) |
| 지식 그래프 | NetworkX + GraphML | 11종 노드, 10종 엣지 관계 |
| 시각화 | D3.js Force Layout | 인터랙티브 N-hop 그래프 탐색 |
| LLM 답변 | Gemini `gemini-2.0-flash` | 판례 기반 답변 생성 |
| 웹 서버 | Python HTTPServer | 단일 파일 서비스 (포트 8501) |
| 마크다운 | marked.js CDN | AI 답변 렌더링 |

---

## 5. RAG 파이프라인 상세

### 5.1 검색 (3-Way Parallel)

| 뇌 | 방식 | 예시 |
|----|------|------|
| FAISS | 질의 임베딩 → 코사인 top-10 | "방수공사 하자" → 유사 판례 10건 |
| SQL | 한국어 키워드 → LIKE 검색 | "방수", "지하" → defect_items 매칭 |
| Graph | BFS 2-hop 확장 | "방수코킹공사" 노드 → 관련 프로젝트 |

### 5.2 융합 (RRF)

Reciprocal Rank Fusion: 3개 소스의 결과를 단일 랭킹으로 병합

```
Score(doc) = Σ 1/(k + rank_i)  (k=60)
```

### 5.3 답변 생성

- 상위 12건을 Gemini 2.0 Flash에 컨텍스트로 전달
- 시스템 프롬프트: 핵심 요약 → 상세 분석 → 실무 대응 → 출처
- 대화 히스토리 6턴 유지 (후속 질문 가능)

---

## 6. 사용 방법

### 6.1 시작
```batch
# 원클릭 실행
run.bat

# 또는 직접 실행
python service/retriever.py
```

### 6.2 접속
| URL | 기능 |
|-----|------|
| `http://localhost:8501` | AI 채팅 (질의응답) |
| `http://localhost:8501/kg` | KG 그래프 탐색 |
| `http://localhost:8501/kg?node=P001` | 특정 프로젝트 자동 선택 |

### 6.3 예시 질문
- "지하 방수공사에서 가장 문제가 되었던 점은?"
- "균열 하자의 판결 경향과 시공사 대응 방안"
- "책임제한비율 70% 이상 적용된 사례"
- "롯데건설 관련 소송 현황"

---

## 7. 보안

| 항목 | 조치 |
|------|------|
| API Key | `.env` 파일에 분리 저장 |
| Git 보안 | `.gitignore`에 `.env` 등록 |
| 소스 코드 | 하드코딩 없음 (`os.environ` 로드) |

---

## 8. 개발 이력

| 단계 | 산출물 | 상태 |
|------|--------|------|
| Stage 1 | PDF → JSON 추출·정규화 | ✅ |
| Stage 2 | QC Gate 품질 검수 | ✅ |
| Stage 3.1 | SQLite v3 DB | ✅ |
| Stage 3.2 | Knowledge Graph + D3.js 시각화 | ✅ |
| Stage 3.3 | FAISS 벡터 인덱스 | ✅ |
| Stage 4 | Hybrid RAG 서비스 | ✅ |
| Task A | 마크다운 렌더링 + 대화 히스토리 | ✅ |
| Task B | KG ↔ RAG 통합 | ✅ |
| Task C | Metadata 텍스트 포함 재빌드 | ✅ |
| Task D | 종합 보고서 | ✅ |
| Task E | Graph 검색 N-hop BFS 강화 | ✅ |
| Task F | 배포 패키징 | ✅ |
