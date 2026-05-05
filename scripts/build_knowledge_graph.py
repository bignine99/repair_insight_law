"""
Stage 3.3.2 — Knowledge Graph 구축
입력: structured_v2/*.json (106건)
출력: 
  - graph/construction_defect_kg.graphml (NetworkX 그래프)
  - graph/kg_visualization.html (인터랙티브 시각화)
  - graph/kg_stats.json (노드/엣지 통계)

노드 유형 (11종):
  Project, Party, DefectItem, WorkClass, WorkTypeStandard,
  Court, DefectType, WarrantyYear, LocationSpace, ContractorGroup, JudgmentResult

엣지 유형 (10종):
  HAS_PARTY, HAS_DEFECT, TRIED_AT, BELONGS_TO_CLASS, WORK_TYPE,
  DEFECT_TYPE, WARRANTY_PERIOD, LOCATED_AT, JUDGED_AS, BELONGS_TO_GROUP
"""
import networkx as nx
from pyvis.network import Network
import json, os, sys, glob
sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
STRUCTURED_DIR = os.path.join(BASE_DIR, 'structured_v2')
GRAPH_DIR = os.path.join(BASE_DIR, 'graph')
GRAPHML_PATH = os.path.join(GRAPH_DIR, 'construction_defect_kg.graphml')
HTML_PATH = os.path.join(GRAPH_DIR, 'kg_visualization.html')
STATS_PATH = os.path.join(GRAPH_DIR, 'kg_stats.json')

os.makedirs(GRAPH_DIR, exist_ok=True)

# === 노드 색상/크기 설정 ===
NODE_CONFIG = {
    'Project':          {'color': '#4A90D9', 'size': 20, 'shape': 'dot'},
    'Party':            {'color': '#E67E22', 'size': 12, 'shape': 'dot'},
    'DefectItem':       {'color': '#E74C3C', 'size': 8,  'shape': 'dot'},
    'WorkClass':        {'color': '#2ECC71', 'size': 25, 'shape': 'diamond'},
    'WorkTypeStandard': {'color': '#27AE60', 'size': 18, 'shape': 'diamond'},
    'Court':            {'color': '#9B59B6', 'size': 22, 'shape': 'triangle'},
    'DefectType':       {'color': '#F39C12', 'size': 18, 'shape': 'square'},
    'WarrantyYear':     {'color': '#1ABC9C', 'size': 18, 'shape': 'square'},
    'LocationSpace':    {'color': '#3498DB', 'size': 18, 'shape': 'square'},
    'ContractorGroup':  {'color': '#E74C3C', 'size': 15, 'shape': 'triangle'},
    'JudgmentResult':   {'color': '#95A5A6', 'size': 20, 'shape': 'star'},
}

def add_typed_node(G, node_id, node_type, label=None, **attrs):
    """타입 정보를 포함하여 노드 추가 (중복 무시)"""
    if not G.has_node(node_id):
        cfg = NODE_CONFIG.get(node_type, {'color': '#BDC3C7', 'size': 10, 'shape': 'dot'})
        G.add_node(node_id, 
                   node_type=node_type,
                   label=label or node_id,
                   color=cfg['color'],
                   size=cfg['size'],
                   shape=cfg['shape'],
                   **attrs)

def add_typed_edge(G, src, dst, edge_type, **attrs):
    """타입 정보를 포함하여 엣지 추가"""
    G.add_edge(src, dst, edge_type=edge_type, **attrs)

# === 그래프 빌드 ===
print("=== Stage 3.3.2: Knowledge Graph 구축 ===\n")

G = nx.DiGraph()

json_files = sorted(glob.glob(os.path.join(STRUCTURED_DIR, '*_judgment.json')))
print(f"입력 파일: {len(json_files)}건\n")

