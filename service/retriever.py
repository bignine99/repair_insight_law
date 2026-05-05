"""
Stage 4: Hybrid RAG Retriever + Web Chat UI
3-Way 검색 (FAISS + SQL + Graph) → RRF 융합 → Gemini LLM 답변

Usage: python service/retriever.py
       → http://localhost:8501
"""
import json, os, sys, glob, sqlite3, re, time
import numpy as np
import faiss
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs
import threading

sys.stdout.reconfigure(encoding='utf-8')
from google import genai

# === Configuration ===
BASE_DIR = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
DB_PATH = os.path.join(BASE_DIR, 'database', 'construction_defect_v3.db')
FAISS_PATH = os.path.join(BASE_DIR, 'embeddings', 'faiss_index.bin')
META_PATH = os.path.join(BASE_DIR, 'embeddings', 'chunk_metadata.json')
STRUCTURED_DIR = os.path.join(BASE_DIR, 'structured_v2')
GRAPHML_PATH = os.path.join(BASE_DIR, 'graph', 'construction_defect_kg.graphml')

# Load API key from .env file (not hardcoded for security)
def _load_env():
    env_path = os.path.join(BASE_DIR, '.env')
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    k, v = line.split('=', 1)
                    os.environ[k.strip()] = v.strip()

_load_env()
API_KEY = os.environ.get('GEMINI_API_KEY', '')
if not API_KEY:
    print("ERROR: GEMINI_API_KEY not found. Create .env file with GEMINI_API_KEY=your_key")
    sys.exit(1)

EMBED_MODEL = "gemini-embedding-001"
LLM_MODEL = "gemini-2.0-flash"
PORT = 8501

client = genai.Client(api_key=API_KEY)

# ============================================================
# 1. Load all 3 knowledge stores
# ============================================================
print("[1/4] Loading knowledge stores...")

# FAISS
faiss_index = faiss.read_index(FAISS_PATH)
faiss_meta = json.load(open(META_PATH, 'r', encoding='utf-8'))
print(f"  FAISS: {faiss_index.ntotal} vectors loaded")

# Load chunk texts (from metadata if available, else rebuild)
if faiss_meta and 'text' in faiss_meta[0]:
    chunk_texts = [m.get('text', '') for m in faiss_meta]
    print(f"  Chunk texts: {len(chunk_texts)} loaded from metadata")
else:
    print("  Chunk texts: rebuilding from JSON files...")
    chunk_texts = []
    for jf in sorted(glob.glob(os.path.join(STRUCTURED_DIR, '*_judgment.json'))):
        data = json.load(open(jf, 'r', encoding='utf-8'))
        proj = data['project']
        pid, pname = proj['project_id'], proj.get('project_name', '')
        court = proj.get('court_name', '')
        jdate = proj.get('judgment_date', '')

        parties = ""
        for p in data.get('parties', []):
            ratio = p.get('liability_ratio')
            rt = f" (책임비율 {ratio*100:.0f}%)" if ratio else ""
            parties += f"  - {p.get('party_role','')}: {p.get('party_name','')}{rt}\n"

        chunk_texts.append(
            f"프로젝트: {pname} ({pid})\n사건번호: {proj.get('case_no','')}\n"
            f"법원: {court}\n판결일: {jdate}\n소재지: {proj.get('location','')}\n"
            f"세대수: {proj.get('total_units','')}세대\n당사자:\n{parties}"
            f"하자항목 수: {len(data.get('defect_items',[]))}건"
        )

        for d in data.get('defect_items', []):
            if not d.get('defect_id'): continue
            cause = d.get('cause_profile') or {}
            txt = (
                f"프로젝트: {pname} ({pid})\n하자항목: {d['defect_id']}\n"
                f"공종대분류: {d.get('work_class','')}\n공사유형: {d.get('work_type_standard','')}\n"
                f"공종상세: {d.get('work_type_detail','')}\n하자유형: {d.get('defect_type','')}\n"
                f"위치: {d.get('location_space','')}\n담보연차: {d.get('warranty_year','')}\n"
                f"판결결과: {d.get('judgment_result','')}\n"
                f"주원인: {cause.get('primary_cause','')}"
            )
            secs = cause.get('secondary_causes', [])
            if secs:
                txt += f"\n부원인: {', '.join(secs)}"
            lr = cause.get('liability_ratio')
            if lr:
                txt += f"\n책임제한비율: {lr*100:.0f}%"
            chunk_texts.append(txt)

        for lb in data.get('liability_aggregation', []):
            fa = lb.get('final_liability_amount')
            if not fa: continue
            chunk_texts.append(
                f"프로젝트: {pname} ({pid})\n배상책임 대상: {lb.get('responsible_party','')}\n"
                f"보수비 소계: {(lb.get('repair_cost_subtotal') or 0):,.0f}원\n"
                f"최종 배상액: {fa:,.0f}원"
            )
    print(f"  Chunk texts: {len(chunk_texts)} rebuilt from JSON")



# SQLite
db = sqlite3.connect(DB_PATH, check_same_thread=False)
db.row_factory = sqlite3.Row
print(f"  SQLite: connected")

# Graph adjacency (lightweight)
graph_adj = {}
try:
    import xml.etree.ElementTree as ET
    tree = ET.parse(GRAPHML_PATH)
    ns = {'g': 'http://graphml.graphdrawing.org/xmlns'}
    root = tree.getroot()
    for edge in root.iter('{http://graphml.graphdrawing.org/xmlns}edge'):
        s = edge.get('source', '')
        t = edge.get('target', '')
        if s and t:
            graph_adj.setdefault(s, []).append(t)
            graph_adj.setdefault(t, []).append(s)
    print(f"  Graph: {len(graph_adj)} nodes in adjacency")
