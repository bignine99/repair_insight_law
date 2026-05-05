

## 17. Phase 9: 히어로 파이프라인 누락 Stage 보완 (2026-05-03 13:10~13:35)

### 17.1 문제 식별

히어로 페이지의 데이터 파이프라인 섹션이 6-Stage(원본수집→온톨로지→추출→가공→정제→정규화)만 표시하고 있었으나, 실제 시스템 아키텍처에는 **Knowledge Graph 구축 단계**와 **Hybrid RAG 단계**가 누락되어 있었다.

### 17.2 보완 내용

기존 6-Stage → **8-Stage** 파이프라인으로 확장:

| Stage | 이름 | 신규 여부 |
|-------|------|-----------|
| 01 | 원본 수집 (PDF Collection & OCR) | 기존 |
| 02 | 온톨로지 설계 (Taxonomy Design) | 기존 |
| 03 | 데이터 추출 (3-Stage Extraction) | 기존 |
| 04 | 1차 가공 (Schema Evolution v1→v3) | 기존 |
| 05 | 데이터 정제 (Quality Assurance) | 기존 |
| 06 | 데이터 정규화 (Cardinality Optimization) | 기존 |
| **07** | **Knowledge Graph 구축** (11 Node Types, 10 Edge Types) | **신규** |
| **08** | **Hybrid RAG** (FAISS + SQL + KG → RRF Fusion) | **신규** |

### 17.3 모달 콘텐츠

Stage 07/08 카드 클릭 시 표시되는 상세 모달에 다음 정보 추가:
- **Stage 07**: 1,456 노드 / 5,449 엣지 / GraphML + D3.js 시각화 / 프로젝트-하자-시공사 관계 그래프
- **Stage 08**: 3-Way 검색(FAISS 의미검색 + SQL 정형검색 + KG 관계추론) → RRF 융합 → Gemini LLM 답변 생성

**파일 수정**: `page.tsx` 내 `PIPELINE_STAGES` 배열에 Stage 07/08 객체 추가

---

## 18. Phase 10: 특장점 갤러리 (Feature Showcase) 통합 (2026-05-03 13:35~22:00)

### 18.1 작업 배경

`.raw_data_litigation/images/` 폴더에 13장의 시스템 특장점 이미지(KG-RAG 아키텍처, 데이터 파이프라인 등)가 사전 제작되어 있었음. 이를 랜딩 페이지 최하단에 통합하여 사용자에게 기술적 차별점을 시각적으로 전달.

### 18.2 구현 상세

**`FeatureShowcaseSection` 컴포넌트 신규 구현:**

| 항목 | 내용 |
|------|------|
| 이미지 수 | 13장 (`/features/image00.jpg` ~ `image12.jpg`) |
| 레이아웃 | 홀수: 좌 이미지 + 우 설명 / 짝수: 좌 설명 + 우 이미지 (교차 레이아웃) |
| 라이트박스 | 클릭 시 전체 화면 오버레이 + 이전/다음 슬라이드 네비게이션 |
| 반응형 | 데스크탑 2컬럼 → 모바일 1컬럼 |
| 디자인 | Glassmorphism 패턴, Aurora Blob 배경, Navy/Accent/Slate 팔레트 |

**`FEATURE_SLIDES` 데이터 구조:**

| # | 제목 | 영문 부제 |
|---|------|-----------|
| 01 | KG-RAG 아키텍처 전체 개요 | Second Brain Architecture |
| 02 | 기존 RAG vs KG-RAG | Paradigm Shift in Search |
| 03 | 3-Way Hybrid 검색 | Triple Brain Search |
| 04 | Knowledge Graph 구조 | 1,456 Nodes Network |
| 05 | 데이터 파이프라인 8-Stage | End-to-End Pipeline |
| 06 | 하자 분류 온톨로지 | 20-Dimension Taxonomy |
| 07 | 판결 분석 대시보드 | Litigation Analytics |
| 08 | AI 법률 자문 챗봇 | Legal AI Advisor |
| 09 | 공간-공종 취약점 히트맵 | Vulnerability Matrix |
| 10 | 시공사별 패소 분석 | Constructor Risk Profile |
| 11 | 보증금 vs 판결금 비교 | Bond Coverage Analysis |
| 12 | 법원별 판결 경향 | Court Tendency Analysis |
| 13 | 담보연차별 인용률 추이 | Warranty Period Trend |

### 18.3 이미지 배포

- 원본: `.raw_data_litigation/images/` (로컬 전용)
- 배포: `public/features/image00.jpg~image12.jpg` (Next.js static assets)
- 최적화: 원본 PNG → JPG 변환 (용량 최적화)

---