for jf in json_files:
    with open(jf, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    proj = data['project']
    pid = proj['project_id']
    
    # --- Project 노드 ---
    add_typed_node(G, pid, 'Project',
                   label=f"{pid}: {proj.get('project_name', '')}",
                   case_no=proj.get('case_no', ''),
                   project_name=proj.get('project_name', ''),
                   judgment_date=proj.get('judgment_date', ''))
    
    # --- Court 노드 + 엣지 ---
    court = proj.get('court_name')
    if court:
        court_id = f"Court:{court}"
        add_typed_node(G, court_id, 'Court', label=court)
        add_typed_edge(G, pid, court_id, 'TRIED_AT')
    
    # --- Party 노드 + 엣지 ---
    for p in data.get('parties', []):
        pname = p.get('party_name', '')
        if not pname:
            continue
        party_id = f"Party:{pid}:{pname[:20]}"
        add_typed_node(G, party_id, 'Party',
                       label=pname[:25],
                       party_role=p.get('party_role', ''),
                       liability_ratio=str(p.get('liability_ratio', '')))
        add_typed_edge(G, pid, party_id, 'HAS_PARTY',
                       role=p.get('party_role', ''))
        
        # ContractorGroup 노드
        cg = p.get('contractor_group')
        if cg:
            cg_id = f"CG:{cg}"
            add_typed_node(G, cg_id, 'ContractorGroup', label=cg)
            add_typed_edge(G, party_id, cg_id, 'BELONGS_TO_GROUP')
    
    # --- DefectItem 노드 + 엣지 ---
    for d in data.get('defect_items', []):
        did = d.get('defect_id', '')
        if not did:
            continue
        defect_node_id = f"D:{pid}:{did[:30]}"
        add_typed_node(G, defect_node_id, 'DefectItem',
                       label=did[:30],
                       item_type=d.get('item_type', ''),
                       work_type_detail=d.get('work_type_detail', '')[:50])
        add_typed_edge(G, pid, defect_node_id, 'HAS_DEFECT')
        
        # WorkClass 노드
        wc = d.get('work_class')
        if wc:
            wc_id = f"WC:{wc}"
            add_typed_node(G, wc_id, 'WorkClass', label=wc)
            add_typed_edge(G, defect_node_id, wc_id, 'BELONGS_TO_CLASS')
        
        # WorkTypeStandard 노드
        wts = d.get('work_type_standard')
        if wts:
            wts_id = f"WTS:{wts}"
            add_typed_node(G, wts_id, 'WorkTypeStandard', label=wts)
            add_typed_edge(G, defect_node_id, wts_id, 'WORK_TYPE')
        
        # DefectType 노드
        dt = d.get('defect_type')
        if dt:
            dt_id = f"DT:{dt}"
            add_typed_node(G, dt_id, 'DefectType', label=dt)
            add_typed_edge(G, defect_node_id, dt_id, 'DEFECT_TYPE')
        
        # WarrantyYear 노드
        wy = d.get('warranty_year')
        if wy:
            wy_id = f"WY:{wy}"
            add_typed_node(G, wy_id, 'WarrantyYear', label=wy)
            add_typed_edge(G, defect_node_id, wy_id, 'WARRANTY_PERIOD')
        
        # LocationSpace 노드
        ls = d.get('location_space')
        if ls:
            ls_id = f"LS:{ls}"
            add_typed_node(G, ls_id, 'LocationSpace', label=ls)
            add_typed_edge(G, defect_node_id, ls_id, 'LOCATED_AT')
        
        # JudgmentResult 노드
        jr = d.get('judgment_result')
        if jr:
            jr_id = f"JR:{jr}"
            add_typed_node(G, jr_id, 'JudgmentResult', label=jr)
            add_typed_edge(G, defect_node_id, jr_id, 'JUDGED_AS')

# === 통계 수집 ===
print("--- 그래프 통계 ---")
node_types = {}
for _, attrs in G.nodes(data=True):
    nt = attrs.get('node_type', 'Unknown')
    node_types[nt] = node_types.get(nt, 0) + 1

edge_types = {}
for _, _, attrs in G.edges(data=True):
    et = attrs.get('edge_type', 'Unknown')
    edge_types[et] = edge_types.get(et, 0) + 1

stats = {
    'total_nodes': G.number_of_nodes(),
    'total_edges': G.number_of_edges(),
    'node_types': node_types,
    'edge_types': edge_types
}

print(f"  총 노드: {stats['total_nodes']:,}")
print(f"  총 엣지: {stats['total_edges']:,}")
print(f"\n  노드 유형별:")
for nt, cnt in sorted(node_types.items(), key=lambda x: -x[1]):
    print(f"    {nt}: {cnt}")
print(f"\n  엣지 유형별:")
for et, cnt in sorted(edge_types.items(), key=lambda x: -x[1]):
    print(f"    {et}: {cnt}")

# === GraphML 저장 ===
print(f"\n--- GraphML 저장 ---")
nx.write_graphml(G, GRAPHML_PATH, encoding='utf-8')
print(f"  {GRAPHML_PATH} ({os.path.getsize(GRAPHML_PATH):,} bytes)")

# === 통계 JSON 저장 ===
with open(STATS_PATH, 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)
print(f"  {STATS_PATH}")

# === HTML 시각화 (축약 버전 — 주요 노드만) ===
print(f"\n--- HTML 시각화 생성 ---")

# 시각화용 서브그래프: Project + Court + WorkClass + ContractorGroup + JudgmentResult + DefectType + WarrantyYear + LocationSpace
# DefectItem과 Party는 너무 많으므로 제외 (카테고리 노드만)
viz_node_types = {'Project', 'Court', 'WorkClass', 'WorkTypeStandard', 
                  'ContractorGroup', 'JudgmentResult', 'DefectType',
                  'WarrantyYear', 'LocationSpace'}
viz_nodes = [n for n, d in G.nodes(data=True) if d.get('node_type') in viz_node_types]
G_viz = G.subgraph(viz_nodes).copy()

# 카테고리 노드 간 엣지가 없으므로, 프로젝트-카테고리 간 연결을 집계
# Project → Court (TRIED_AT) 직접 연결
# 나머지는 DefectItem을 경유하므로 집계 엣지를 추가
print(f"  시각화 노드: {G_viz.number_of_nodes()}")
print(f"  시각화 엣지: {G_viz.number_of_edges()}")

net = Network(height='900px', width='100%', directed=True, 
              bgcolor='#1a1a2e', font_color='#ffffff',
              notebook=False)
net.barnes_hut(gravity=-8000, central_gravity=0.3, spring_length=200)

for n, attrs in G_viz.nodes(data=True):
    net.add_node(n,
                 label=attrs.get('label', n),
                 color=attrs.get('color', '#BDC3C7'),
                 size=attrs.get('size', 10),
                 shape=attrs.get('shape', 'dot'),
                 title=f"{attrs.get('node_type','')}: {attrs.get('label','')}")

for u, v, attrs in G_viz.edges(data=True):
    net.add_edge(u, v, title=attrs.get('edge_type', ''),
                 color='#555555', width=1)

net.set_options("""
{
  "physics": {
    "barnesHut": {
      "gravitationalConstant": -8000,
      "centralGravity": 0.3,
      "springLength": 200,
      "springConstant": 0.04
    },
    "maxVelocity": 50,
    "minVelocity": 0.1
  },
  "interaction": {
    "hover": true,
    "tooltipDelay": 100,
    "navigationButtons": true
  }
}
""")

net.save_graph(HTML_PATH)
print(f"  {HTML_PATH} ({os.path.getsize(HTML_PATH):,} bytes)")

# === 전체 그래프 요약 시각화 (Category 중심) ===
# 별도의 요약 시각화: 카테고리 노드만 + 엣지 가중치
SUMMARY_HTML = os.path.join(GRAPH_DIR, 'kg_summary.html')
G_summary = nx.DiGraph()

# 카테고리 노드들 (DefectItem/Party 제외)
cat_types = {'WorkClass', 'DefectType', 'WarrantyYear', 'LocationSpace', 
             'JudgmentResult', 'Court', 'ContractorGroup', 'WorkTypeStandard'}
for n, attrs in G.nodes(data=True):
    if attrs.get('node_type') in cat_types:
        G_summary.add_node(n, **attrs)

# 카테고리 간 동시출현(co-occurrence) 엣지 추가
# DefectItem이 공유하는 카테고리 노드 간 연결
for defect_n, defect_attrs in G.nodes(data=True):
    if defect_attrs.get('node_type') != 'DefectItem':
        continue
    # 이 DefectItem의 이웃 카테고리 노드들
    cat_neighbors = []
    for neighbor in G.successors(defect_n):
        n_attrs = G.nodes[neighbor]
        if n_attrs.get('node_type') in cat_types:
            cat_neighbors.append(neighbor)
    # 카테고리 노드들 간 엣지 (co-occurrence)
    for i in range(len(cat_neighbors)):
        for j in range(i+1, len(cat_neighbors)):
            if G_summary.has_edge(cat_neighbors[i], cat_neighbors[j]):
                G_summary[cat_neighbors[i]][cat_neighbors[j]]['weight'] += 1
            else:
                G_summary.add_edge(cat_neighbors[i], cat_neighbors[j], weight=1, edge_type='CO_OCCURS')

net2 = Network(height='900px', width='100%', directed=False,
               bgcolor='#1a1a2e', font_color='#ffffff', notebook=False)
net2.barnes_hut(gravity=-5000, central_gravity=0.5, spring_length=150)

for n, attrs in G_summary.nodes(data=True):
    net2.add_node(n,
                  label=attrs.get('label', n),
                  color=attrs.get('color', '#BDC3C7'),
                  size=attrs.get('size', 10) * 1.5,
                  shape=attrs.get('shape', 'dot'),
                  title=f"{attrs.get('node_type','')}: {attrs.get('label','')}")

for u, v, attrs in G_summary.edges(data=True):
    w = attrs.get('weight', 1)
    if w >= 3:  # 최소 3건 이상 동시출현만 표시
        net2.add_edge(u, v, width=min(w/10, 5), 
                      color='rgba(255,255,255,0.3)',
                      title=f"동시출현: {w}건")

net2.save_graph(SUMMARY_HTML)
print(f"  {SUMMARY_HTML} ({os.path.getsize(SUMMARY_HTML):,} bytes)")

print(f"\n=== Knowledge Graph 구축 완료 ===")
