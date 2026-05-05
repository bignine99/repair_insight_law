# Frontend Integration Implementation Plan

> **For AI Agent:** Follow this plan task-by-task. Use the executing-plans skill.
> Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 기존 `251123_NNHomepage/src/app/repair_insight_law/` 코드에 3-Way RAG 백엔드를 연동하고, KG 탐색기 + 판례 검색 탭을 추가한다.

**Architecture:** 기존 Next.js 14 App Router 프로젝트 내 서브라우트를 수정. 하드코딩 JSON → API Route → Python retriever.py(Port 8501) + SQLite 실시간 쿼리로 전환. 신규 컴포넌트 2개(KGExplorer, CaseSearch) + API Route 3개 신규.

**Tech Stack:** Next.js 14, React 18, Chart.js, D3.js, Tailwind CSS v3.x, Python HTTPServer (retriever.py)

**Source Paths:**
- Frontend: `C:\Users\cho\Desktop\Temp\05 Code\251123_NNHomepage\src\app\repair_insight_law\`
- API Route: `C:\Users\cho\Desktop\Temp\05 Code\251123_NNHomepage\src\app\api\repair-insight-law\`
- Backend: `C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\service\retriever.py`
- Database: `C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\database\construction_defect_v3.db`

---

## Task 1: API Route — ask 수정 (MySQL → retriever.py 프록시)

**Files:** Modify: `src/app/api/repair-insight-law/ask/route.ts`

**현재:** 직접 MySQL + 코사인 유사도 + Gemini (154줄)  
**목표:** retriever.py:8501 프록시로 단순화 (3-Way RAG)

- [ ] **Step 1: route.ts를 프록시로 교체**

```typescript
import { NextRequest, NextResponse } from 'next/server';
export const dynamic = 'force-dynamic';
const RAG_BACKEND = process.env.RAG_BACKEND_URL || 'http://localhost:8501';

export async function POST(req: NextRequest) {
  try {
    const { question, history } = await req.json();
    if (!question) return NextResponse.json({ error: '질문을 입력해주세요.' }, { status: 400 });

    const response = await fetch(`${RAG_BACKEND}/api/ask`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: question, conv_history: history || [] }),
    });
    if (!response.ok) throw new Error(`Backend ${response.status}`);
    const data = await response.json();

    return NextResponse.json({
      answer: data.answer,
      model: 'gemini-2.5-flash (3-Way RAG)',
      sources: data.sources || [],
      search_stats: data.search_stats || {},
    });
  } catch (error: any) {
    console.error('RAG Proxy Error:', error);
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
```

- [ ] **Step 2: .env.local에 RAG_BACKEND_URL 추가**
- [ ] **Step 3: curl 테스트** → Expected: RAG 답변 JSON

---

## Task 2: API Route — stats 신규

**Files:** Create: `src/app/api/repair-insight-law/stats/route.ts`

- [ ] **Step 1: better-sqlite3 설치**

Run: `npm install better-sqlite3 @types/better-sqlite3`

- [ ] **Step 2: stats/route.ts 생성** (overview + yearly + projects 쿼리)
- [ ] **Step 3: 테스트** → Expected: `{"project_count":106,...}`

---

## Task 3: API Route — kg 프록시 신규

**Files:** Create: `src/app/api/repair-insight-law/kg/route.ts`

- [ ] **Step 1: retriever.py의 /kg 페이지를 프록시하는 route 생성**
- [ ] **Step 2: 테스트** → Expected: KG HTML 반환

---

## Task 4: page.tsx 탭 확장 (3→5)

**Files:** Modify: `src/app/repair_insight_law/page.tsx`

- [ ] **Step 1: activeTab 타입에 'kg' | 'cases' 추가** (line 22)
- [ ] **Step 2: import KGExplorer, CaseSearch 추가**
- [ ] **Step 3: Tab Bar에 KG탐색기, 판례검색 버튼 2개 추가** (line 352 이후)
- [ ] **Step 4: Content 영역에 KGExplorer, CaseSearch 렌더링 추가**
- [ ] **Step 5: onSubmit에 history 전달 추가**

---

## Task 5: KGExplorer.tsx 신규

**Files:** Create: `src/app/repair_insight_law/components/KGExplorer.tsx`

- [ ] **Step 1: iframe 기반 KG 탐색기 컴포넌트 생성**
  - 검색 바 + /api/repair-insight-law/kg 프록시 iframe
  - 노드 검색 → URL 파라미터 전달

---

## Task 6: CaseSearch.tsx 신규

**Files:** Create: `src/app/repair_insight_law/components/CaseSearch.tsx`

- [ ] **Step 1: 판례 검색 테이블 컴포넌트 생성**
  - /api/repair-insight-law/stats?type=projects 호출
  - 정렬, 필터, CSV 다운로드 기능

---

## Task 7: retriever.py CORS 추가

**Files:** Modify: `service/retriever.py`

- [ ] **Step 1: RAGHandler에 CORS 헤더 추가**
  - `Access-Control-Allow-Origin: *`
  - OPTIONS 메서드 핸들링

---

## Task 8: 서버 환경변수 설정

**Files:** Modify: `.env.local`

- [ ] **Step 1: 로컬 .env.local 설정**
```
RAG_BACKEND_URL=http://localhost:8501
LITIGATION_DB_PATH=C:/path/to/construction_defect_v3.db
```

---

## Task 9: 통합 테스트

- [ ] **Step 1: retriever.py 실행** → Port 8501
- [ ] **Step 2: NNHomepage dev 서버** → Port 3000
- [ ] **Step 3: 5개 탭 동작 확인**
  1. 종합분석 → 기존 차트 정상
  2. 세부분석 → 10개 메뉴 정상
  3. AI 챗봇 → 3-Way RAG 답변
  4. KG 탐색기 → 그래프 렌더링
  5. 판례 검색 → 106건 테이블
- [ ] **Step 4: verification-before-completion 스킬 실행**

---

## Spec Coverage

| PRD §8 항목 | Task |
|------------|------|
| 8.4.4 AI 법률자문 | Task 1 + 4 |
| 8.4.5 KG 탐색기 | Task 3 + 5 |
| 8.4.6 판례 검색 | Task 2 + 6 |
| 8.5 API Route | Task 1, 2, 3 |
| 8.8 배포 | Task 7, 8 |

> **Phase 2 (후속):** Dashboard.tsx/Dashboard2.tsx의 JSON→API 전환은 신규 기능 완성 후 진행.
