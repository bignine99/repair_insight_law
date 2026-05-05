"""
Stage 3.3.1 — SQLite v3 스키마 재설계 + structured_v2 적재
입력: structured_v2/*.json (106건)
출력: database/construction_defect_v3.db

v3.0 정규화 스키마 반영:
  - 20개 차원, 236개 노드
  - item_type, work_class, work_type_standard, location_space 등 신규 필드
  - *_raw 원본 보존 필드
"""
import sqlite3, json, os, sys, glob, re
sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
STRUCTURED_DIR = os.path.join(BASE_DIR, 'structured_v2')
DB_DIR = os.path.join(BASE_DIR, 'database')
DB_PATH = os.path.join(DB_DIR, 'construction_defect_v3.db')

os.makedirs(DB_DIR, exist_ok=True)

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

# === 1. DB 생성 ===
print("=== Stage 3.3.1: SQLite v3 구축 ===\n")

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
    print(f"기존 DB 삭제: {DB_PATH}")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# === 2. 스키마 생성 ===
print("--- Step 1: 스키마 생성 ---")

cur.executescript("""
-- projects: 프로젝트(사건) 정보
CREATE TABLE projects (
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
    -- metadata
    total_defect_items_found INTEGER,
    has_appendix_table INTEGER,
    appendix_pages TEXT,
    extraction_confidence TEXT,
    extraction_notes TEXT
);

-- parties: 당사자 (원고, 피고_시공사, 피고_보증사 등)
CREATE TABLE parties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    party_name TEXT,
    party_role TEXT,
    party_role_raw TEXT,
    representative TEXT,
    law_firm TEXT,
    construction_scope TEXT,
    liability_ratio REAL,
    area_assignment_ratio REAL,
    -- v3.0 정규화 필드
    contractor_group TEXT,
    developer_type TEXT,
    guarantor_group TEXT,
    firm_name TEXT,
    notes TEXT,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

-- defect_items: 하자항목 (핵심 테이블)
CREATE TABLE defect_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    defect_id TEXT,
    -- v3.0 항목 유형
    item_type TEXT,
    -- v3.0 공사분류체계
    work_class TEXT,
    work_class_code TEXT,
    work_type_standard TEXT,
    work_type_standard_code TEXT,
    -- 공종
    work_type_major TEXT,
    work_type_major_raw TEXT,
    work_type_detail TEXT,
    -- 위치
    location_category TEXT,
    location_category_raw TEXT,
    location_sub TEXT,
    location_sub_raw TEXT,
    location_space TEXT,
    -- 하자 정보
    defect_type TEXT,
    defect_type_raw TEXT,
    warranty_year TEXT,
    warranty_year_raw TEXT,
    -- 판결
    judgment_result TEXT,
    judgment_result_raw TEXT,
    -- cause_profile (플랫화)
    primary_cause TEXT,
    secondary_causes TEXT,
    liability_limit_applied INTEGER,
    cause_liability_ratio REAL,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

-- warranty_bonds: 하자보수보증
CREATE TABLE warranty_bonds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    bond_type TEXT,
    bond_type_raw TEXT,
    issuer TEXT,
    beneficiary TEXT,
    warranty_year TEXT,
    bond_year INTEGER,
    bond_period_start TEXT,
    bond_period_end TEXT,
    bond_amount REAL,
    judgment_amount REAL,
    work_scope TEXT,
    bond_scope TEXT,
    status TEXT,
    notes TEXT,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

-- liability_aggregation: 책임 집계
CREATE TABLE liability_aggregation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    responsible_party TEXT,
    area_type TEXT,
    warranty_year TEXT,
    repair_cost_subtotal REAL,
    repair_cost_adjusted REAL,
    joint_liability_amount REAL,
    final_liability_amount REAL,
    notes TEXT,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

-- 인덱스
CREATE INDEX idx_parties_proj ON parties(project_id);
CREATE INDEX idx_parties_role ON parties(party_role);
CREATE INDEX idx_parties_contractor ON parties(contractor_group);
CREATE INDEX idx_defects_proj ON defect_items(project_id);
CREATE INDEX idx_defects_item_type ON defect_items(item_type);
CREATE INDEX idx_defects_work_class ON defect_items(work_class);
CREATE INDEX idx_defects_judgment ON defect_items(judgment_result);
CREATE INDEX idx_defects_defect_type ON defect_items(defect_type);
CREATE INDEX idx_defects_warranty ON defect_items(warranty_year);
CREATE INDEX idx_defects_location ON defect_items(location_space);
CREATE INDEX idx_bonds_proj ON warranty_bonds(project_id);
CREATE INDEX idx_liab_proj ON liability_aggregation(project_id);
""")
conn.commit()
print("  5개 테이블 + 12개 인덱스 생성 완료\n")

