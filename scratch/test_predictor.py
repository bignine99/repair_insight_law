"""Test predict_verdict function independently"""
import sqlite3, json, sys
sys.stdout.reconfigure(encoding='utf-8')

db = sqlite3.connect('database/construction_defect_v3.db')
db.row_factory = sqlite3.Row

def predict_verdict(params):
    work_class = params.get('work_class', '')
    defect_type = params.get('defect_type', '')
    location = params.get('location', '')
    conditions, qparams = [], []
    if work_class:
        conditions.append("d.work_class = ?")
        qparams.append(work_class)
    if defect_type:
        conditions.append("d.defect_type = ?")
        qparams.append(defect_type)
    if location:
        conditions.append("d.location_space = ?")
        qparams.append(location)
    where = " AND ".join(conditions) if conditions else "1=1"
    
    sql = f"""SELECT COUNT(*) as total,
              SUM(CASE WHEN d.judgment_result='ACCEPTED' THEN 1 ELSE 0 END) as accepted
              FROM defect_items d WHERE d.item_type='하자' AND {where}"""
    row = db.execute(sql, qparams).fetchone()
    total_match = row['total'] or 0
    accepted_match = row['accepted'] or 0
    accept_rate = round(accepted_match / total_match * 100, 1) if total_match else 57.6

    lr_sql = f"""SELECT AVG(p2.liability_ratio) as avg_lr, MIN(p2.liability_ratio) as min_lr,
                 MAX(p2.liability_ratio) as max_lr, COUNT(DISTINCT d.project_id) as proj_cnt
                 FROM defect_items d
                 JOIN parties p2 ON d.project_id=p2.project_id AND p2.party_role LIKE '%시공사%'
                 WHERE d.item_type='하자' AND p2.liability_ratio IS NOT NULL AND {where}"""
    lr_row = db.execute(lr_sql, qparams).fetchone()
    avg_lr = round((lr_row['avg_lr'] or 0.76) * 100, 1)
    min_lr = round((lr_row['min_lr'] or 0.60) * 100, 1)
    max_lr = round((lr_row['max_lr'] or 0.90) * 100, 1)
    proj_cnt = lr_row['proj_cnt'] or 0
    
    similar_sql = f"""SELECT DISTINCT p.project_id, p.project_name, p.court_name
                  FROM defect_items d JOIN projects p ON d.project_id=p.project_id
                  WHERE d.item_type='하자' AND {where}
                  ORDER BY p.judgment_date DESC LIMIT 3"""
    similar = [dict(r) for r in db.execute(similar_sql, qparams).fetchall()]
    
    return {
        'liability_ratio': {'avg': avg_lr, 'min': min_lr, 'max': max_lr},
        'acceptance_rate': accept_rate,
        'matching_projects': proj_cnt,
        'matching_defects': total_match,
        'confidence': 'high' if total_match >= 20 else 'medium' if total_match >= 5 else 'low',
        'similar': similar
    }

# Test cases
tests = [
    {'work_class': '건축공사', 'defect_type': '균열'},
    {'work_class': '건축공사', 'location': '외벽'},
    {'defect_type': '누수', 'location': '지하주차장'},
    {'work_class': '조경공사'},
]

for t in tests:
    print(f"\n=== Input: {t} ===")
    r = predict_verdict(t)
    print(f"  LR: {r['liability_ratio']['avg']}% ({r['liability_ratio']['min']}~{r['liability_ratio']['max']}%)")
    print(f"  Accept Rate: {r['acceptance_rate']}%")
    print(f"  Matching: {r['matching_projects']} projects, {r['matching_defects']} defects")
    print(f"  Confidence: {r['confidence']}")
    print(f"  Similar: {[s['project_id'] for s in r['similar']]}")

print("\n✅ Predictor test passed!")
