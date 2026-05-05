import xml.etree.ElementTree as ET
import sys, collections
sys.stdout.reconfigure(encoding='utf-8')

tree = ET.parse(r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\graph\construction_defect_kg.graphml')
root = tree.getroot()
ns = 'http://graphml.graphdrawing.org/xmlns'

nodes = list(root.iter(f'{{{ns}}}node'))
edges = list(root.iter(f'{{{ns}}}edge'))
print(f"총 노드: {len(nodes)}, 총 엣지: {len(edges)}")

# Node type analysis
node_types = collections.Counter()
for n in nodes:
    nid = n.get('id', '')
    # Determine type from ID pattern
    if nid.startswith('P'): node_types['프로젝트'] += 1
    elif '법원' in nid or '지법' in nid or '지방법원' in nid: node_types['법원'] += 1
    elif '건설' in nid or '산업' in nid or '물산' in nid or '건설산업' in nid: node_types['시공사'] += 1
    else: node_types['기타'] += 1

print(f"\n노드 유형 분포: {dict(node_types)}")

# Adjacency
adj = {}
for edge in edges:
    s = edge.get('source', '')
    t = edge.get('target', '')
    adj.setdefault(s, []).append(t)
    adj.setdefault(t, []).append(s)

# Top connected nodes
top = sorted(adj.items(), key=lambda x: -len(x[1]))[:20]
print(f"\n연결이 많은 상위 20개 노드 (허브 노드):")
for nid, neighbors in top:
    print(f"  {nid}: {len(neighbors)}개 연결")

# Simulate: "롯데건설 외벽 균열" query
print(f"\n{'='*60}")
print("시뮬레이션: '롯데건설 외벽 균열' 질의시 KG 검색 과정")
print('='*60)
import re
query = "롯데건설 외벽 균열"
keywords = re.findall(r'[가-힣]+', query)
print(f"추출 키워드: {keywords}")

seed_nodes = []
for node_id in adj:
    match_count = sum(1 for kw in keywords if kw in node_id)
    if match_count > 0:
        seed_nodes.append((node_id, match_count))

seed_nodes.sort(key=lambda x: -x[1])
print(f"\n매칭된 시드 노드 ({len(seed_nodes)}개):")
for nid, mc in seed_nodes[:10]:
    print(f"  '{nid}' (매칭 {mc}개 키워드, 연결 {len(adj.get(nid,[]))}개)")

# BFS from top seed
if seed_nodes:
    best_seed = seed_nodes[0][0]
    print(f"\n최적 시드 노드 '{best_seed}'에서 2-hop BFS:")
    visited = {best_seed}
    frontier = [best_seed]
    for hop in range(1, 3):
        next_f = []
        for nid in frontier:
            for nb in adj.get(nid, []):
                if nb not in visited:
                    visited.add(nb)
                    next_f.append(nb)
        print(f"  {hop}-hop: {next_f[:10]}{'...' if len(next_f)>10 else ''} ({len(next_f)}개)")
        frontier = next_f