except Exception as e:
    print(f"  Graph: skipped ({e})")

print("[1/4] All stores loaded.\n")


# ============================================================
# 2. Search Functions
# ============================================================

def search_faiss(query, top_k=10):
    """Semantic vector search"""
    r = client.models.embed_content(
        model=EMBED_MODEL, contents=query,
        config={'task_type': 'RETRIEVAL_QUERY'}
    )
    qv = np.array([r.embeddings[0].values], dtype='float32')
    faiss.normalize_L2(qv)
    D, I = faiss_index.search(qv, top_k)
    results = []
    for score, idx in zip(D[0], I[0]):
        if idx < len(chunk_texts):
            results.append({
                'source': 'FAISS',
                'score': float(score),
                'text': chunk_texts[idx],
                'meta': faiss_meta[idx],
                'id': f"faiss_{idx}"
            })
    return results


def search_sql(query, top_k=10):
    """Structured SQL search based on keyword extraction"""
    keywords = re.findall(r'[가-힣]+', query)
    if not keywords:
        return []

    results = []
    # Search defect items
    conditions = []
    params = []
    for kw in keywords:
        conditions.append(
            "(d.defect_id LIKE ? OR d.work_class LIKE ? OR "
            "d.work_type_standard LIKE ? OR d.defect_type LIKE ? OR "
            "d.location_space LIKE ? OR d.work_type_detail LIKE ?)"
        )
        params.extend([f'%{kw}%'] * 6)

    if conditions:
        sql = f"""
        SELECT p.project_id, p.project_name, p.case_no, p.court_name,
               d.defect_id, d.work_class, d.work_type_standard,
               d.defect_type, d.location_space, d.judgment_result,
               d.warranty_year, d.work_type_detail
        FROM defect_items d
        JOIN projects p ON d.project_id = p.project_id
        WHERE {' OR '.join(conditions)}
        LIMIT {top_k}
        """
        try:
            rows = db.execute(sql, params).fetchall()
            for i, row in enumerate(rows):
                txt = (
                    f"프로젝트: {row['project_name']} ({row['project_id']})\n"
                    f"사건번호: {row['case_no']}\n법원: {row['court_name']}\n"
                    f"하자항목: {row['defect_id']}\n공종: {row['work_class']}\n"
                    f"공사유형: {row['work_type_standard']}\n하자유형: {row['defect_type']}\n"
                    f"위치: {row['location_space']}\n판결결과: {row['judgment_result']}"
                )
                results.append({
                    'source': 'SQL',
                    'score': 1.0 - i * 0.05,
                    'text': txt,
                    'meta': {'project_id': row['project_id'], 'defect_id': row['defect_id']},
                    'id': f"sql_{row['project_id']}_{row['defect_id']}"
                })
        except Exception as e:
            print(f"  SQL error: {e}")

    return results


def search_graph(query, top_k=10):
    """Graph-based N-hop relationship search with BFS scoring"""
    keywords = re.findall(r'[가-힣]+', query)
    if not keywords:
        return []

    results = []
    seen_ids = set()

    # Phase 1: Find seed nodes matching keywords
    seed_nodes = []
    for node_id in graph_adj:
        match_count = sum(1 for kw in keywords if kw in node_id)
        if match_count > 0:
            seed_nodes.append((node_id, match_count))

    seed_nodes.sort(key=lambda x: -x[1])
    seed_nodes = seed_nodes[:5]  # Top 5 seeds

    # Phase 2: BFS 2-hop expansion from each seed
    for seed_id, match_score in seed_nodes:
        visited = {seed_id}
        frontier = [seed_id]
        hop_nodes = {0: [seed_id]}

        for hop in range(1, 3):  # 2-hop
            next_frontier = []
            for nid in frontier:
                for neighbor in (graph_adj.get(nid) or []):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        next_frontier.append(neighbor)
            hop_nodes[hop] = next_frontier
            frontier = next_frontier

        # Build context text from expansion
        direct = hop_nodes.get(1, [])[:8]
        indirect = hop_nodes.get(2, [])[:5]
        conn_count = len(graph_adj.get(seed_id, []))

        # Find connected projects
        connected_projects = [n for n in direct if n.startswith('P')]

        txt = f"KG 노드: {seed_id} (연결: {conn_count}개)\n"
        if connected_projects:
            txt += f"관련 프로젝트: {', '.join(connected_projects[:5])}\n"
        txt += f"1-hop 연결: {', '.join(direct)}\n"
        if indirect:
            txt += f"2-hop 연결: {', '.join(indirect)}"

        score = min(1.0, 0.5 + match_score * 0.15 + conn_count * 0.02)

        if seed_id not in seen_ids:
            seen_ids.add(seed_id)
            results.append({
                'source': 'Graph',
                'score': score,
                'text': txt,
                'meta': {
                    'node_id': seed_id,
                    'neighbors': conn_count,
                    'connected_projects': connected_projects[:5]
                },
                'id': f"graph_{seed_id}"
            })

    return results[:top_k]


# ============================================================
# 3. RRF Fusion + LLM Answer
# ============================================================

def rrf_fusion(result_lists, k=60):
    """Reciprocal Rank Fusion across multiple result lists"""
    scores = {}
    doc_map = {}

    for results in result_lists:
        for rank, doc in enumerate(results):
            did = doc['id']
            scores[did] = scores.get(did, 0) + 1.0 / (k + rank + 1)
            if did not in doc_map:
                doc_map[did] = doc

    ranked = sorted(scores.items(), key=lambda x: -x[1])
    return [doc_map[did] for did, _ in ranked]