# === 3. JSON 파일 적재 ===
print("--- Step 2: structured_v2 JSON 적재 ---")
json_files = sorted(glob.glob(os.path.join(STRUCTURED_DIR, '*_judgment.json')))
print(f"  발견: {len(json_files)}개 파일\n")

total_projects = 0
total_parties = 0
total_defects = 0
total_bonds = 0
total_liab = 0

for jf in json_files:
    with open(jf, 'r', encoding='utf-8') as f:
        data = clean_obj(json.load(f))

    proj = data['project']
    pid = proj['project_id']
    meta = data.get('metadata', {})

    # projects
    cur.execute("""
        INSERT INTO projects VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        pid, proj.get('case_no'), proj.get('case_name'), proj.get('project_name'),
        proj.get('location'), proj.get('total_units'), proj.get('total_buildings'),
        proj.get('use_approval_date'), proj.get('lawsuit_date'), proj.get('judgment_date'),
        proj.get('court_name'), proj.get('court_division'),
        meta.get('total_defect_items_found'), 1 if meta.get('has_appendix_table') else 0,
        meta.get('appendix_pages'), meta.get('extraction_confidence'), meta.get('extraction_notes')
    ))
    total_projects += 1

    # parties
    for p in data.get('parties', []):
        cur.execute("""
            INSERT INTO parties (project_id, party_name, party_role, party_role_raw,
                representative, law_firm, construction_scope, liability_ratio,
                area_assignment_ratio, contractor_group, developer_type,
                guarantor_group, firm_name, notes)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            pid, p.get('party_name'), p.get('party_role'), p.get('party_role_raw'),
            p.get('representative'), p.get('law_firm'), p.get('construction_scope'),
            p.get('liability_ratio'), p.get('area_assignment_ratio'),
            p.get('contractor_group'), p.get('developer_type'),
            p.get('guarantor_group'), p.get('firm_name'), p.get('notes')
        ))
        total_parties += 1

    # defect_items
    for d in data.get('defect_items', []):
        cp = d.get('cause_profile', {})
        sc = cp.get('secondary_causes', [])
        cur.execute("""
            INSERT INTO defect_items (project_id, defect_id, item_type,
                work_class, work_class_code, work_type_standard, work_type_standard_code,
                work_type_major, work_type_major_raw, work_type_detail,
                location_category, location_category_raw, location_sub, location_sub_raw,
                location_space, defect_type, defect_type_raw,
                warranty_year, warranty_year_raw,
                judgment_result, judgment_result_raw,
                primary_cause, secondary_causes, liability_limit_applied, cause_liability_ratio)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            pid, d.get('defect_id'), d.get('item_type'),
            d.get('work_class'), d.get('work_class_code'),
            d.get('work_type_standard'), d.get('work_type_standard_code'),
            d.get('work_type_major'), d.get('work_type_major_raw'), d.get('work_type_detail'),
            d.get('location_category'), d.get('location_category_raw'),
            d.get('location_sub'), d.get('location_sub_raw'),
            d.get('location_space'), d.get('defect_type'), d.get('defect_type_raw'),
            d.get('warranty_year'), d.get('warranty_year_raw'),
            d.get('judgment_result'), d.get('judgment_result_raw'),
            cp.get('primary_cause'), '|'.join(sc) if sc else None,
            1 if cp.get('liability_limit_applied') else 0,
            cp.get('liability_ratio')
        ))
        total_defects += 1

    # warranty_bonds
    for b in data.get('warranty_bonds', []):
        # bond_year: 여러 가능한 필드명 처리
        bond_year = b.get('bond_year') or b.get('year')
        if bond_year is not None:
            try:
                bond_year = int(bond_year)
            except (ValueError, TypeError):
                bond_year = None
        cur.execute("""
            INSERT INTO warranty_bonds (project_id, bond_type, bond_type_raw,
                issuer, beneficiary, warranty_year, bond_year,
                bond_period_start, bond_period_end, bond_amount,
                judgment_amount, work_scope, bond_scope, status, notes)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            pid, b.get('bond_type'), b.get('bond_type_raw'),
            b.get('issuer'), b.get('beneficiary'),
            b.get('warranty_year'), bond_year,
            b.get('bond_period_start'), b.get('bond_period_end'),
            b.get('bond_amount') or b.get('amount'),
            b.get('judgment_amount') or b.get('claimed_amount'),
            b.get('work_scope'), b.get('bond_scope'),
            b.get('status'), b.get('bond_note') or b.get('notes')
        ))
        total_bonds += 1

    # liability_aggregation
    for la in data.get('liability_aggregation', []):
        cur.execute("""
            INSERT INTO liability_aggregation (project_id, responsible_party, area_type,
                warranty_year, repair_cost_subtotal, repair_cost_adjusted,
                joint_liability_amount, final_liability_amount, notes)
            VALUES (?,?,?,?,?,?,?,?,?)
        """, (
            pid, la.get('responsible_party'), la.get('area_type'),
            la.get('warranty_year'), la.get('repair_cost_subtotal'),
            la.get('repair_cost_adjusted'), la.get('joint_liability_amount'),
            la.get('final_liability_amount'), la.get('notes')
        ))
        total_liab += 1

