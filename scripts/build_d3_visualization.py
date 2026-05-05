"""
Stage 3.3.2 — D3.js 인터랙티브 Knowledge Graph 시각화
입력: structured_v2/*.json (106건)
출력:
  - graph/kg_d3_data.json (D3.js용 노드/엣지 데이터)
  - graph/kg_interactive.html (D3.js 인터랙티브 시각화)

핵심 전략:
  1. 모든 노드를 포함하되, DefectItem은 초기에 숨김 (클릭 시 확장)
  2. Project → 카테고리 간 '집계 엣지'를 동적으로 생성 (끊김 문제 해결)
  3. 노드 클릭 시 상세정보 패널 표시
  4. 노드 유형별 필터 + 검색 기능
"""
import json, os, sys, glob
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
STRUCTURED_DIR = os.path.join(BASE_DIR, 'structured_v2')
GRAPH_DIR = os.path.join(BASE_DIR, 'graph')
D3_DATA_PATH = os.path.join(GRAPH_DIR, 'kg_d3_data.json')
HTML_PATH = os.path.join(GRAPH_DIR, 'kg_interactive.html')

os.makedirs(GRAPH_DIR, exist_ok=True)

# === 노드/엣지 수집 ===
print("=== D3.js KG 시각화 데이터 생성 ===\n")

nodes = {}  # id -> node_data
edges = []  # [{source, target, type, ...}]
project_details = {}  # pid -> full project data

# 카테고리별 집계: project → category node 연결 수
project_category_links = defaultdict(lambda: defaultdict(int))

json_files = sorted(glob.glob(os.path.join(STRUCTURED_DIR, '*_judgment.json')))
print(f"입력 파일: {len(json_files)}건\n")

NODE_CONFIG = {
    'Project':          {'color': '#4A90D9', 'radius': 14, 'symbol': 'circle'},
    'Party':            {'color': '#E67E22', 'radius': 8,  'symbol': 'circle'},
    'DefectItem':       {'color': '#E74C3C', 'radius': 5,  'symbol': 'circle'},
    'WorkClass':        {'color': '#2ECC71', 'radius': 20, 'symbol': 'diamond'},
    'WorkTypeStandard': {'color': '#27AE60', 'radius': 16, 'symbol': 'diamond'},
    'Court':            {'color': '#9B59B6', 'radius': 18, 'symbol': 'triangle'},
    'DefectType':       {'color': '#F39C12', 'radius': 16, 'symbol': 'square'},
    'WarrantyYear':     {'color': '#1ABC9C', 'radius': 16, 'symbol': 'square'},
    'LocationSpace':    {'color': '#3498DB', 'radius': 16, 'symbol': 'square'},
    'ContractorGroup':  {'color': '#E74C3C', 'radius': 12, 'symbol': 'triangle'},
    'JudgmentResult':   {'color': '#95A5A6', 'radius': 18, 'symbol': 'star'},
}

def add_node(nid, ntype, label, **extra):
    if nid not in nodes:
        cfg = NODE_CONFIG.get(ntype, {'color': '#BDC3C7', 'radius': 8, 'symbol': 'circle'})
        nodes[nid] = {
            'id': nid,
            'type': ntype,
            'label': label,
            'color': cfg['color'],
            'radius': cfg['radius'],
            'symbol': cfg['symbol'],
            **extra
        }

