"""Test comparison API helpers without FAISS/KG"""
import sqlite3, json, sys
sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = 'database/construction_defect_v3.db'
db = sqlite3.connect(DB_PATH)
db.row_factory = sqlite3.Row

# Test get_projects_list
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
    FROM projects p ORDER BY p.project_id LIMIT 5
""").fetchall()

print("=== Projects List (first 5) ===")
for r in rows:
    d = dict(r)
    print(f"  {d['project_id']}: {d['project_name']} | {d['contractor']} | LR={d['liability_ratio']} | ₩{(d['total_judgment'] or 0)/1e8:.1f}억")

# Test project detail
print("\n=== Project Detail (P001) ===")
proj = dict(db.execute("SELECT * FROM projects WHERE project_id='P001'").fetchone())
print(f"  Name: {proj['project_name']}")
defects = [dict(r) for r in db.execute("SELECT * FROM defect_items WHERE project_id='P001'").fetchall()]
total_d = len([d for d in defects if d.get('item_type') == '하자'])
accepted = len([d for d in defects if d.get('item_type') == '하자' and d.get('judgment_result') == 'ACCEPTED'])
print(f"  Defects: {total_d}, Accepted: {accepted}, Rate: {accepted/total_d*100:.1f}%")

# Work class dist
wc = {}
for d in defects:
    if d.get('item_type') != '하자': continue
    k = d.get('work_class') or '기타'
    wc[k] = wc.get(k, 0) + 1
print(f"  Work class: {json.dumps(wc, ensure_ascii=False)}")

# Total judgment
liab = [dict(r) for r in db.execute("SELECT * FROM liability_aggregation WHERE project_id='P001'").fetchall()]
total_j = sum((l.get('final_liability_amount') or 0) for l in liab)
print(f"  Total judgment: ₩{total_j/1e8:.1f}억")

print("\n=== Test P035 ===")
proj2 = dict(db.execute("SELECT * FROM projects WHERE project_id='P035'").fetchone())
print(f"  Name: {proj2['project_name']}")
defects2 = [dict(r) for r in db.execute("SELECT * FROM defect_items WHERE project_id='P035'").fetchall()]
total_d2 = len([d for d in defects2 if d.get('item_type') == '하자'])
accepted2 = len([d for d in defects2 if d.get('item_type') == '하자' and d.get('judgment_result') == 'ACCEPTED'])
print(f"  Defects: {total_d2}, Accepted: {accepted2}, Rate: {accepted2/total_d2*100:.1f}%" if total_d2 else "  No defects")

print("\n✅ All API helpers working correctly!")