conn.commit()

print(f"  적재 완료:")
print(f"    projects:              {total_projects:,}건")
print(f"    parties:               {total_parties:,}건")
print(f"    defect_items:          {total_defects:,}건")
print(f"    warranty_bonds:        {total_bonds:,}건")
print(f"    liability_aggregation: {total_liab:,}건")

# === 4. 검증 쿼리 ===
print(f"\n--- Step 3: 검증 쿼리 ---")

# item_type 분포
cur.execute("SELECT item_type, COUNT(*) FROM defect_items GROUP BY item_type ORDER BY COUNT(*) DESC")
print("\n  [defect_items] item_type 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

# work_class 분포
cur.execute("SELECT work_class, COUNT(*) FROM defect_items WHERE work_class IS NOT NULL GROUP BY work_class ORDER BY COUNT(*) DESC")
print("\n  [defect_items] work_class 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

# court_name 분포
cur.execute("SELECT court_name, COUNT(*) FROM projects GROUP BY court_name ORDER BY COUNT(*) DESC")
print("\n  [projects] court_name 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

# party_role 분포
cur.execute("SELECT party_role, COUNT(*) FROM parties GROUP BY party_role ORDER BY COUNT(*) DESC")
print("\n  [parties] party_role 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

# judgment_result 분포
cur.execute("SELECT judgment_result, COUNT(*) FROM defect_items GROUP BY judgment_result ORDER BY COUNT(*) DESC")
print("\n  [defect_items] judgment_result 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

# contractor_group 분포 (Top 10)
cur.execute("SELECT contractor_group, COUNT(*) FROM parties WHERE contractor_group IS NOT NULL GROUP BY contractor_group ORDER BY COUNT(*) DESC LIMIT 10")
print("\n  [parties] contractor_group Top 10:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]}건")

conn.close()
print(f"\n=== 완료: {DB_PATH} ({os.path.getsize(DB_PATH):,} bytes) ===")
