"""
마스터 DB 구축 스크립트
소스:
  1. 하자보수DB.xlsx → defect_items 테이블 (31,871건)
  2. litigation_list.xlsx → projects 테이블 (106건)
출력:
  construction_defect.db (SQLite)
"""
import openpyxl
import sqlite3
import sys
import os
import re

sys.stdout.reconfigure(encoding='utf-8')

RAW_DIR = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation'
DB_DIR = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\database'
STRUCTURED_DIR = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured'
DB_PATH = os.path.join(DB_DIR, 'construction_defect.db')

os.makedirs(DB_DIR, exist_ok=True)

# === 1. 기존 개별 JSON 삭제 ===
print("=== Step 1: 기존 개별 JSON 삭제 ===")
deleted = 0
if os.path.exists(STRUCTURED_DIR):
    for f in os.listdir(STRUCTURED_DIR):
        if f.endswith('.json'):
            os.remove(os.path.join(STRUCTURED_DIR, f))
            deleted += 1
print(f"  삭제 완료: {deleted}개 JSON 파일\n")

# === 2. SQLite DB 생성 ===
print("=== Step 2: SQLite DB 생성 ===")
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# --- projects 테이블 ---
cur.execute("""
CREATE TABLE projects (
    project_id TEXT PRIMARY KEY,
    court_name TEXT,
    case_no TEXT,
    project_name TEXT,
    region TEXT,
    constructor TEXT,
    total_units INTEGER,
    claim_amount TEXT,
    appraisal_amount TEXT,
    judgment_amount TEXT,
    liability_ratio REAL,
    trial_duration TEXT
)
""")

# --- defect_items 테이블 ---
cur.execute("""
CREATE TABLE defect_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_code_name TEXT,
    project_id TEXT,
    item_no INTEGER,
    construction_class TEXT,
    work_type_major TEXT,
    defect_cause TEXT,
    defect_result TEXT,
    space_category TEXT,
    space_info TEXT,
    part_info TEXT,
    cost_pre_uninst REAL DEFAULT 0,
    cost_pre_change REAL DEFAULT 0,
    cost_pre_design REAL DEFAULT 0,
    cost_post_1yr REAL DEFAULT 0,
    cost_post_2yr REAL DEFAULT 0,
    cost_post_3yr REAL DEFAULT 0,
    cost_post_4yr REAL DEFAULT 0,
    cost_post_5yr REAL DEFAULT 0,
    cost_post_10yr REAL DEFAULT 0,
    cost_total REAL DEFAULT 0,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
)
""")

conn.commit()

# === 3. litigation_list.xlsx → projects ===
print("=== Step 3: litigation_list.xlsx → projects 테이블 ===")
wb_lit = openpyxl.load_workbook(
    os.path.join(RAW_DIR, 'litigation_list.xlsx'), data_only=True, read_only=True
)
ws_lit = wb_lit[wb_lit.sheetnames[0]]

def parse_units(val):
    """세대수 파싱"""
    if val is None:
        return None
    try:
        return int(val)
    except (ValueError, TypeError):
        return None

def make_project_id(no_val):
    """No → P001 형식"""
    try:
        return f"P{int(no_val):03d}"
    except:
        return None