def generate_answer(question, contexts, conv_history=None, max_contexts=12):
    """Generate LLM answer grounded in retrieved contexts"""
    ctx_text = ""
    source_map = {} # project_id -> max_score
    
    for i, ctx in enumerate(contexts[:max_contexts]):
        ctx_text += f"\n--- 근거자료 {i+1} [{ctx['source']}] ---\n{ctx['text']}\n"
        pid = ctx.get('meta', {}).get('project_id', '')
        if pid:
            score = ctx.get('score', 0)
            if pid not in source_map or score > source_map[pid]:
                source_map[pid] = score

    # Fetch metadata for sources from DB
    sources_rich = []
    if source_map:
        try:
            placeholders = ','.join(['?'] * len(source_map))
            cursor = db.execute(f"SELECT project_id, case_no, court_name, project_name FROM projects WHERE project_id IN ({placeholders})", list(source_map.keys()))
            rows = cursor.fetchall()
            for row in rows:
                pid = row['project_id']
                sources_rich.append({
                    'project_id': pid,
                    'case_no': row['case_no'],
                    'court': row['court_name'],
                    'constructor': row['project_name'],
                    'score': source_map[pid]
                })
        except Exception as e:
            print(f"  Metadata fetch error: {e}")
            # Fallback to IDs if DB fails
            sources_rich = [{'project_id': pid, 'score': s, 'case_no': pid, 'court': '', 'constructor': ''} for pid, s in source_map.items()]

    # Build conversation context
    history_text = ""
    if conv_history:
        for msg in conv_history[-4:]:
            role = '사용자' if msg.get('role') == 'user' else 'AI'
            history_text += f"\n{role}: {msg.get('text', '')[:200]}\n"

    system_prompt = """당신은 건설 하자 소송 전문 AI 법률 자문입니다.
반드시 제공된 판례 데이터에 근거하여 답변하세요.

[답변 규칙]
1. 답변 형식:
   1. 핵심 요약 (2-3문장)
   2. 상세 분석 (판례 근거 인용)
   3. 실무 대응 방안 (시공 중 / 시공 후 / 소송 중)
   4. 출처 판례 목록
2. 마크다운 기호 제한:
   - '#' 기호(헤더)를 절대 사용하지 마세요. 제목은 숫자로 시작하는 텍스트로만 작성하세요.
   - '**' 또는 '*' 를 사용한 굵게/기울임 표시를 절대 하지 마세요.
   - 단, 불렛 포인트(목록)를 위한 '*' 기호는 사용 가능합니다.
3. 근거 없는 내용은 절대 작성하지 마세요."""

    prompt = f"""{system_prompt}

=== 검색된 판례 데이터 ({len(contexts[:max_contexts])}건) ===
{ctx_text}
"""
    if history_text:
        prompt += f"\n=== 이전 대화 ===\n{history_text}\n"

    prompt += f"""\n=== 현재 질문 ===
{question}

위 판례 데이터에 근거하여 답변하세요."""

    try:
        response = client.models.generate_content(
            model=LLM_MODEL,
            contents=prompt
        )
        answer = response.text
        return answer, sources_rich
    except Exception as e:
        return f"LLM 오류: {e}", sources_rich


def process_query(question, conv_history=None):
    """Full RAG pipeline: 3-way search → RRF → LLM"""
    print(f"\n{'='*60}")
    print(f"질의: {question}")

    # 1. 3-Way parallel search
    faiss_results = search_faiss(question, top_k=10)
    sql_results = search_sql(question, top_k=8)
    graph_results = search_graph(question, top_k=5)

    print(f"  FAISS: {len(faiss_results)} | SQL: {len(sql_results)} | Graph: {len(graph_results)}")

    # 2. RRF Fusion
    fused = rrf_fusion([faiss_results, sql_results, graph_results])
    print(f"  RRF 융합: {len(fused)}건 → 상위 12건 사용")

    # 3. LLM Answer
    answer, sources = generate_answer(question, fused, conv_history)
    print(f"  출처: {len(sources)}건 식별됨")

    return {
        'answer': answer,
        'sources': sources,
        'search_stats': {
            'faiss': len(faiss_results),
            'sql': len(sql_results),
            'graph': len(graph_results),
            'fused': len(fused)
        }
    }


# ============================================================
# 4. Web Chat UI
# ============================================================

