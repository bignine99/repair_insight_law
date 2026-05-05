import sqlite3, json, sys
sys.stdout.reconfigure(encoding='utf-8')

db = sqlite3.connect('database/construction_defect_v3.db')
db.row_factory = sqlite3.Row

print('=== TABLES ===')
for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall():
    cnt = db.execute(f"SELECT COUNT(*) FROM {r[0]}").fetchone()[0]
    print(f"  {r[0]}: {cnt} rows")

print('\n=== PROJECTS COLUMNS ===')
r = db.execute("SELECT * FROM projects LIMIT 1").fetchone()
print(list(dict(r).keys()))

print('\n=== PROJECTS SAMPLE (P001) ===')
r = db.execute("SELECT * FROM projects WHERE project_id='P001'").fetchone()
print(json.dumps(dict(r), ensure_ascii=False, indent=2))

print('\n=== PARTIES SAMPLE (P001) ===')
for x in db.execute("SELECT * FROM parties WHERE project_id='P001'").fetchall():
    print(json.dumps(dict(x), ensure_ascii=False))

print('\n=== DEFECT_ITEMS COLUMNS ===')
r = db.execute("SELECT * FROM defect_items LIMIT 1").fetchone()
print(list(dict(r).keys()))

print('\n=== DEFECT_ITEMS SAMPLE (P001, 3건) ===')
for x in db.execute("SELECT * FROM defect_items WHERE project_id='P001' LIMIT 3").fetchall():
    print(json.dumps(dict(x), ensure_ascii=False))

print('\n=== LIABILITY_AGG SAMPLE (P001) ===')
for x in db.execute("SELECT * FROM liability_aggregation WHERE project_id='P001'").fetchall():
    print(json.dumps(dict(x), ensure_ascii=False))

print('\n=== WARRANTY_BONDS SAMPLE (P001) ===')
for x in db.execute("SELECT * FROM warranty_bonds WHERE project_id='P001' LIMIT 3").fetchall():
    print(json.dumps(dict(x), ensure_ascii=False))

# Acceptance rate query
print('\n=== ACCEPTANCE RATE (P001) ===')
total = db.execute("SELECT COUNT(*) FROM defect_items WHERE project_id='P001' AND item_type='하자'").fetchone()[0]
accepted = db.execute("SELECT COUNT(*) FROM defect_items WHERE project_id='P001' AND item_type='하자' AND judgment_result='ACCEPTED'").fetchone()[0]
print(f"Total defects: {total}, Accepted: {accepted}, Rate: {accepted/total*100:.1f}%")