## 19. Phase 11: Git 보안 스캔 + 커밋/푸시 (2026-05-03 22:00~22:10)

### 19.1 보안 스캔

커밋 전 전체 소스 코드에 대한 민감 정보 노출 검사 수행:

| 검사 대상 | 패턴 | 결과 |
|-----------|------|------|
| API 키 하드코딩 | `AIzaSy`, `GEMINI_API_KEY=` | ❌ 없음 |
| SSH 비밀번호 | `password`, `passwd` | ❌ 없음 |
| DB 접속 정보 | `mysql://`, `host=` | ❌ 없음 |
| .env 파일 커밋 | `.gitignore` 확인 | ✅ 제외됨 |

### 19.2 커밋 내용

```
commit 580c7b6 (main)
  43 files changed, 3,418 insertions(+)
  - 13장 특장점 이미지 (public/features/)
  - FeatureShowcaseSection 컴포넌트
  - 8-Stage 파이프라인 (Stage 07 KG + Stage 08 RAG)
  - stats/route.ts DB 경로 수정
```

---

## 20. Phase 12: 네이버 클라우드 프론트엔드 배포 (2026-05-03 22:10~23:15)

### 20.1 배포 전략

GitHub `git pull` 방식이 아닌 **SCP 직접 전송** 방식 채택.

**결정 이유 — GitHub 인증 실패 시행착오:**

| 단계 | 시도 | 결과 |
|------|------|------|
| 1 | `git fetch origin main` (HTTPS) | ❌ `could not read Username` — 서버에 GitHub 자격증명 없음 |
| 2 | `GIT_TERMINAL_PROMPT=0` 설정 후 재시도 | ❌ `terminal prompts disabled` — Private 리포지토리 확인 |
| 3 | 서버 SSH 키 확인 (`~/.ssh/`) | ❌ `authorized_keys`만 존재, GitHub용 키 없음 |
| 4 | `ssh-keygen -t ed25519` 서버에 키 생성 | ✅ 생성 완료 (`SHA256:n52bJu/...`) |
| 5 | GitHub Settings > SSH Keys 등록 시도 | ❌ GitHub 로그인 세션 만료 (브라우저 자동화 실패) |
| **6** | **SCP 직접 전송으로 전략 전환** | **✅ 성공** |

> **교훈**: Private 리포지토리의 서버 배포 시 SSH 키 사전 등록이 필수. 서버에 `id_ed25519` 키가 생성되었으나 GitHub에 미등록 상태이므로, 향후 `git pull` 기반 배포를 위해 등록 필요.

### 20.2 SCP 전송 파일 목록

| 카테고리 | 파일 수 | 대상 경로 |
|----------|---------|-----------|
| 페이지/컴포넌트 | 20개 (.tsx) | `/root/homepage/src/app/repair_insight_law/` |
| API 라우트 | 3개 (route.ts) | `/root/homepage/src/app/api/repair-insight-law/` |
| UI 컴포넌트 | 2개 (stat-card, section) | `/root/homepage/src/components/ui/` |
| 라이브러리 | 3개 (.ts) | `/root/homepage/src/app/repair_insight_law/lib/` |
| CSS | 1개 | `landing-effects.css` |
| 이미지 | 13개 (.jpg) | `/root/homepage/public/features/` |
| 설정 | 1개 (package.json) | `/root/homepage/` |

### 20.3 빌드 시행착오

#### 시행착오 1: npm install 의존성 충돌
```
npm error ERESOLVE unable to resolve dependency tree
npm error peerOptional nodemailer@"^7.0.7" from next-auth@4.24.13
```
**해결**: `npm install --legacy-peer-deps` 옵션으로 peer dependency 충돌 우회.

#### 시행착오 2: 1차 빌드 실패 — 모듈 누락 5건
```
Module not found: Can't resolve './DashboardSidebar'
Module not found: Can't resolve './DashboardMobileMenu'
Module not found: Can't resolve '../../lib/chart-config'
Module not found: Can't resolve '@/components/ui/stat-card'
Module not found: Can't resolve '@/components/ui/section'
```

**원인**: 로컬에서 SCP 전송 시 일부 파일 누락. `components/` 폴더의 전체 파일을 `Get-ChildItem`으로 나열한 결과, `DashboardSidebar.tsx`, `DashboardMobileMenu.tsx`가 미전송되었고, `lib/chart-config.ts`와 `@/components/ui/` 하위 파일도 서버에 부재.

**해결**: 누락 5개 파일 추가 SCP 전송 후 재빌드.

#### 2차 빌드 성공
```
✓ Build completed
├ ○ /repair_insight_law    80.3 kB   245 kB  (Static)
├ ƒ /api/repair-insight-law/ask   (Dynamic)
├ ƒ /api/repair-insight-law/kg    (Dynamic)
├ ƒ /api/repair-insight-law/stats (Dynamic)
```