HTML_UI = """<!DOCTYPE html>
<html lang="ko"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>건설하자 AI 법률자문 — Repair Insight Law</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&display=swap" rel="stylesheet">
<script src="https://cdn.tailwindcss.com"></script>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script>
tailwind.config={theme:{extend:{colors:{navy:'#061E4A',accent:'#3B82F6',emerald:'#10B981',warning:'#F97316'},fontFamily:{sans:['Pretendard','Noto Sans KR','sans-serif'],outfit:['Outfit','sans-serif']}}}}
</script>
<style>
body{background:#FFFFFF;color:#1E293B;-webkit-font-smoothing:antialiased;height:100vh;display:flex;flex-direction:column}
.header-title{font-size:22px;color:#061E4A;font-weight:700;letter-spacing:-0.02em}
header{background:#FFFFFF;padding:14px 28px;border-bottom:1px solid #F1F5F9;display:flex;align-items:center;gap:16px}
header .badge{background:#F0F4FF;border:1px solid #DBEAFE;border-radius:2px;padding:3px 10px;font-size:10px;color:#1E40AF;font-family:'Outfit',sans-serif;font-weight:600;text-transform:uppercase;letter-spacing:0.05em}
.chat-area{flex:1;overflow-y:auto;padding:28px;max-width:900px;width:100%;margin:0 auto}
.msg{margin-bottom:20px;animation:fadeIn .3s ease}
@keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
.msg-user{text-align:right}
.msg-user .bubble{background:#061E4A;color:#fff;display:inline-block;padding:12px 18px;border-radius:2px;max-width:70%;text-align:left;font-size:14px;line-height:1.6}
.msg-ai .bubble{background:#F8FAFC;border:1px solid #F1F5F9;padding:16px 20px;border-radius:2px;max-width:85%;font-size:14px;line-height:1.8;color:#1E293B}
.msg-ai .bubble h1,.msg-ai .bubble h2,.msg-ai .bubble h3{color:#061E4A;margin:12px 0 6px;font-size:15px;font-weight:700}
.msg-ai .bubble strong{color:#061E4A;font-weight:700}
.msg-ai .bubble li{margin-left:16px;margin-bottom:4px}
.msg-ai .bubble code{background:#F1F5F9;padding:1px 5px;border-radius:2px;font-size:13px;color:#3B82F6}
.msg-ai .bubble ul,.msg-ai .bubble ol{margin:6px 0 6px 20px}
.msg-ai .bubble p{margin:4px 0}
.msg-ai .bubble table{border-collapse:collapse;margin:8px 0;width:100%;font-size:13px}
.msg-ai .bubble th,.msg-ai .bubble td{border:1px solid #E2E8F0;padding:6px 10px;text-align:left}
.msg-ai .bubble th{background:#F8FAFC;color:#061E4A;font-weight:600;font-size:11px;text-transform:uppercase;font-family:'Outfit',sans-serif}
.sources{margin-top:10px;padding:8px 12px;background:#F0FDF4;border-left:3px solid #10B981;border-radius:2px;font-size:11px;color:#475569}
.sources a{color:#3B82F6;text-decoration:none;padding:2px 6px;border:1px solid #DBEAFE;border-radius:2px;margin:0 2px;transition:.2s;font-family:'Outfit',sans-serif}
.sources a:hover{background:#EFF6FF;border-color:#3B82F6}
.stats{font-size:10px;color:#94A3B8;margin-top:6px;font-family:'Outfit',sans-serif}
.input-area{background:#FFFFFF;border-top:1px solid #F1F5F9;padding:16px 28px}
.input-wrap{max-width:900px;margin:0 auto;display:flex;gap:10px}
#q{flex:1;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:2px;padding:14px 18px;color:#1E293B;font-size:14px;outline:none;font-family:'Pretendard',sans-serif}
#q:focus{border-color:#3B82F6;box-shadow:0 0 0 3px rgba(59,130,246,.1)}
#q::placeholder{color:#94A3B8}
#send{background:#061E4A;border:none;border-radius:2px;padding:14px 24px;color:#fff;font-weight:700;cursor:pointer;font-size:13px;transition:.2s;font-family:'Outfit',sans-serif;text-transform:uppercase;letter-spacing:0.05em}
#send:hover{background:#0C2D6B}
#send:disabled{opacity:.5;cursor:not-allowed}
.loading{display:inline-block;width:18px;height:18px;border:2px solid #E2E8F0;border-top-color:#3B82F6;border-radius:50%;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.welcome{text-align:center;padding:80px 20px;color:#64748B}
.welcome h2{color:#061E4A;font-size:22px;margin-bottom:12px;font-weight:700}
.welcome p{font-size:14px;line-height:1.8;color:#64748B}
.example{display:inline-block;background:#FFFFFF;border:1px solid #E2E8F0;border-radius:2px;padding:8px 14px;margin:6px;font-size:12px;color:#475569;cursor:pointer;transition:.2s}
.example:hover{border-color:#3B82F6;color:#3B82F6;background:#F0F4FF}
.nav-link{font-family:'Outfit',sans-serif;font-size:11px;padding:4px 12px;border:1px solid #E2E8F0;border-radius:2px;color:#94A3B8;text-decoration:none;font-weight:600;transition:.2s}
.nav-link:hover{border-color:#3B82F6;color:#3B82F6}
.clear-btn{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:2px;padding:14px 16px;color:#94A3B8;cursor:pointer;font-size:12px;transition:.2s}
.clear-btn:hover{border-color:#EF4444;color:#EF4444}
</style></head><body>
<header>
 <h1 class="header-title">건설하자 AI 법률자문</h1>
 <span class="badge">106 Cases / 3-Way RAG</span>
 <span class="badge">FAISS + SQL + KG</span>
 <div style="margin-left:auto"></div>
</header>
<div class="chat-area" id="chat">
 <div class="welcome">
  <h2>건설 하자 소송 AI 자문 시스템</h2>
  <p>106건의 실제 판례 데이터에 근거하여 답변합니다.<br>아래 예시를 클릭하거나 질문을 입력하세요.</p>
  <div style="margin-top:24px">
   <div class="example" onclick="askExample(this)">지하 방수공사에서 가장 문제가 되었던 점은?</div>
   <div class="example" onclick="askExample(this)">균열 하자의 판결 경향과 시공사 대응 방안</div>
   <div class="example" onclick="askExample(this)">책임제한비율 70% 이상 적용된 사례</div>
   <div class="example" onclick="askExample(this)">롯데건설 관련 소송 현황</div>
  </div>
 </div>
</div>
<div class="input-area">
 <div class="input-wrap">
  <input id="q" placeholder="건설 하자 소송에 대해 질문하세요..." autocomplete="off">
  <button id="send" onclick="ask()">질문하기</button>
  <button onclick="clearChat()" class="clear-btn" title="대화 초기화">초기화</button>
 </div>
</div>
<footer style="border-top:1px solid #F1F5F9;padding:12px 28px;display:flex;justify-content:space-between;align-items:center">
 <a href="https://www.ninetynine99.co.kr/" target="_blank" rel="noopener noreferrer" style="color:#BFBFBF;font-size:11pt;text-decoration:none;font-family:'Outfit',sans-serif">https://www.ninetynine99.co.kr/</a>
 <span style="color:#BFBFBF;font-size:11pt;font-family:'Outfit',sans-serif">2026 &copy; All Right Reserved by Ninetynine Inc.</span>
</footer>
<script>
const chat=document.getElementById('chat'),q=document.getElementById('q'),send=document.getElementById('send');
const history=[];
q.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();ask()}});

function askExample(el){q.value=el.textContent;ask()}

function clearChat(){
 history.length=0;
 chat.innerHTML=`<div class="welcome"><h2>건설 하자 소송 AI 자문 시스템</h2><p>106건의 실제 판례 데이터에 근거하여 답변합니다.<br>아래 예시를 클릭하거나 질문을 입력하세요.</p><div style="margin-top:24px"><div class="example" onclick="askExample(this)">지하 방수공사에서 가장 문제가 되었던 점은?</div><div class="example" onclick="askExample(this)">균열 하자의 판결 경향과 시공사 대응 방안</div><div class="example" onclick="askExample(this)">책임제한비율 70% 이상 적용된 사례</div><div class="example" onclick="askExample(this)">롯데건설 관련 소송 현황</div></div></div>`;
}

function ask(){
 const text=q.value.trim();
 if(!text)return;
 const w=chat.querySelector('.welcome');
 if(w)w.remove();
 history.push({role:'user',text:text});
 chat.innerHTML+=`<div class="msg msg-user"><div class="bubble">${esc(text)}</div></div>`;
 const lid='ld_'+Date.now();
 chat.innerHTML+=`<div class="msg msg-ai" id="${lid}"><div class="bubble"><div class="loading"></div> 3개 소스에서 검색 중...</div></div>`;
 chat.scrollTop=chat.scrollHeight;
 q.value='';send.disabled=true;

 fetch('/repair-law/api/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:text,history:history.slice(-6)})})
 .then(r=>r.json())
 .then(d=>{
  const el=document.getElementById(lid);
  const rendered=typeof marked!=='undefined'&&marked.parse?marked.parse(d.answer||''):fallbackMd(d.answer||'');
  let html=rendered;
  if(d.sources&&d.sources.length){
   const links=d.sources.map(s=>{const label=typeof s==='string'?s:(s.project_id||s.case_no||'');return `<a href="/repair-law/kg?node=${label}" target="_blank" title="${label}">${label}</a>`}).join(' ');
   html+=`<div class="sources">출처: ${links} <span style="color:#94A3B8;margin-left:8px">KG 그래프로 이동</span></div>`;
  }
  if(d.search_stats){
   const s=d.search_stats;
   html+=`<div class="stats">FAISS:${s.faiss} / SQL:${s.sql} / Graph:${s.graph} > RRF:${s.fused}</div>`;
  }
  el.querySelector('.bubble').innerHTML=html;
  history.push({role:'ai',text:d.answer||''});
  chat.scrollTop=chat.scrollHeight;
 })
 .catch(e=>{
  document.getElementById(lid).querySelector('.bubble').innerHTML='<span style="color:#EF4444">오류: '+e.message+'</span>';
 })
 .finally(()=>send.disabled=false);
}

function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}

function fallbackMd(t){
 return t.replace(/^### (.+)$/gm,'<h3>$1</h3>').replace(/^## (.+)$/gm,'<h2>$1</h2>').replace(/^# (.+)$/gm,'<h1>$1</h1>').replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>').replace(/\\*(.+?)\\*/g,'<em>$1</em>').replace(/`([^`]+)`/g,'<code>$1</code>').replace(/^- (.+)$/gm,'<li>$1</li>').replace(/^\\d+\\. (.+)$/gm,'<li>$1</li>').replace(/\\n/g,'<br>');
}
</script></body></html>"""


