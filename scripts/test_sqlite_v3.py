"""
Stage 3.3.1 SQLite v3 적재 검증 테스트
- construction_defect_v3.db의 스키마 및 데이터 정합성 검증
- v3.0 신규 필드(item_type, work_class 등) 존재 확인
"""
import sqlite3, os, sys
sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\database\construction_defect_v3.db'

def test_db_exists():
    assert os.path.exists(DB_PATH), f"DB 파일 없음: {DB_PATH}"

def test_table_count():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")
    tables = [r[0] for r in cur.fetchall()]
    conn.close()
    expected = ['defect_items', 'liability_aggregation', 'parties', 'projects', 'warranty_bonds']
    assert tables == expected, f"테이블 불일치: {tables} != {expected}"

def test_projects_count():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM projects")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 106, f"projects 건수 불일치: {count} != 106"

def test_parties_count():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM parties")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 434, f"parties 건수 불일치: {count} != 434"

def test_defect_items_count():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM defect_items")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 824, f"defect_items 건수 불일치: {count} != 824"

def test_warranty_bonds_count():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM warranty_bonds")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 440, f"warranty_bonds 건수 불일치: {count} != 440"

def test_liability_agg_count():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM liability_aggregation")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 222, f"liability_aggregation 건수 불일치: {count} != 222"

def test_v3_defect_fields():
    """v3.0 신규 필드가 defect_items에 존재하는지 확인"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(defect_items)")
    columns = {r[1] for r in cur.fetchall()}
    conn.close()
    required = {'item_type', 'work_class', 'work_class_code',
                'work_type_standard', 'work_type_standard_code', 'location_space'}
    missing = required - columns
    assert not missing, f"defect_items 누락 컬럼: {missing}"

def test_v3_party_fields():
    """v3.0 신규 필드가 parties에 존재하는지 확인"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(parties)")
    columns = {r[1] for r in cur.fetchall()}
    conn.close()
    required = {'contractor_group', 'developer_type', 'guarantor_group', 'firm_name'}
    missing = required - columns
    assert not missing, f"parties 누락 컬럼: {missing}"

def test_p001_defects():
    """P001 하자항목 수 일치"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM defect_items WHERE project_id='P001'")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 17, f"P001 defect_items: {count} != 17"

def test_p001_parties():
    """P001 당사자 수 일치"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM parties WHERE project_id='P001'")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 6, f"P001 parties: {count} != 6"

# --- 실행 ---
if __name__ == '__main__':
    tests = [
        test_db_exists, test_table_count,
        test_projects_count, test_parties_count,
        test_defect_items_count, test_warranty_bonds_count,
        test_liability_agg_count,
        test_v3_defect_fields, test_v3_party_fields,
        test_p001_defects, test_p001_parties
    ]
    passed = 0
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ✅ {t.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"  ❌ {t.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  ❌ {t.__name__}: {type(e).__name__}: {e}")
            failed += 1
    print(f"\n결과: {passed} passed, {failed} failed / {len(tests)} total")