### 20.4 PM2 재시작

```bash
pm2 restart ninetynine-hub
# → PID 308788, status: online, mem: 88.7MB
```

다른 서비스(`nn-backend`, `safetron-dashboard`, `stat-backend`, `youtube_graber`)에 영향 없음 확인.

---

## 21. Phase 13: 대시보드 상세페이지 DB 연동 수정 (2026-05-03 23:15~23:30)

### 21.1 문제 식별

프로덕션 배포 후 히어로 페이지는 정상이나, **세부분석 대시보드**에서 "데이터 로드 실패" 오류 발생. KG 탐색기에서도 `[object Object]` 에러 표시.

### 21.2 원인 분석

| 문제 | 원인 | 상세 |
|------|------|------|
| Stats API 500 에러 | SQLite DB 파일 부재 | `/root/repair_law/database/construction_defect_v3.db`가 서버에 없음 |
| DB 경로 불일치 | 코드의 Linux 경로 오류 | 코드: `/home/root/repair_law/...` → 실제: `/root/repair_law/...` |
| KG 탐색기 에러 | RAG 백엔드 미가동 | `localhost:8501`에 Python 서버가 없음 |

### 21.3 수정 과정

**1) DB 파일 전송:**
```bash
mkdir -p /root/repair_law/database
scp construction_defect_v3.db root@[SERVER_IP]:/root/repair_law/database/
```

**2) DB 경로 수정 (`stats/route.ts` line 14):**
```diff
-    return '/home/root/repair_law/database/construction_defect_v3.db';
+    return '/root/repair_law/database/construction_defect_v3.db';
```

> **시행착오**: 네이버 클라우드 Ubuntu에서 root 사용자의 홈 디렉토리는 `/root/`이지 `/home/root/`가 아님. 이는 Linux 표준과 일치하나, 개발 시 `/home/root/`로 잘못 지정.

**3) 재빌드 + PM2 재시작:**
```bash
npm run build && pm2 restart ninetynine-hub
```

**4) API 검증:**
```bash
curl http://localhost:3000/api/repair-insight-law/stats?type=overview
# → {"project_count":106,"defect_count":824,"avg_liability":77,...}
```

### 21.4 Git 커밋

```
commit fa9191a (main)
  1 file changed, 1 insertion(+), 1 deletion(-)
  fix: correct DB path for Naver Cloud server
```

---

## 22. Phase 14: Python RAG 백엔드 서버 배포 (2026-05-03 23:30~23:55)

### 22.1 배포 아키텍처

```
/root/repair_law/
├── service/
│   └── retriever.py          # 3-Way RAG 서버 (port 8501)
├── database/
│   └── construction_defect_v3.db  # SQLite (925KB)
├── embeddings/
│   ├── faiss_index.bin        # FAISS 벡터 인덱스 (14MB)
│   └── chunk_metadata.json    # 청크 메타데이터 (967KB)
├── graph/
│   ├── construction_defect_kg.graphml  # KG (1.1MB)
│   └── kg_interactive.html    # KG 시각화 (1.4MB)
├── structured_v2/             # 106건 JSON (KG/RAG 소스)
├── venv/                      # Python 가상환경
├── .env                       # GEMINI_API_KEY
└── requirements.txt           # 의존성 목록
```

### 22.2 Python 가상환경 구성

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**설치된 패키지 (핵심):**
| 패키지 | 버전 | 용도 |
|--------|------|------|
| `google-genai` | 1.74.0 | Gemini Embedding + LLM |
| `faiss-cpu` | 1.13.2 | 벡터 유사도 검색 |
| `numpy` | 2.4.4 | 벡터 연산 |
| `networkx` | 3.6.1 | Knowledge Graph 로드 (requirements.txt에 포함되나 retriever.py에서는 xml.etree로 직접 파싱) |

### 22.3 시행착오 상세

#### 시행착오 1: retriever.py BASE_DIR 경로 변경 — 인코딩 깨짐

**문제**: PowerShell의 `Set-Content`로 파일을 생성하면 한글이 깨짐.
```
SyntaxError: unterminated f-string literal (detected at line 83)
# f"세대수: {len(data.get('defect_items',[]))}건" → 깨진 인코딩
```

**시행착오 과정:**
1. PowerShell `-replace` 연산자로 BASE_DIR 변경 후 `Set-Content -Encoding UTF8`로 저장 → ❌ 한글 깨짐
2. SSH로 서버에서 `sed -i` 실행 → ❌ PowerShell이 `sed` 명령의 따옴표를 재해석
3. SSH로 서버에서 Python 인라인 코드 실행 → ❌ PowerShell이 Python 문법의 콤마/따옴표를 파싱 시도

