"""
판결문 JSON → SQLite DB 적재 스크립트
- structured/ 디렉토리의 *_judgment.json 파일들을 읽어 DB에 적재
- [cite: X] 태그 자동 제거
- 테이블: judgment_projects, parties, judgment_defects, warranty_bonds, liability_aggregation
"""
import sqlite3, json, os, re, sys, glob
sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\database\construction_defect.db'
STRUCTURED = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured'

def clean_cite(val):
    """Remove [cite: X] tags from strings"""
    if isinstance(val, str):
        return re.sub(r'\[cite:\s*\d+\]', '', val).strip()
    return val

def clean_obj(obj):
    """Recursively clean [cite: X] from all string values"""
    if isinstance(obj, dict):
        return {k: clean_obj(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [clean_obj(v) for v in obj]
    elif isinstance(obj, str):
        return clean_cite(obj)
    return obj

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# === 1. 테이블 생성 ===
print("=== Step 1: 판결문 테이블 생성 ===")

cur.executescript("""
DROP TABLE IF EXISTS liability_aggregation;
DROP TABLE IF EXISTS warranty_bonds;
DROP TABLE IF EXISTS judgment_defects;
DROP TABLE IF EXISTS parties;
DROP TABLE IF EXISTS judgment_projects;

CREATE TABLE judgment_projects (
    project_id TEXT PRIMARY KEY,
    case_no TEXT,
    case_name TEXT,
    project_name TEXT,
    location TEXT,
    total_units INTEGER,
    total_buildings INTEGER,
    use_approval_date TEXT,
    lawsuit_date TEXT,
    judgment_date TEXT,
    court_name TEXT,
    court_division TEXT,
    total_defect_items_found INTEGER,
    has_appendix_table INTEGER,
    appendix_pages TEXT,
    extraction_confidence TEXT,
    extraction_notes TEXT
);

CREATE TABLE parties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT,
    party_name TEXT,
    party_role TEXT,
    representative TEXT,
    law_firm TEXT,
    construction_scope TEXT,
    liability_ratio REAL,
    area_assignment_ratio REAL,
    FOREIGN KEY (project_id) REFERENCES judgment_projects(project_id)
);

CREATE TABLE judgment_defects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT,
    defect_id TEXT,
    work_type_major TEXT,
    work_type_detail TEXT,
    location_category TEXT,
    location_sub TEXT,
    location_detail TEXT,
    building_no TEXT,
    defect_description TEXT,
    defect_type TEXT,
    defect_severity TEXT,
    warranty_year TEXT,
    judgment_result TEXT,
    exclusion_reason TEXT,
    primary_cause TEXT,
    secondary_causes TEXT,
    liability_limit_applied INTEGER,
    cause_liability_ratio REAL,
    cause_note TEXT,
    FOREIGN KEY (project_id) REFERENCES judgment_projects(project_id)
);

CREATE TABLE warranty_bonds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT,
    bond_type TEXT,
    issuer TEXT,
    beneficiary TEXT,
    warranty_year TEXT,
    bond_period_start TEXT,
    bond_period_end TEXT,
    bond_amount REAL,
    work_scope TEXT,
    FOREIGN KEY (project_id) REFERENCES judgment_projects(project_id)
);

CREATE TABLE liability_aggregation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT,
    responsible_party TEXT,
    area_type TEXT,
    warranty_year TEXT,
    repair_cost_subtotal REAL,
    repair_cost_adjusted REAL,
    joint_liability_amount REAL,
    final_liability_amount REAL,
    FOREIGN KEY (project_id) REFERENCES judgment_projects(project_id)
);

CREATE INDEX idx_parties_proj ON parties(project_id);
CREATE INDEX idx_jdefects_proj ON judgment_defects(project_id);
CREATE INDEX idx_jdefects_result ON judgment_defects(judgment_result);
CREATE INDEX idx_bonds_proj ON warranty_bonds(project_id);
CREATE INDEX idx_liability_proj ON liability_aggregation(project_id);
""")
conn.commit()
print("  6개 테이블 + 5개 인덱스 생성 완료\n")

# === 2. JSON 파일 로드 ===
print("=== Step 2: JSON 파일 적재 ===")
json_files = sorted(glob.glob(os.path.join(STRUCTURED, '*_judgment.json')))
print(f"  발견: {len(json_files)}개 파일\n")

for jf in json_files:
    fname = os.path.basename(jf)
    with open(jf, 'r', encoding='utf-8') as f:
        data = clean_obj(json.load(f))
    
    proj = data['project']
    pid = proj['project_id']
    meta = data.get('metadata', {})
    
    # judgment_projects
    cur.execute("""
        INSERT OR REPLACE INTO judgment_projects VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        pid, proj.get('case_no'), proj.get('case_name'), proj.get('project_name'),
        proj.get('location'), proj.get('total_units'), proj.get('total_buildings'),
        proj.get('use_approval_date'), proj.get('lawsuit_date'), proj.get('judgment_date'),
        proj.get('court_name'), proj.get('court_division'),
        meta.get('total_defect_items_found'), 1 if meta.get('has_appendix_table') else 0,
        meta.get('appendix_pages'), meta.get('extraction_confidence'), meta.get('extraction_notes')
    ))
    
    # parties
    for p in data.get('parties', []):
        cur.execute("""
            INSERT INTO parties (project_id, party_name, party_role, representative,
                law_firm, construction_scope, liability_ratio, area_assignment_ratio)
            VALUES (?,?,?,?,?,?,?,?)
        """, (pid, p.get('party_name'), p.get('party_role'), p.get('representative'),
              p.get('law_firm'), p.get('construction_scope'),
              p.get('liability_ratio'), p.get('area_assignment_ratio')))
    
    # judgment_defects
    for d in data.get('defect_items', []):
        cp = d.get('cause_profile', {})
        sev = d.get('defect_severity', [])
        sc = cp.get('secondary_causes', [])
        cur.execute("""
            INSERT INTO judgment_defects (project_id, defect_id, work_type_major, work_type_detail,
                location_category, location_sub, location_detail, building_no,
                defect_description, defect_type, defect_severity, warranty_year,
                judgment_result, exclusion_reason, primary_cause, secondary_causes,
                liability_limit_applied, cause_liability_ratio, cause_note)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (pid, d.get('defect_id'), d.get('work_type_major'), d.get('work_type_detail'),
              d.get('location_category'), d.get('location_sub'), d.get('location_detail'),
              d.get('building_no'), d.get('defect_description'), d.get('defect_type'),
              '|'.join(sev) if sev else None, d.get('warranty_year'),
              d.get('judgment_result'), d.get('exclusion_reason'),
              cp.get('primary_cause'), '|'.join(sc) if sc else None,
              1 if cp.get('liability_limit_applied') else 0,
              cp.get('liability_ratio'), cp.get('cause_note')))
    
    # warranty_bonds
    for b in data.get('warranty_bonds', []):
        cur.execute("""
            INSERT INTO warranty_bonds (project_id, bond_type, issuer, beneficiary,
                warranty_year, bond_period_start, bond_period_end, bond_amount, work_scope)
            VALUES (?,?,?,?,?,?,?,?,?)
        """, (pid, b.get('bond_type'), b.get('issuer'), b.get('beneficiary'),
              b.get('warranty_year'), b.get('bond_period_start'), b.get('bond_period_end'),
              b.get('bond_amount'), b.get('work_scope')))
    
    # liability_aggregation
    for la in data.get('liability_aggregation', []):
        cur.execute("""
            INSERT INTO liability_aggregation (project_id, responsible_party, area_type,
                warranty_year, repair_cost_subtotal, repair_cost_adjusted,
                joint_liability_amount, final_liability_amount)
            VALUES (?,?,?,?,?,?,?,?)
        """, (pid, la.get('responsible_party'), la.get('area_type'),
              la.get('warranty_year'), la.get('repair_cost_subtotal'),
              la.get('repair_cost_adjusted'), la.get('joint_liability_amount'),
              la.get('final_liability_amount')))
    
    n_p = len(data.get('parties', []))
    n_d = len(data.get('defect_items', []))
    n_b = len(data.get('warranty_bonds', []))
    n_l = len(data.get('liability_aggregation', []))
    print(f"  {pid} ({proj.get('project_name','')}) → parties={n_p}, defects={n_d}, bonds={n_b}, liability={n_l}")

conn.commit()

# === 3. 검증 ===
print("\n=== Step 3: 검증 ===")
for tbl in ['judgment_projects', 'parties', 'judgment_defects', 'warranty_bonds', 'liability_aggregation']:
    cur.execute(f"SELECT COUNT(*) FROM {tbl}")
    print(f"  {tbl}: {cur.fetchone()[0]}건")

cur.execute("""
    SELECT judgment_result, COUNT(*) FROM judgment_defects GROUP BY judgment_result ORDER BY COUNT(*) DESC
""")
print("\n  판결 결과 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

cur.execute("""
    SELECT primary_cause, COUNT(*) FROM judgment_defects GROUP BY primary_cause ORDER BY COUNT(*) DESC LIMIT 8
""")
print("\n  하자 원인(판결문) 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

conn.close()
print(f"\n=== 완료 ===")