# HTML paths
KG_HTML_PATH = os.path.join(BASE_DIR, 'graph', 'kg_interactive.html')
COMPARATOR_HTML_PATH = os.path.join(BASE_DIR, 'public', 'case_comparator.html')
MAP_HTML_PATH = os.path.join(BASE_DIR, 'public', 'litigation_map.html')
GEOCODED_JSON_PATH = os.path.join(BASE_DIR, 'public', 'geocoded_projects.json')
PREDICTOR_HTML_PATH = os.path.join(BASE_DIR, 'public', 'verdict_predictor.html')
STATUS_HTML_PATH = os.path.join(BASE_DIR, 'public', 'system_status.html')
REPORT_HTML_PATH = os.path.join(BASE_DIR, 'public', 'report_generator.html')
TIMELINE_HTML_PATH = os.path.join(BASE_DIR, 'public', 'legal_timeline.html')


# ============================================================
# 6. Comparison API helpers
# ============================================================

def get_projects_list():
    """Return all projects with basic info for selector"""
    rows = db.execute("""
        SELECT p.project_id, p.case_no, p.project_name, p.court_name,
               p.judgment_date, p.location, p.total_units,
               (SELECT GROUP_NAME FROM (
                   SELECT contractor_group AS GROUP_NAME FROM parties
                   WHERE project_id=p.project_id AND contractor_group IS NOT NULL LIMIT 1
               )) as contractor,
               (SELECT MAX(liability_ratio) FROM parties
                WHERE project_id=p.project_id AND party_role LIKE '%시공사%') as liability_ratio,
               (SELECT SUM(final_liability_amount) FROM liability_aggregation
                WHERE project_id=p.project_id) as total_judgment
        FROM projects p ORDER BY p.project_id
    """).fetchall()
    results = []
    for r in rows:
        d = dict(r)
        # Add defect_types for each project
        defect_rows = db.execute(
            "SELECT DISTINCT defect_type FROM defect_items WHERE project_id=? AND defect_type IS NOT NULL",
            (d['project_id'],)
        ).fetchall()
        d['defect_types'] = [dr[0] for dr in defect_rows]
        results.append(d)
    return results


