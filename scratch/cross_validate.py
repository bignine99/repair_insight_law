"""Cross-validation: SQLite vs KG 정합성 검증"""
import sqlite3, json, sys, os
sys.stdout.reconfigure(encoding='utf-8')

BASE = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
DB = os.path.join(BASE, 'database', 'construction_defect_v3.db')
STATS = os.path.join(BASE, 'graph', 'kg_stats.json')

conn = sqlite3.connect(DB)
cur = conn.cursor()

cur.execute('SELECT COUNT(*) FROM projects')
sql_projects = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM defect_items')
sql_defects = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM parties')
sql_parties = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM warranty_bonds')
sql_bonds = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM liability_aggregation')
sql_liab = cur.fetchone()[0]

conn.close()

with open(STATS, encoding='utf-8') as f:
    stats = json.load(f)

kg_projects = stats['node_types']['Project']
kg_defects = stats['node_types']['DefectItem']
kg_parties = stats['node_types']['Party']

print("=== Cross-Validation: SQLite ↔ KG ===")
print(f"  Projects:     SQLite={sql_projects}, KG={kg_projects} {'✅' if sql_projects==kg_projects else '❌'}")
print(f"  DefectItems:  SQLite={sql_defects}, KG={kg_defects} {'✅' if sql_defects==kg_defects else '❌'}")
print(f"  Parties:      SQLite={sql_parties}, KG={kg_parties} {'✅' if sql_parties==kg_parties else '❌'}")
print(f"  WarrantyBonds: SQLite={sql_bonds}")
print(f"  LiabilityAgg: SQLite={sql_liab}")
print(f"\n  KG 총 노드: {stats['total_nodes']}")
print(f"  KG 총 엣지: {stats['total_edges']}")

# DB 파일 크기
db_size = os.path.getsize(DB)
graphml_size = os.path.getsize(os.path.join(BASE, 'graph', 'construction_defect_kg.graphml'))
print(f"\n=== 산출물 크기 ===")
print(f"  construction_defect_v3.db: {db_size:,} bytes ({db_size/1024:.0f} KB)")
print(f"  construction_defect_kg.graphml: {graphml_size:,} bytes ({graphml_size/1024:.0f} KB)")

all_ok = (sql_projects == kg_projects == 106) and (sql_defects == kg_defects == 824)
print(f"\n=== 정합성: {'ALL OK ✅' if all_ok else 'MISMATCH ❌'} ===")