**최종 해결**: 원본 retriever.py를 SCP로 그대로 전송한 뒤, 별도 Python 스크립트(`fix_path.py`)를 작성하여 서버에서 `re.sub()`으로 경로만 치환.

```python
# fix_path.py
content = re.sub(r"BASE_DIR = r'[^']*'", "BASE_DIR = '/root/repair_law'", content)
```

> **교훈**: Windows PowerShell → SSH → 서버 명령 체인에서 따옴표/이스케이프가 3중으로 해석됨. 복잡한 문자열 조작은 반드시 **별도 스크립트 파일**로 전송하여 실행할 것.

#### 시행착오 2: RAG API 테스트 — curl JSON 전달 실패

**문제**: SSH를 통한 `curl -d '{"query":"test"}'` 명령에서 JSON이 깨짐.
```
Invalid \escape: line 1 column 9 (char 8)
```

**원인**: PowerShell이 `\` 문자와 `"` 문자를 이스케이프 처리하여 서버에 도달 시 `\q`와 같은 잘못된 이스케이프 시퀀스가 포함됨.

**시행착오 과정:**
1. `curl -d '{"query":"test"}'` → ❌ `Invalid \escape`
2. `curl -d '{""query"": ""test""}'` → ❌ `Expecting property name`
3. `echo '...' | curl -d @-` → ❌ 동일 이스케이프 문제

**최종 해결**: Python 테스트 스크립트(`test_rag.py`)를 작성하여 서버에 SCP 전송 후 실행.

```python
# test_rag.py — urllib.request로 직접 HTTP 요청
data = json.dumps({"query": "test"}).encode("utf-8")
resp = urllib.request.urlopen(req, timeout=30)
# → answer: "죄송합니다..." / sources: 6 / FAISS: 10
```

### 22.4 PM2 등록 + 서비스 시작

```bash
pm2 start /root/repair_law/service/retriever.py \
  --name repair-law-rag \
  --interpreter /root/repair_law/venv/bin/python3 \
  --cwd /root/repair_law
pm2 save
```

**PM2 프로세스 현황 (최종):**

| ID | Name | Status | Memory | Port |
|----|------|--------|--------|------|
| 0 | ninetynine-hub | online | 116.9MB | 3000 |
| 7 | **repair-law-rag** | **online** | **131.2MB** | **8501** |
| 6 | safetron-dashboard | online | 61.1MB | — |
| 1 | nn-backend | online | 152.3MB | — |
| 3 | stat-backend | online | 129.6MB | — |
| 4 | youtube_graber | online | 89.0MB | — |

### 22.5 RAG 서버 로드 확인

```
[1/4] Loading knowledge stores...
  FAISS: 1139 vectors loaded
  Chunk texts: 1139 loaded from metadata
  SQLite: connected
  Graph: 1456 nodes in adjacency
[4/4] Starting RAG server on http://localhost:8501
  3-Way: FAISS(1139) + SQL + Graph(1456)
  LLM: gemini-2.0-flash
  🚀 http://localhost:8501
```

### 22.6 프로덕션 검증 결과

| 페이지 | 상태 | 검증 내용 |
|--------|------|-----------|
| 히어로 랜딩 | ✅ | 8-Stage 파이프라인 + 특장점 갤러리 13장 + 라이트박스 |
| 종합분석 대시보드 | ✅ | 책임제한 분석 차트, 시공사별 레이더 차트 |
| 세부분석 대시보드 | ✅ | 31,871건 분석, 106곳, ₩2,504.3억 KPI |
| AI 챗봇 검색 | ✅ | "방수공사 하자" 질의 → Gemini LLM 답변 정상 수신 |
| KG 탐색기 | ✅ | 106개 프로젝트, 1,456 노드 인터랙티브 그래프 렌더링 |

---

## 23. 향후 과업 (업데이트)

### 23.1 완료된 항목 (Phase 12~14에서 해결)
- ~~네이버 클라우드 배포~~ → ✅ **2026-05-03 완료**
- ~~DB/KG/FAISS 파일 전송~~ → ✅ **SCP로 전송 완료**
- ~~retriever.py PM2 등록~~ → ✅ **`repair-law-rag` (ID 7)**
- ~~Stats API DB 경로 수정~~ → ✅ **`/root/repair_law/...`**

### 23.2 미완료 항목
- **GitHub SSH 키 등록**: 서버의 `id_ed25519` 공개키를 GitHub Settings > SSH Keys에 등록 → `git pull` 기반 배포 자동화
- P104 별지 30페이지 수동 추출
- 8건 비율 미기재 보완
- P057 confidence 표준화

---
