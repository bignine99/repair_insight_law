"""
Stage 3.3.2 Knowledge Graph 검증 테스트
- GraphML 파일 존재 및 노드/엣지 규모 검증
- HTML 시각화 파일 존재 검증
- 노드 유형별 수량 확인
"""
import os, sys, json
sys.stdout.reconfigure(encoding='utf-8')

GRAPH_DIR = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\graph'
GRAPHML_PATH = os.path.join(GRAPH_DIR, 'construction_defect_kg.graphml')
HTML_PATH = os.path.join(GRAPH_DIR, 'kg_visualization.html')
STATS_PATH = os.path.join(GRAPH_DIR, 'kg_stats.json')

def test_graphml_exists():
    assert os.path.exists(GRAPHML_PATH), f"GraphML 없음: {GRAPHML_PATH}"

def test_html_exists():
    assert os.path.exists(HTML_PATH), f"HTML 시각화 없음: {HTML_PATH}"

def test_stats_exists():
    assert os.path.exists(STATS_PATH), f"통계 JSON 없음: {STATS_PATH}"

def test_node_count():
    with open(STATS_PATH, encoding='utf-8') as f:
        stats = json.load(f)
    n = stats['total_nodes']
    assert n > 200, f"노드 수 부족: {n} (최소 200 이상)"

def test_edge_count():
    with open(STATS_PATH, encoding='utf-8') as f:
        stats = json.load(f)
    e = stats['total_edges']
    assert e > 500, f"엣지 수 부족: {e} (최소 500 이상)"

def test_node_types():
    with open(STATS_PATH, encoding='utf-8') as f:
        stats = json.load(f)
    required = {'Project', 'Party', 'DefectItem', 'WorkClass', 'Court'}
    actual = set(stats.get('node_types', {}).keys())
    missing = required - actual
    assert not missing, f"누락 노드 유형: {missing}"

def test_project_nodes():
    with open(STATS_PATH, encoding='utf-8') as f:
        stats = json.load(f)
    p = stats['node_types'].get('Project', 0)
    assert p == 106, f"Project 노드 수: {p} != 106"

def test_edge_types():
    with open(STATS_PATH, encoding='utf-8') as f:
        stats = json.load(f)
    required = {'HAS_PARTY', 'HAS_DEFECT', 'TRIED_AT'}
    actual = set(stats.get('edge_types', {}).keys())
    missing = required - actual
    assert not missing, f"누락 엣지 유형: {missing}"

# --- 실행 ---
if __name__ == '__main__':
    tests = [
        test_graphml_exists, test_html_exists, test_stats_exists,
        test_node_count, test_edge_count,
        test_node_types, test_project_nodes, test_edge_types
    ]
    passed = failed = 0
    for t in tests:
        try:
            t()
            print(f"  ✅ {t.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"  ❌ {t.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  ❌ {t.__name__}: {type(e).__name__}: {e}")
            failed += 1
    print(f"\n결과: {passed} passed, {failed} failed / {len(tests)} total")
