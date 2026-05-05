"""
Stage 4: Hybrid RAG Retriever + Web Chat UI
3-Way 寃??(FAISS + SQL + Graph) ??RRF ?듯빀 ??Gemini LLM ?듬?

Usage: python service/retriever.py
       ??http://localhost:8501
"""
import json, os, sys, glob, sqlite3, re
import numpy as np
import faiss
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs
import threading

sys.stdout.reconfigure(encoding='utf-8')
from google import genai

# === Configuration ===
BASE_DIR = '/root/repair_law'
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
            rt = f" (梨낆엫鍮꾩쑉 {ratio*100:.0f}%)" if ratio else ""
            parties += f"  - {p.get('party_role','')}: {p.get('party_name','')}{rt}\n"

        chunk_texts.append(
            f"?꾨줈?앺듃: {pname} ({pid})\n?ш굔踰덊샇: {proj.get('case_no','')}\n"
            f"踰뺤썝: {court}\n?먭껐?? {jdate}\n?뚯옱吏: {proj.get('location','')}\n"
            f"?몃??? {proj.get('total_units','')}?몃?\n?뱀궗??\n{parties}"
            f"?섏옄??ぉ ?? {len(data.get('defect_items',[]))}嫄?
        )

        for d in data.get('defect_items', []):
            if not d.get('defect_id'): continue
            cause = d.get('cause_profile') or {}
            txt = (
                f"?꾨줈?앺듃: {pname} ({pid})\n?섏옄??ぉ: {d['defect_id']}\n"
                f"怨듭쥌?遺꾨쪟: {d.get('work_class','')}\n怨듭궗?좏삎: {d.get('work_type_standard','')}\n"
                f"怨듭쥌?곸꽭: {d.get('work_type_detail','')}\n?섏옄?좏삎: {d.get('defect_type','')}\n"
                f"?꾩튂: {d.get('location_space','')}\n?대낫?곗감: {d.get('warranty_year','')}\n"
                f"?먭껐寃곌낵: {d.get('judgment_result','')}\n"
                f"二쇱썝?? {cause.get('primary_cause','')}"
            )
            secs = cause.get('secondary_causes', [])
            if secs:
                txt += f"\n遺?먯씤: {', '.join(secs)}"
            lr = cause.get('liability_ratio')
            if lr:
                txt += f"\n梨낆엫?쒗븳鍮꾩쑉: {lr*100:.0f}%"
            chunk_texts.append(txt)

        for lb in data.get('liability_aggregation', []):
            fa = lb.get('final_liability_amount')
            if not fa: continue
            chunk_texts.append(
                f"?꾨줈?앺듃: {pname} ({pid})\n諛곗긽梨낆엫 ??? {lb.get('responsible_party','')}\n"
                f"蹂댁닔鍮??뚭퀎: {(lb.get('repair_cost_subtotal') or 0):,.0f}??n"
                f"理쒖쥌 諛곗긽?? {fa:,.0f}??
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
    keywords = re.findall(r'[媛-??+', query)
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
                    f"?꾨줈?앺듃: {row['project_name']} ({row['project_id']})\n"
                    f"?ш굔踰덊샇: {row['case_no']}\n踰뺤썝: {row['court_name']}\n"
                    f"?섏옄??ぉ: {row['defect_id']}\n怨듭쥌: {row['work_class']}\n"
                    f"怨듭궗?좏삎: {row['work_type_standard']}\n?섏옄?좏삎: {row['defect_type']}\n"
                    f"?꾩튂: {row['location_space']}\n?먭껐寃곌낵: {row['judgment_result']}"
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
    keywords = re.findall(r'[媛-??+', query)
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

        txt = f"KG ?몃뱶: {seed_id} (?곌껐: {conn_count}媛?\n"
        if connected_projects:
            txt += f"愿???꾨줈?앺듃: {', '.join(connected_projects[:5])}\n"
        txt += f"1-hop ?곌껐: {', '.join(direct)}\n"
        if indirect:
            txt += f"2-hop ?곌껐: {', '.join(indirect)}"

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
        ctx_text += f"\n--- 洹쇨굅?먮즺 {i+1} [{ctx['source']}] ---\n{ctx['text']}\n"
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
            role = '?ъ슜?? if msg.get('role') == 'user' else 'AI'
            history_text += f"\n{role}: {msg.get('text', '')[:200]}\n"

    system_prompt = """?뱀떊? 嫄댁꽕 ?섏옄 ?뚯넚 ?꾨Ц AI 踰뺣쪧 ?먮Ц?낅땲??
諛섎뱶???쒓났???먮? ?곗씠?곗뿉 洹쇨굅?섏뿬 ?듬??섏꽭??

[?듬? 洹쒖튃]
1. ?듬? ?뺤떇:
   1. ?듭떖 ?붿빟 (2-3臾몄옣)
   2. ?곸꽭 遺꾩꽍 (?먮? 洹쇨굅 ?몄슜)
   3. ?ㅻТ ???諛⑹븞 (?쒓났 以?/ ?쒓났 ??/ ?뚯넚 以?
   4. 異쒖쿂 ?먮? 紐⑸줉
2. 留덊겕?ㅼ슫 湲고샇 ?쒗븳:
   - '#' 湲고샇(?ㅻ뜑)瑜??덈? ?ъ슜?섏? 留덉꽭?? ?쒕ぉ? ?レ옄濡??쒖옉?섎뒗 ?띿뒪?몃줈留??묒꽦?섏꽭??
   - '**' ?먮뒗 '*' 瑜??ъ슜??援듦쾶/湲곗슱???쒖떆瑜??덈? ?섏? 留덉꽭??
   - ?? 遺덈젢 ?ъ씤??紐⑸줉)瑜??꾪븳 '*' 湲고샇???ъ슜 媛?ν빀?덈떎.
3. 洹쇨굅 ?녿뒗 ?댁슜? ?덈? ?묒꽦?섏? 留덉꽭??"""

    prompt = f"""{system_prompt}

=== 寃?됰맂 ?먮? ?곗씠??({len(contexts[:max_contexts])}嫄? ===
{ctx_text}
"""
    if history_text:
        prompt += f"\n=== ?댁쟾 ???===\n{history_text}\n"

    prompt += f"""\n=== ?꾩옱 吏덈Ц ===
{question}

???먮? ?곗씠?곗뿉 洹쇨굅?섏뿬 ?듬??섏꽭??"""

    try:
        response = client.models.generate_content(
            model=LLM_MODEL,
            contents=prompt
        )
        answer = response.text
        return answer, sources_rich
    except Exception as e:
        return f"LLM ?ㅻ쪟: {e}", sources_rich


def process_query(question, conv_history=None):
    """Full RAG pipeline: 3-way search ??RRF ??LLM"""
    print(f"\n{'='*60}")
    print(f"吏덉쓽: {question}")

    # 1. 3-Way parallel search
    faiss_results = search_faiss(question, top_k=10)
    sql_results = search_sql(question, top_k=8)
    graph_results = search_graph(question, top_k=5)

    print(f"  FAISS: {len(faiss_results)} | SQL: {len(sql_results)} | Graph: {len(graph_results)}")

    # 2. RRF Fusion
    fused = rrf_fusion([faiss_results, sql_results, graph_results])
    print(f"  RRF ?듯빀: {len(fused)}嫄????곸쐞 12嫄??ъ슜")

    # 3. LLM Answer
    answer, sources = generate_answer(question, fused, conv_history)
    print(f"  異쒖쿂: {len(sources)}嫄??앸퀎??)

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
<title>嫄댁꽕?섏옄 AI 踰뺣쪧?먮Ц</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#0a0a18;color:#e0e0e0;font-family:'Inter',sans-serif;height:100vh;display:flex;flex-direction:column}
header{background:linear-gradient(135deg,#12122a,#1a1a40);padding:16px 24px;border-bottom:1px solid #252550;display:flex;align-items:center;gap:16px}
header h1{font-size:18px;color:#8890ff;font-weight:700}
header .badge{background:#1e1e40;border:1px solid #303060;border-radius:20px;padding:4px 12px;font-size:11px;color:#6c8fff}
.chat-area{flex:1;overflow-y:auto;padding:24px;max-width:900px;width:100%;margin:0 auto}
.msg{margin-bottom:20px;animation:fadeIn .3s ease}
@keyframes fadeIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
.msg-user{text-align:right}
.msg-user .bubble{background:linear-gradient(135deg,#2a2a60,#3a3a80);display:inline-block;padding:12px 18px;border-radius:16px 16px 4px 16px;max-width:70%;text-align:left;font-size:14px;line-height:1.6}
.msg-ai .bubble{background:#161635;border:1px solid #252550;padding:16px 20px;border-radius:4px 16px 16px 16px;max-width:85%;font-size:14px;line-height:1.8}
.msg-ai .bubble h1,.msg-ai .bubble h2,.msg-ai .bubble h3{color:#8890ff;margin:12px 0 6px;font-size:15px}
.msg-ai .bubble strong{color:#ffd700}
.msg-ai .bubble li{margin-left:16px;margin-bottom:4px}
.msg-ai .bubble code{background:#1e1e40;padding:1px 5px;border-radius:3px;font-size:13px;color:#6c8fff}
.sources{margin-top:10px;padding:8px 12px;background:#1a1a35;border-radius:8px;font-size:11px;color:#6c8fff}
.sources a{color:#8890ff;text-decoration:none;padding:2px 6px;border:1px solid #303060;border-radius:4px;margin:0 2px;transition:.2s}
.sources a:hover{background:#252560;border-color:#6c7cff;color:#fff}
.stats{font-size:10px;color:#555;margin-top:6px}
.msg-ai .bubble ul,.msg-ai .bubble ol{margin:6px 0 6px 20px}
.msg-ai .bubble p{margin:4px 0}
.msg-ai .bubble table{border-collapse:collapse;margin:8px 0;width:100%;font-size:13px}
.msg-ai .bubble th,.msg-ai .bubble td{border:1px solid #303060;padding:4px 8px;text-align:left}
.msg-ai .bubble th{background:#1e1e40;color:#8890ff}
.input-area{background:#12122a;border-top:1px solid #252550;padding:16px 24px}
.input-wrap{max-width:900px;margin:0 auto;display:flex;gap:10px}
#q{flex:1;background:#1a1a35;border:1px solid #303060;border-radius:12px;padding:14px 18px;color:#fff;font-size:14px;outline:none;font-family:inherit}
#q:focus{border-color:#6c7cff;box-shadow:0 0 0 3px rgba(108,127,255,.15)}
#q::placeholder{color:#555}
#send{background:linear-gradient(135deg,#4a5aff,#6c7cff);border:none;border-radius:12px;padding:14px 24px;color:#fff;font-weight:600;cursor:pointer;font-size:14px;transition:.2s}
#send:hover{transform:scale(1.03);box-shadow:0 4px 15px rgba(108,127,255,.3)}
#send:disabled{opacity:.5;cursor:not-allowed}
.loading{display:inline-block;width:20px;height:20px;border:2px solid #303060;border-top-color:#6c7cff;border-radius:50%;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.welcome{text-align:center;padding:60px 20px;color:#555}
.welcome h2{color:#6c8fff;font-size:22px;margin-bottom:12px}
.welcome p{font-size:14px;line-height:1.8}
.example{display:inline-block;background:#1e1e40;border:1px solid #303060;border-radius:8px;padding:8px 14px;margin:6px;font-size:12px;color:#8890ff;cursor:pointer;transition:.2s}
.example:hover{background:#252560;border-color:#6c7cff}
</style></head><body>
<header>
 <h1>?룛截?嫄댁꽕?섏옄 AI 踰뺣쪧?먮Ц</h1>
 <span class="badge">106 ?먮? 쨌 3-Way RAG</span>
 <span class="badge">FAISS + SQL + KG</span>
</header>
<div class="chat-area" id="chat">
 <div class="welcome">
  <h2>嫄댁꽕 ?섏옄 ?뚯넚 AI ?먮Ц ?쒖뒪??/h2>
  <p>106嫄댁쓽 ?ㅼ젣 ?먮? ?곗씠?곗뿉 洹쇨굅?섏뿬 ?듬??⑸땲??<br>?꾨옒 ?덉떆瑜??대┃?섍굅??吏덈Ц???낅젰?섏꽭??</p>
  <div style="margin-top:20px">
   <div class="example" onclick="askExample(this)">吏??諛⑹닔怨듭궗?먯꽌 媛??臾몄젣媛 ?섏뿀???먯??</div>
   <div class="example" onclick="askExample(this)">洹좎뿴 ?섏옄???먭껐 寃쏀뼢怨??쒓났?????諛⑹븞</div>
   <div class="example" onclick="askExample(this)">梨낆엫?쒗븳鍮꾩쑉 70% ?댁긽 ?곸슜???щ?</div>
   <div class="example" onclick="askExample(this)">濡?뜲嫄댁꽕 愿???뚯넚 ?꾪솴</div>
  </div>
 </div>
</div>
<div class="input-area">
 <div class="input-wrap">
  <input id="q" placeholder="嫄댁꽕 ?섏옄 ?뚯넚?????吏덈Ц?섏꽭??.." autocomplete="off">
  <button id="send" onclick="ask()">吏덈Ц?섍린</button>
  <button onclick="clearChat()" style="background:#1e1e40;border:1px solid #303060;border-radius:12px;padding:14px 16px;color:#888;cursor:pointer;font-size:12px" title="???珥덇린??>?뿊截?/button>
 </div>
</div>
<script>
const chat=document.getElementById('chat'),q=document.getElementById('q'),send=document.getElementById('send');
const history=[];
q.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();ask()}});

function askExample(el){q.value=el.textContent;ask()}

function clearChat(){
 history.length=0;
 chat.innerHTML=`<div class="welcome"><h2>嫄댁꽕 ?섏옄 ?뚯넚 AI ?먮Ц ?쒖뒪??/h2><p>106嫄댁쓽 ?ㅼ젣 ?먮? ?곗씠?곗뿉 洹쇨굅?섏뿬 ?듬??⑸땲??<br>?꾨옒 ?덉떆瑜??대┃?섍굅??吏덈Ц???낅젰?섏꽭??</p><div style="margin-top:20px"><div class="example" onclick="askExample(this)">吏??諛⑹닔怨듭궗?먯꽌 媛??臾몄젣媛 ?섏뿀???먯??</div><div class="example" onclick="askExample(this)">洹좎뿴 ?섏옄???먭껐 寃쏀뼢怨??쒓났?????諛⑹븞</div><div class="example" onclick="askExample(this)">梨낆엫?쒗븳鍮꾩쑉 70% ?댁긽 ?곸슜???щ?</div><div class="example" onclick="askExample(this)">濡?뜲嫄댁꽕 愿???뚯넚 ?꾪솴</div></div></div>`;
}

function ask(){
 const text=q.value.trim();
 if(!text)return;
 const w=chat.querySelector('.welcome');
 if(w)w.remove();
 history.push({role:'user',text:text});
 chat.innerHTML+=`<div class="msg msg-user"><div class="bubble">${esc(text)}</div></div>`;
 const lid='ld_'+Date.now();
 chat.innerHTML+=`<div class="msg msg-ai" id="${lid}"><div class="bubble"><div class="loading"></div> 3媛??뚯뿉??寃??以?..</div></div>`;
 chat.scrollTop=chat.scrollHeight;
 q.value='';send.disabled=true;

 fetch('/api/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:text,history:history.slice(-6)})})
 .then(r=>r.json())
 .then(d=>{
  const el=document.getElementById(lid);
  const rendered=typeof marked!=='undefined'&&marked.parse?marked.parse(d.answer||''):fallbackMd(d.answer||'');
  let html=rendered;
  if(d.sources&&d.sources.length){
   const links=d.sources.map(s=>`<a href="/kg?node=${s}" target="_blank" title="${s} Knowledge Graph ?먯깋">${s}</a>`).join(' ');
   html+=`<div class="sources">?뱨 異쒖쿂: ${links} <span style="color:#555;margin-left:8px">?대┃?섎㈃ KG 洹몃옒?꾨줈 ?대룞</span></div>`;
  }
  if(d.search_stats){
   const s=d.search_stats;
   html+=`<div class="stats">?쭬 FAISS:${s.faiss} | SQL:${s.sql} | Graph:${s.graph} ??RRF ?듯빀:${s.fused}嫄?/div>`;
  }
  el.querySelector('.bubble').innerHTML=html;
  history.push({role:'ai',text:d.answer||''});
  chat.scrollTop=chat.scrollHeight;
 })
 .catch(e=>{
  document.getElementById(lid).querySelector('.bubble').innerHTML='?ㅻ쪟: '+e.message;
 })
 .finally(()=>send.disabled=false);
}

function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}

function fallbackMd(t){
 return t.replace(/^### (.+)$/gm,'<h3>$1</h3>').replace(/^## (.+)$/gm,'<h2>$1</h2>').replace(/^# (.+)$/gm,'<h1>$1</h1>').replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/\*(.+?)\*/g,'<em>$1</em>').replace(/`([^`]+)`/g,'<code>$1</code>').replace(/^- (.+)$/gm,'<li>$1</li>').replace(/^\d+\. (.+)$/gm,'<li>$1</li>').replace(/\n/g,'<br>');
}
</script></body></html>"""


# KG HTML path
KG_HTML_PATH = os.path.join(BASE_DIR, 'graph', 'kg_interactive.html')

class RAGHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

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
    print(f"  ?? http://localhost:{PORT}")
    print(f"{'='*60}\n")

    server = HTTPServer(('0.0.0.0', PORT), RAGHandler)
    server.serve_forever()

