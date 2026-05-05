import sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
c = sqlite3.connect(r'database\construction_defect.db')
r = c.execute("SELECT project_id, case_no, project_name FROM judgment_projects WHERE project_id='P052'").fetchall()
print('P052:', r)
total = c.execute("SELECT COUNT(*) FROM judgment_projects").fetchone()[0]
print(f'Total projects: {total}')
defects = c.execute("SELECT COUNT(*) FROM judgment_defects WHERE project_id='P052'").fetchone()[0]
parties = c.execute("SELECT COUNT(*) FROM parties WHERE project_id='P052'").fetchone()[0]
bonds = c.execute("SELECT COUNT(*) FROM warranty_bonds WHERE project_id='P052'").fetchone()[0]
liab = c.execute("SELECT COUNT(*) FROM liability_aggregation WHERE project_id='P052'").fetchone()[0]
print(f'P052 details: defects={defects}, parties={parties}, bonds={bonds}, liability={liab}')
