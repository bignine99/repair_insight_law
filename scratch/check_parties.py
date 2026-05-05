import sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\database\construction_defect_v3.db')
c = db.cursor()

print("=== parties 컬럼 ===")
for col in c.execute('PRAGMA table_info(parties)').fetchall():
    print(f"  {col[1]}")

print("\n=== 시공사 역할별 건수 ===")
for r in c.execute("SELECT party_role, COUNT(*) FROM parties GROUP BY party_role").fetchall():
    print(f"  {r[0]}: {r[1]}")

print("\n=== dashboard_data.json constructor_type 분포 ===")
import json
jdata = json.load(open(r'C:\Users\cho\Desktop\Temp\05 Code\251123_NNHomepage\src\app\repair_insight_law\data\dashboard_data.json', 'r', encoding='utf-8'))
from collections import Counter
ctypes = Counter(d.get('constructor_type','') for d in jdata)
for k,v in ctypes.most_common(15):
    print(f"  {k}: {v}")

db.close()