proj_count = 0
for row in ws_lit.iter_rows(min_row=2, values_only=True):
    if row[0] is None:
        continue
    
    pid = make_project_id(row[0])
    if not pid:
        continue
    
    cur.execute("""
        INSERT INTO projects (project_id, court_name, case_no, project_name, 
                              region, constructor, total_units,
                              claim_amount, appraisal_amount, judgment_amount,
                              liability_ratio, trial_duration)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        pid,
        str(row[1] or '').strip(),
        str(row[2] or '').strip(),
        str(row[3] or '').strip(),
        str(row[4] or '').strip(),
        str(row[5] or '').strip(),
        parse_units(row[6]),
        str(row[7] or '').strip(),
        str(row[8] or '').strip(),
        str(row[9] or '').strip(),
        float(row[10]) if row[10] is not None else None,
        str(row[11] or '').strip()
    ))
    proj_count += 1

conn.commit()
wb_lit.close()
print(f"  적재 완료: {proj_count}건\n")

# === 4. 하자보수DB.xlsx → defect_items ===
print("=== Step 4: 하자보수DB.xlsx → defect_items 테이블 ===")
wb_defect = openpyxl.load_workbook(
    os.path.join(RAW_DIR, '하자보수DB.xlsx'), data_only=True, read_only=True
)
ws_defect = wb_defect[wb_defect.sheetnames[0]]

def extract_pid_from_code(code_name):
    """'P001_2013가합6976_프라이어팰리스아파트' → 'P001'"""
    if not code_name:
        return None
    m = re.match(r'(P\d+)', str(code_name))
    return m.group(1) if m else None

def safe_float(val):
    if val is None:
        return 0.0
    try:
        return float(val)
    except (ValueError, TypeError):
        return 0.0

batch = []
defect_count = 0

for row in ws_defect.iter_rows(min_row=2, values_only=True):
    if row[0] is None:
        continue
    
    code_name = str(row[0]).strip()
    pid = extract_pid_from_code(code_name)
    
    batch.append((
        code_name,
        pid,
        int(row[1]) if row[1] is not None and str(row[1]).isdigit() else None,
        str(row[2] or '').strip() or None,
        str(row[3] or '').strip() or None,
        str(row[4] or '').strip() or None,
        str(row[5] or '').strip() or None,
        str(row[6] or '').strip() or None,
        str(row[7] or '').strip() or None,
        str(row[8] or '').strip() or None,
        safe_float(row[9]),   # 미시공
        safe_float(row[10]),  # 변경시공
        safe_float(row[11]),  # 설계상
        safe_float(row[12]),  # 1년
        safe_float(row[13]),  # 2년
        safe_float(row[14]),  # 3년
        safe_float(row[15]),  # 4년
        safe_float(row[16]),  # 5년
        safe_float(row[17]),  # 10년
        safe_float(row[18]),  # 합계
    ))
    defect_count += 1
    
    # 5000건씩 배치 커밋
    if len(batch) >= 5000:
        cur.executemany("""
            INSERT INTO defect_items (
                project_code_name, project_id, item_no,
                construction_class, work_type_major,
                defect_cause, defect_result,
                space_category, space_info, part_info,
                cost_pre_uninst, cost_pre_change, cost_pre_design,
                cost_post_1yr, cost_post_2yr, cost_post_3yr,
                cost_post_4yr, cost_post_5yr, cost_post_10yr,
                cost_total
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, batch)
        conn.commit()
        print(f"  ... {defect_count:,}건 적재 중")
        batch = []

# 잔여 배치
if batch:
    cur.executemany("""
        INSERT INTO defect_items (
            project_code_name, project_id, item_no,
            construction_class, work_type_major,
            defect_cause, defect_result,
            space_category, space_info, part_info,
            cost_pre_uninst, cost_pre_change, cost_pre_design,
            cost_post_1yr, cost_post_2yr, cost_post_3yr,
            cost_post_4yr, cost_post_5yr, cost_post_10yr,
            cost_total
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, batch)
    conn.commit()

wb_defect.close()
print(f"  적재 완료: {defect_count:,}건\n")

# === 5. 인덱스 생성 ===
print("=== Step 5: 인덱스 생성 ===")
cur.execute("CREATE INDEX idx_defect_project ON defect_items(project_id)")
cur.execute("CREATE INDEX idx_defect_cause ON defect_items(defect_cause)")
cur.execute("CREATE INDEX idx_defect_result ON defect_items(defect_result)")
cur.execute("CREATE INDEX idx_defect_space ON defect_items(space_category)")
cur.execute("CREATE INDEX idx_defect_work ON defect_items(work_type_major)")
conn.commit()
print("  5개 인덱스 생성 완료\n")

# === 6. 검증 쿼리 ===
print("=== Step 6: 검증 ===")
cur.execute("SELECT COUNT(*) FROM projects")
print(f"  projects: {cur.fetchone()[0]}건")

cur.execute("SELECT COUNT(*) FROM defect_items")
print(f"  defect_items: {cur.fetchone()[0]:,}건")

cur.execute("SELECT COUNT(DISTINCT project_id) FROM defect_items")
print(f"  distinct project_id in defects: {cur.fetchone()[0]}건")

cur.execute("""
    SELECT p.project_id, p.project_name, p.judgment_amount, p.liability_ratio, COUNT(d.id) as defect_count
    FROM projects p
    LEFT JOIN defect_items d ON p.project_id = d.project_id
    GROUP BY p.project_id
    ORDER BY defect_count DESC
    LIMIT 5
""")
print(f"\n  Top 5 프로젝트 (하자 건수 순):")
for row in cur.fetchall():
    print(f"    {row[0]} | {row[1][:20]} | 판결금={row[2]} | 책임제한={row[3]} | 하자={row[4]}건")

cur.execute("""
    SELECT defect_cause, COUNT(*) as cnt, ROUND(SUM(cost_total),0) as total
    FROM defect_items
    GROUP BY defect_cause
    ORDER BY cnt DESC
    LIMIT 8
""")
print(f"\n  하자 원인별 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]:,}건 | 총 {row[2]:,.0f}원")

cur.execute("""
    SELECT defect_result, COUNT(*) as cnt
    FROM defect_items
    GROUP BY defect_result
    ORDER BY cnt DESC
    LIMIT 8
""")
print(f"\n  하자 결과별 분포:")
for row in cur.fetchall():
    print(f"    {row[0]}: {row[1]:,}건")

conn.close()
print(f"\n=== DB 생성 완료: {DB_PATH} ({os.path.getsize(DB_PATH):,} bytes) ===")