def get_project_detail(pid):
    """Return comprehensive project details for comparison"""
    proj = db.execute("SELECT * FROM projects WHERE project_id=?", (pid,)).fetchone()
    if not proj:
        return None
    result = {'project': dict(proj)}

    # Parties
    result['parties'] = [dict(r) for r in
        db.execute("SELECT * FROM parties WHERE project_id=?", (pid,)).fetchall()]

    # Defect items summary
    defects = [dict(r) for r in
        db.execute("SELECT * FROM defect_items WHERE project_id=?", (pid,)).fetchall()]
    result['defect_items'] = defects

    # Stats
    total_d = len([d for d in defects if d.get('item_type') == '하자'])
    accepted = len([d for d in defects if d.get('item_type') == '하자' and d.get('judgment_result') == 'ACCEPTED'])
    result['stats'] = {
        'total_defects': total_d,
        'accepted': accepted,
        'acceptance_rate': round(accepted / total_d * 100, 1) if total_d else 0,
        'work_class_dist': {},
        'defect_type_dist': {},
        'location_dist': {},
    }
    for d in defects:
        if d.get('item_type') != '하자':
            continue
        wc = d.get('work_class') or '기타'
        dt = d.get('defect_type') or '기타'
        ls = d.get('location_space') or '기타'
        result['stats']['work_class_dist'][wc] = result['stats']['work_class_dist'].get(wc, 0) + 1
        result['stats']['defect_type_dist'][dt] = result['stats']['defect_type_dist'].get(dt, 0) + 1
        result['stats']['location_dist'][ls] = result['stats']['location_dist'].get(ls, 0) + 1

    # Liability
    result['liability'] = [dict(r) for r in
        db.execute("SELECT * FROM liability_aggregation WHERE project_id=?", (pid,)).fetchall()]
    result['total_judgment'] = sum((l.get('final_liability_amount') or 0) for l in result['liability'])

    # Bonds
    result['bonds'] = [dict(r) for r in
        db.execute("SELECT * FROM warranty_bonds WHERE project_id=?", (pid,)).fetchall()]
    result['total_bond'] = sum((b.get('bond_amount') or 0) for b in result['bonds'])

    return result


def compare_ai_analysis(project_ids):
    """AI-powered comparison of 2-3 projects"""
    details = []
    for pid in project_ids:
        d = get_project_detail(pid)
        if d:
            details.append(d)
    if len(details) < 2:
        return {'error': '비교를 위해 최소 2개 프로젝트가 필요합니다.'}

    # Build comparison context
    ctx = ""
    for d in details:
        p = d['project']
        contractors = [pt['party_name'] for pt in d['parties'] if '시공사' in (pt.get('party_role') or '')]
        lr = max((pt.get('liability_ratio') or 0) for pt in d['parties']) if d['parties'] else 0
        ctx += f"\n--- {p['project_id']}: {p.get('project_name','')} ---\n"
        ctx += f"사건번호: {p.get('case_no','')}\n법원: {p.get('court_name','')}\n"
        ctx += f"판결일: {p.get('judgment_date','')}\n시공사: {', '.join(contractors)}\n"
        ctx += f"책임제한율: {lr*100:.0f}%\n총판결금: {d['total_judgment']:,.0f}원\n"
        ctx += f"하자항목: {d['stats']['total_defects']}건, 인용률: {d['stats']['acceptance_rate']}%\n"
        ctx += f"공종분포: {json.dumps(d['stats']['work_class_dist'], ensure_ascii=False)}\n"
        ctx += f"하자유형: {json.dumps(d['stats']['defect_type_dist'], ensure_ascii=False)}\n"

    prompt = f"""당신은 건설 하자 소송 전문 AI 법률 분석가입니다.
다음 {len(details)}건의 판례를 비교 분석하세요.

[비교 대상 판례]
{ctx}

[분석 요청]
1. 핵심 차이점 요약 (책임비율, 판결금, 인용률 비교)
2. 법리적 분기점 분석 (동일 쟁점에서 상반된 판단이 있다면)
3. 시공사/법원별 특성 비교
4. 실무적 시사점

[규칙]
- '#' 헤더, '**' 굵게 표시 금지
- 불렛 포인트 '*'는 허용
- 근거 없는 추측 금지"""

    try:
        response = client.models.generate_content(model=LLM_MODEL, contents=prompt)
        return {'analysis': response.text, 'projects': project_ids}
    except Exception as e:
        return {'error': str(e)}


