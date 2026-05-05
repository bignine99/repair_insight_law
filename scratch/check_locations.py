"""Check location data quality for geocoding"""
import sqlite3, json, sys, re
sys.stdout.reconfigure(encoding='utf-8')

db = sqlite3.connect('database/construction_defect_v3.db')
db.row_factory = sqlite3.Row

rows = db.execute("""
    SELECT p.project_id, p.project_name, p.location, p.court_name,
           p.total_units, p.judgment_date,
           (SELECT MAX(liability_ratio) FROM parties 
            WHERE project_id=p.project_id AND party_role LIKE '%시공사%') as liability_ratio,
           (SELECT SUM(final_liability_amount) FROM liability_aggregation
            WHERE project_id=p.project_id) as total_judgment,
           (SELECT contractor_group FROM parties
            WHERE project_id=p.project_id AND contractor_group IS NOT NULL LIMIT 1) as contractor
    FROM projects p ORDER BY p.project_id
""").fetchall()

print(f"Total projects: {len(rows)}")
has_loc = [r for r in rows if r['location']]
no_loc = [r for r in rows if not r['location']]
print(f"With location: {len(has_loc)}")
print(f"Without location: {len(no_loc)}")

# Show location samples
print("\n=== Location samples (first 20) ===")
for r in list(rows)[:20]:
    print(f"  {r['project_id']}: {r['location'] or '(없음)'}")

# Analyze location patterns
print("\n=== Location patterns ===")
regions = {}
for r in rows:
    loc = r['location'] or ''
    # Extract city/province
    parts = loc.split()
    if parts:
        region = parts[0]
        regions[region] = regions.get(region, 0) + 1

for k, v in sorted(regions.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v}건")

# Projects without location
if no_loc:
    print("\n=== Projects without location ===")
    for r in no_loc:
        print(f"  {r['project_id']}: {r['project_name']}")