for jf in json_files:
    with open(jf, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    proj = data['project']
    pid = proj['project_id']
    
    # 전체 프로젝트 상세정보 저장
    project_details[pid] = {
        'project': proj,
        'parties': data.get('parties', []),
        'defect_count': len(data.get('defect_items', [])),
        'warranty_bonds': data.get('warranty_bonds', []),
        'liability': data.get('liability_aggregation', [])
    }
    
    # Project 노드
    add_node(pid, 'Project', 
             f"{pid}: {proj.get('project_name', '')}",
             case_no=proj.get('case_no', ''),
             project_name=proj.get('project_name', ''),
             judgment_date=proj.get('judgment_date', ''),
             court_name=proj.get('court_name', ''),
             total_units=proj.get('total_units', ''),
             location=proj.get('location', ''))
    
    # Court
    court = proj.get('court_name')
    if court:
        court_id = f"Court:{court}"
        add_node(court_id, 'Court', court)
        edges.append({'source': pid, 'target': court_id, 'type': 'TRIED_AT'})
    
    # Parties
    for p in data.get('parties', []):
        pname = p.get('party_name', '')
        if not pname:
            continue
        party_id = f"Party:{pid}:{pname[:20]}"
        add_node(party_id, 'Party', pname[:25],
                 party_role=p.get('party_role', ''),
                 liability_ratio=str(p.get('liability_ratio', '')),
                 full_name=pname,
                 project_id=pid)
        edges.append({'source': pid, 'target': party_id, 'type': 'HAS_PARTY',
                      'role': p.get('party_role', '')})
        
        cg = p.get('contractor_group')
        if cg:
            cg_id = f"CG:{cg}"
            add_node(cg_id, 'ContractorGroup', cg)
            edges.append({'source': party_id, 'target': cg_id, 'type': 'BELONGS_TO_GROUP'})
            # 집계 엣지: Project → ContractorGroup
            project_category_links[pid][cg_id] += 1
    
    # DefectItems
    for d in data.get('defect_items', []):
        did = d.get('defect_id', '')
        if not did:
            continue
        defect_nid = f"D:{pid}:{did[:30]}"
        add_node(defect_nid, 'DefectItem', did[:30],
                 item_type=d.get('item_type', ''),
                 work_type_detail=d.get('work_type_detail', '')[:50],
                 defect_type=d.get('defect_type', ''),
                 project_id=pid)
        edges.append({'source': pid, 'target': defect_nid, 'type': 'HAS_DEFECT'})
        
        # WorkClass
        wc = d.get('work_class')
        if wc:
            wc_id = f"WC:{wc}"
            add_node(wc_id, 'WorkClass', wc)
            edges.append({'source': defect_nid, 'target': wc_id, 'type': 'BELONGS_TO_CLASS'})
            project_category_links[pid][wc_id] += 1
        
        # WorkTypeStandard
        wts = d.get('work_type_standard')
        if wts:
            wts_id = f"WTS:{wts}"
            add_node(wts_id, 'WorkTypeStandard', wts)
            edges.append({'source': defect_nid, 'target': wts_id, 'type': 'WORK_TYPE'})
            project_category_links[pid][wts_id] += 1
        
        # DefectType
        dt = d.get('defect_type')
        if dt:
            dt_id = f"DT:{dt}"
            add_node(dt_id, 'DefectType', dt)
            edges.append({'source': defect_nid, 'target': dt_id, 'type': 'DEFECT_TYPE'})
            project_category_links[pid][dt_id] += 1
        
        # WarrantyYear
        wy = d.get('warranty_year')
        if wy:
            wy_id = f"WY:{wy}"
            add_node(wy_id, 'WarrantyYear', wy)
            edges.append({'source': defect_nid, 'target': wy_id, 'type': 'WARRANTY_PERIOD'})
            project_category_links[pid][wy_id] += 1
        
        # LocationSpace
        ls = d.get('location_space')
        if ls:
            ls_id = f"LS:{ls}"
            add_node(ls_id, 'LocationSpace', ls)
            edges.append({'source': defect_nid, 'target': ls_id, 'type': 'LOCATED_AT'})
            project_category_links[pid][ls_id] += 1
        
        # JudgmentResult
        jr = d.get('judgment_result')
        if jr:
            jr_id = f"JR:{jr}"
            add_node(jr_id, 'JudgmentResult', jr)
            edges.append({'source': defect_nid, 'target': jr_id, 'type': 'JUDGED_AS'})
            project_category_links[pid][jr_id] += 1

# === 집계 엣지 생성 (Project → Category 직접 연결) ===
aggregate_edges = []
for pid, cat_links in project_category_links.items():
    for cat_id, count in cat_links.items():
        aggregate_edges.append({
            'source': pid,
            'target': cat_id,
            'type': 'AGGREGATED',
            'weight': count
        })

print(f"  전체 노드: {len(nodes):,}")
print(f"  전체 엣지: {len(edges):,}")
print(f"  집계 엣지: {len(aggregate_edges):,}")

# === 카테고리 노드만 추출 (Overview 뷰) ===
category_types = {'WorkClass', 'WorkTypeStandard', 'DefectType', 'WarrantyYear', 
                  'LocationSpace', 'JudgmentResult', 'Court', 'ContractorGroup'}

overview_node_ids = set()
for nid, ndata in nodes.items():
    if ndata['type'] in ({'Project'} | category_types):
        overview_node_ids.add(nid)

overview_nodes = [nodes[nid] for nid in overview_node_ids]
overview_edges = []

# TRIED_AT (Project→Court) 직접 엣지
for e in edges:
    if e['type'] == 'TRIED_AT':
        overview_edges.append(e)

# 집계 엣지 추가
for e in aggregate_edges:
    overview_edges.append(e)

print(f"  Overview 노드: {len(overview_nodes):,}")
print(f"  Overview 엣지: {len(overview_edges):,}")

# === D3 JSON 데이터 저장 ===
d3_data = {
    'overview': {
        'nodes': overview_nodes,
        'edges': overview_edges
    },
    'all_nodes': list(nodes.values()),
    'all_edges': edges,
    'project_details': project_details,
    'stats': {
        'total_nodes': len(nodes),
        'total_edges': len(edges),
        'aggregate_edges': len(aggregate_edges),
        'node_types': {},
        'edge_types': {}
    }
}

# 통계
for ndata in nodes.values():
    nt = ndata['type']
    d3_data['stats']['node_types'][nt] = d3_data['stats']['node_types'].get(nt, 0) + 1
for e in edges:
    et = e['type']
    d3_data['stats']['edge_types'][et] = d3_data['stats']['edge_types'].get(et, 0) + 1

with open(D3_DATA_PATH, 'w', encoding='utf-8') as f:
    json.dump(d3_data, f, ensure_ascii=False, indent=2)
print(f"\n  {D3_DATA_PATH} ({os.path.getsize(D3_DATA_PATH):,} bytes)")

print(f"\n=== 데이터 생성 완료 ===")
print(f"\n노드 유형별:")
for nt, cnt in sorted(d3_data['stats']['node_types'].items(), key=lambda x: -x[1]):
    print(f"  {nt}: {cnt}")
print(f"\n엣지 유형별:")
for et, cnt in sorted(d3_data['stats']['edge_types'].items(), key=lambda x: -x[1]):
    print(f"  {et}: {cnt}")