def predict_verdict(params):
    """Statistical prediction based on conditions + similar case matching"""
    work_class = params.get('work_class', '')
    defect_type = params.get('defect_type', '')
    location = params.get('location', '')
    contractor_type = params.get('contractor_type', '')
    years_elapsed = params.get('years_elapsed', 5)

    # 1. Conditional liability ratio from matching cases
    conditions, qparams = [], []
    if work_class:
        conditions.append("d.work_class = ?")
        qparams.append(work_class)
    if defect_type:
        conditions.append("d.defect_type = ?")
        qparams.append(defect_type)
    if location:
        conditions.append("d.location_space = ?")
        qparams.append(location)

    where = " AND ".join(conditions) if conditions else "1=1"
    # Acceptance rate for matching defects
    sql = f"""SELECT COUNT(*) as total,
              SUM(CASE WHEN d.judgment_result='ACCEPTED' THEN 1 ELSE 0 END) as accepted
              FROM defect_items d WHERE d.item_type='하자' AND {where}"""
    row = db.execute(sql, qparams).fetchone()
    total_match = row['total'] or 0
    accepted_match = row['accepted'] or 0
    accept_rate = round(accepted_match / total_match * 100, 1) if total_match else 57.6

    # Liability ratio from matching projects
    lr_sql = f"""SELECT AVG(p2.liability_ratio) as avg_lr, MIN(p2.liability_ratio) as min_lr,
                 MAX(p2.liability_ratio) as max_lr, COUNT(DISTINCT d.project_id) as proj_cnt
                 FROM defect_items d
                 JOIN parties p2 ON d.project_id=p2.project_id AND p2.party_role LIKE '%시공사%'
                 WHERE d.item_type='하자' AND p2.liability_ratio IS NOT NULL AND {where}"""
    lr_row = db.execute(lr_sql, qparams).fetchone()
    avg_lr = round((lr_row['avg_lr'] or 0.76) * 100, 1)
    min_lr = round((lr_row['min_lr'] or 0.60) * 100, 1)
    max_lr = round((lr_row['max_lr'] or 0.90) * 100, 1)
    proj_cnt = lr_row['proj_cnt'] or 0

    # 2. Similar projects (top 5)
    similar_sql = f"""SELECT DISTINCT p.project_id, p.project_name, p.court_name,
                  p.judgment_date, p.total_units,
                  (SELECT MAX(liability_ratio) FROM parties WHERE project_id=p.project_id AND party_role LIKE '%시공사%') as lr,
                  (SELECT SUM(final_liability_amount) FROM liability_aggregation WHERE project_id=p.project_id) as amt,
                  (SELECT contractor_group FROM parties WHERE project_id=p.project_id AND contractor_group IS NOT NULL LIMIT 1) as contractor
                  FROM defect_items d JOIN projects p ON d.project_id=p.project_id
                  WHERE d.item_type='하자' AND {where}
                  ORDER BY p.judgment_date DESC LIMIT 5"""
    similar = [dict(r) for r in db.execute(similar_sql, qparams).fetchall()]

    # 3. Distribution data for charts
    work_dist = [dict(r) for r in db.execute("""
        SELECT work_class as name, COUNT(*) as count,
               AVG(CASE WHEN judgment_result='ACCEPTED' THEN 1.0 ELSE 0.0 END)*100 as rate
        FROM defect_items WHERE item_type='하자' AND work_class IS NOT NULL
        GROUP BY work_class ORDER BY count DESC""").fetchall()]

    defect_dist = [dict(r) for r in db.execute("""
        SELECT defect_type as name, COUNT(*) as count,
               AVG(CASE WHEN judgment_result='ACCEPTED' THEN 1.0 ELSE 0.0 END)*100 as rate
        FROM defect_items WHERE item_type='하자' AND defect_type IS NOT NULL
        GROUP BY defect_type ORDER BY count DESC LIMIT 8""").fetchall()]

    return {
        'prediction': {
            'liability_ratio': {'avg': avg_lr, 'min': min_lr, 'max': max_lr},
            'acceptance_rate': accept_rate,
            'matching_projects': proj_cnt,
            'matching_defects': total_match,
            'confidence': 'high' if total_match >= 20 else 'medium' if total_match >= 5 else 'low'
        },
        'similar_cases': similar,
        'distributions': {'work_class': work_dist, 'defect_type': defect_dist},
        'input': params
    }

class RAGHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def _serve_html(self, path, name):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                html = f.read()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            self.wfile.write(html.encode('utf-8'))
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(f'{name} HTML not found'.encode())

    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML_UI.encode('utf-8'))
        elif self.path.startswith('/kg'):
            # Serve KG page with optional auto-select node
            from urllib.parse import urlparse, parse_qs as pqs
            params = pqs(urlparse(self.path).query)
            node_id = params.get('node', [''])[0]
            try:
                with open(KG_HTML_PATH, 'r', encoding='utf-8') as f:
                    kg_html = f.read()
                # Inject auto-select script if node_id provided
                if node_id:
                    inject = f"""<script>
                    window.addEventListener('load', function() {{
                        setTimeout(function() {{
                            const nodeId = '{node_id}';
                            if(typeof selectProject === 'function' && nodeId.startsWith('P')) {{
                                selectProject(nodeId);
                            }} else if(typeof selectKeywordNode === 'function') {{
                                selectKeywordNode(nodeId);
                            }}
                        }}, 1500);
                    }});
                    </script>"""
                    kg_html = kg_html.replace('</body>', inject + '</body>')
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
                self.end_headers()
                self.wfile.write(kg_html.encode('utf-8'))
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'KG HTML not found. Run: python scripts/generate_html_v2.py')
        elif self.path == '/compare':
            try:
                with open(COMPARATOR_HTML_PATH, 'r', encoding='utf-8') as f:
                    html = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache')
                self.end_headers()
                self.wfile.write(html.encode('utf-8'))
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'Comparator HTML not found')
        elif self.path == '/map':
            try:
                with open(MAP_HTML_PATH, 'r', encoding='utf-8') as f:
                    html = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache')
                self.end_headers()
                self.wfile.write(html.encode('utf-8'))
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'Map HTML not found')
        elif self.path == '/predict':
            try:
                with open(PREDICTOR_HTML_PATH, 'r', encoding='utf-8') as f:
                    html = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache')
                self.end_headers()
                self.wfile.write(html.encode('utf-8'))
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'Predictor HTML not found')
        elif self.path == '/geocoded_projects.json':
            try:
                with open(GEOCODED_JSON_PATH, 'r', encoding='utf-8') as f:
                    data = f.read().encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(data)
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
        elif self.path == '/api/projects-list':
            data = json.dumps(get_projects_list(), ensure_ascii=False).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(data)
        elif self.path.startswith('/api/project-detail'):
            from urllib.parse import urlparse, parse_qs as pqs
            params = pqs(urlparse(self.path).query)
            pid = params.get('id', [''])[0]
            detail = get_project_detail(pid)
            if detail:
                data = json.dumps(detail, ensure_ascii=False).encode('utf-8')
                self.send_response(200)
            else:
                data = json.dumps({'error': 'Not found'}).encode('utf-8')
                self.send_response(404)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(data)
        elif self.path == '/api/health':
            health = {
                'status': 'ok', 'timestamp': time.strftime('%Y-%m-%dT%H:%M:%S'),
                'faiss_vectors': faiss_index.ntotal,
                'graph_nodes': len(graph_adj),
                'db_projects': db.execute('SELECT COUNT(*) FROM projects').fetchone()[0],
                'llm_model': LLM_MODEL,
            }
            data = json.dumps(health, ensure_ascii=False).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(data)
        elif self.path == '/status':
            self._serve_html(STATUS_HTML_PATH, 'Status')
        elif self.path == '/report':
            self._serve_html(REPORT_HTML_PATH, 'Report')
        elif self.path == '/timeline':
            self._serve_html(TIMELINE_HTML_PATH, 'Timeline')
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        print(f"[do_POST] Received POST to {self.path} from {self.client_address}", flush=True)
        if self.path == '/api/ask':
            try:
                length_str = self.headers.get('Content-Length', '0')
                print(f"[do_POST] Content-Length: {length_str}", flush=True)
                length = int(length_str)
                body_bytes = self.rfile.read(length)
                print(f"[do_POST] Read {len(body_bytes)} bytes", flush=True)
                body = json.loads(body_bytes.decode('utf-8'))
                print(f"[do_POST] Parsed JSON", flush=True)
                question = body.get('query', body.get('question', ''))
                conv_history = body.get('conv_history', body.get('history', []))

                result = process_query(question, conv_history)
                print(f"[do_POST] Finished processing query", flush=True)

                response_data = json.dumps(result, ensure_ascii=False).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Content-Length', str(len(response_data)))
                self.send_header('Connection', 'close')
                self.end_headers()
                self.wfile.write(response_data)
                print(f"[do_POST] Successfully sent response", flush=True)
            except Exception as e:
                print(f"[do_POST] Error: {e}", flush=True)
                import traceback
                traceback.print_exc()
                error_data = str(e).encode('utf-8')
                self.send_response(500)
                self.send_header('Content-Length', str(len(error_data)))
                self.send_header('Connection', 'close')
                self.end_headers()
                self.wfile.write(error_data)
        elif self.path == '/api/compare-ai':
            try:
                length = int(self.headers.get('Content-Length', '0'))
                body = json.loads(self.rfile.read(length).decode('utf-8'))
                ids = body.get('project_ids', [])
                result = compare_ai_analysis(ids)
                data = json.dumps(result, ensure_ascii=False).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Content-Length', str(len(data)))
                self.send_header('Connection', 'close')
                self.end_headers()
                self.wfile.write(data)
            except Exception as e:
                err = json.dumps({'error': str(e)}).encode('utf-8')
                self.send_response(500)
                self.send_header('Content-Length', str(len(err)))
                self.send_header('Connection', 'close')
                self.end_headers()
                self.wfile.write(err)
        elif self.path == '/api/predict':
            try:
                length = int(self.headers.get('Content-Length', '0'))
                body = json.loads(self.rfile.read(length).decode('utf-8'))
                result = predict_verdict(body)
                data = json.dumps(result, ensure_ascii=False).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Content-Length', str(len(data)))
                self.send_header('Connection', 'close')
                self.end_headers()
                self.wfile.write(data)
            except Exception as e:
                err = json.dumps({'error': str(e)}).encode('utf-8')
                self.send_response(500)
                self.send_header('Content-Length', str(len(err)))
                self.send_header('Connection', 'close')
                self.end_headers()
                self.wfile.write(err)
        else:
            self.send_response(404)
            self.send_header('Connection', 'close')
            self.end_headers()

    def log_message(self, format, *args):
        pass  # Suppress access logs


# ============================================================
# 5. Start Server
# ============================================================
if __name__ == '__main__':
    print(f"[4/4] Starting RAG server on http://localhost:{PORT}")
    print(f"  3-Way: FAISS({faiss_index.ntotal}) + SQL + Graph({len(graph_adj)})")
    print(f"  LLM: {LLM_MODEL}")
    print(f"\n{'='*60}")
    print(f"  🚀 http://localhost:{PORT}")
    print(f"{'='*60}\n")

    server = HTTPServer(('0.0.0.0', PORT), RAGHandler)
    server.serve_forever()
