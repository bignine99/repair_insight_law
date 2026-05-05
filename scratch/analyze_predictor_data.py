"""Analyze data distributions for verdict predictor"""
import sqlite3, json, sys
sys.stdout.reconfigure(encoding='utf-8')

db = sqlite3.connect('database/construction_defect_v3.db')
db.row_factory = sqlite3.Row

# 1. Work class distribution + avg liability ratio
print("=== Work Class → Avg Liability Ratio ===")
rows = db.execute("""
    SELECT d.work_class, COUNT(*) as cnt,
           AVG(CASE WHEN d.judgment_result='ACCEPTED' THEN 1.0 ELSE 0.0 END) as accept_rate
    FROM defect_items d WHERE d.item_type='하자' AND d.work_class IS NOT NULL
    GROUP BY d.work_class ORDER BY cnt DESC
""").fetchall()
for r in rows:
    print(f"  {r['work_class']}: {r['cnt']}건, 인용률={r['accept_rate']*100:.1f}%")

# 2. Defect type → acceptance rate
print("\n=== Defect Type → Acceptance Rate ===")
rows = db.execute("""
    SELECT d.defect_type, COUNT(*) as cnt,
           AVG(CASE WHEN d.judgment_result='ACCEPTED' THEN 1.0 ELSE 0.0 END) as accept_rate
    FROM defect_items d WHERE d.item_type='하자' AND d.defect_type IS NOT NULL
    GROUP BY d.defect_type ORDER BY cnt DESC
""").fetchall()
for r in rows:
    print(f"  {r['defect_type']}: {r['cnt']}건, 인용률={r['accept_rate']*100:.1f}%")

# 3. Contractor group → liability ratio
print("\n=== Contractor Group → Avg Liability Ratio ===")
rows = db.execute("""
    SELECT p.contractor_group, COUNT(DISTINCT p.project_id) as projects,
           AVG(p.liability_ratio) as avg_lr
    FROM parties p WHERE p.contractor_group IS NOT NULL AND p.liability_ratio IS NOT NULL
    GROUP BY p.contractor_group ORDER BY projects DESC LIMIT 15
""").fetchall()
for r in rows:
    print(f"  {r['contractor_group']}: {r['projects']}건, 평균LR={r['avg_lr']*100:.1f}%")

# 4. Liability ratio distribution
print("\n=== Liability Ratio Distribution ===")
rows = db.execute("""
    SELECT CAST(liability_ratio*100 AS INT) as lr_pct, COUNT(*) as cnt
    FROM parties WHERE party_role LIKE '%시공사%' AND liability_ratio IS NOT NULL
    GROUP BY lr_pct ORDER BY lr_pct
""").fetchall()
for r in rows:
    print(f"  {r['lr_pct']}%: {r['cnt']}건")

# 5. Location space → acceptance rate
print("\n=== Location Space → Acceptance Rate ===")
rows = db.execute("""
    SELECT d.location_space, COUNT(*) as cnt,
           AVG(CASE WHEN d.judgment_result='ACCEPTED' THEN 1.0 ELSE 0.0 END) as accept_rate
    FROM defect_items d WHERE d.item_type='하자' AND d.location_space IS NOT NULL
    GROUP BY d.location_space ORDER BY cnt DESC LIMIT 10
""").fetchall()
for r in rows:
    print(f"  {r['location_space']}: {r['cnt']}건, 인용률={r['accept_rate']*100:.1f}%")

print("\n✅ Data analysis complete")
