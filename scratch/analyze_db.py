import sqlite3, sys, json
sys.stdout.reconfigure(encoding='utf-8')

db = sqlite3.connect(r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\database\construction_defect_v3.db')
db.row_factory = sqlite3.Row
c = db.cursor()

# 테이블 건수
tables = ['projects','parties','defect_items','liability_aggregation','warranty_bonds']
print("=== 테이블 현황 ===")
for t in tables:
    cnt = c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
    print(f"  {t}: {cnt}건")

# defect_items 컬럼
print("\n=== defect_items 컬럼 ===")
for col in c.execute('PRAGMA table_info(defect_items)').fetchall():
    print(f"  {col[1]} ({col[2]})")

# 핵심 분포 통계
print("\n=== 주요 분포 ===")
print("\nwork_class 분포:")
for r in c.execute("SELECT work_class, COUNT(*) as cnt FROM defect_items WHERE work_class IS NOT NULL GROUP BY work_class ORDER BY cnt DESC").fetchall():
    print(f"  {r[0]}: {r[1]}")

print("\ndefect_type 분포:")
for r in c.execute("SELECT defect_type, COUNT(*) as cnt FROM defect_items WHERE defect_type IS NOT NULL GROUP BY defect_type ORDER BY cnt DESC").fetchall():
    print(f"  {r[0]}: {r[1]}")

print("\nlocation_space 분포 (상위 10):")
for r in c.execute("SELECT location_space, COUNT(*) as cnt FROM defect_items WHERE location_space IS NOT NULL GROUP BY location_space ORDER BY cnt DESC LIMIT 10").fetchall():
    print(f"  {r[0]}: {r[1]}")

print("\nwarranty_year 분포:")
for r in c.execute("SELECT warranty_year, COUNT(*) as cnt FROM defect_items WHERE warranty_year IS NOT NULL GROUP BY warranty_year ORDER BY cnt DESC").fetchall():
    print(f"  {r[0]}: {r[1]}")

print("\njudgment_result 분포:")
for r in c.execute("SELECT judgment_result, COUNT(*) as cnt FROM defect_items WHERE judgment_result IS NOT NULL GROUP BY judgment_result ORDER BY cnt DESC").fetchall():
    print(f"  {r[0]}: {r[1]}")

print("\nprimary_cause 분포:")
for r in c.execute("SELECT primary_cause, COUNT(*) as cnt FROM defect_items WHERE primary_cause IS NOT NULL GROUP BY primary_cause ORDER BY cnt DESC").fetchall():
    print(f"  {r[0]}: {r[1]}")

# 현재 dashboard_data.json의 항목 수 확인
print("\n=== dashboard_data.json 필드 확인 ===")
jpath = r'C:\Users\cho\Desktop\Temp\05 Code\251123_NNHomepage\src\app\repair_insight_law\data\dashboard_data.json'
jdata = json.load(open(jpath, 'r', encoding='utf-8'))
print(f"  항목수: {len(jdata)}")
if jdata:
    print(f"  필드: {list(jdata[0].keys())}")

db.close()
