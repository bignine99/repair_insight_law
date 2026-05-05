import sqlite3, sys, json, os
sys.stdout.reconfigure(encoding='utf-8')
conn = sqlite3.connect('construction_defect.db')
c = conn.cursor()

# Check tables
tables = c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
print("Tables:", [t[0] for t in tables])

# Check P052
for t in ['projects','parties','defects','warranty_bonds','liability_aggregation']:
    for tbl in [t, f'judgment_{t}']:
        try:
            rows = c.execute(f"SELECT COUNT(*) FROM {tbl} WHERE project_id='P052'").fetchone()
            print(f"  {tbl}: {rows[0]} rows for P052")
            break
        except:
            pass

# Also check JSON
jf = 'structured/P052_judgment.json'
if os.path.exists(jf):
    d = json.load(open(jf, encoding='utf-8'))
    print(f"\nJSON exists: {d['project']['project_name']} ({d['project']['case_no']})")
    print(f"  defects={len(d['defect_items'])}, parties={len(d['parties'])}, bonds={len(d['warranty_bonds'])}, liability={len(d['liability_aggregation'])}")
else:
    print("\nJSON NOT FOUND!")

# Total count
for tbl in tables:
    tn = tbl[0]
    cnt = c.execute(f"SELECT COUNT(*) FROM {tn}").fetchone()[0]
    print(f"  {tn}: {cnt} total")
