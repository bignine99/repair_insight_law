import sqlite3, sys, json, os, glob
sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = r'database\construction_defect.db'
STRUCTURED = r'structured'

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

print("=" * 90)
print("  45번~52번 프로젝트 (P045~P052) 적재 현황 종합 검증")
print("=" * 90)

# 1. DB에서 P045~P052 조회
print("\n[1] DB 테이블별 적재 현황")
print("-" * 90)
print(f"{'번호':>4} {'PID':>5} {'사건번호':>18} {'프로젝트명':<28} {'당사자':>4} {'하자':>4} {'보증':>4} {'책임':>4}")
print("-" * 90)

for i in range(45, 53):
    pid = f'P0{i}'
    proj = c.execute("SELECT case_no, project_name FROM judgment_projects WHERE project_id=?", (pid,)).fetchone()
    if proj:
        parties = c.execute("SELECT COUNT(*) FROM parties WHERE project_id=?", (pid,)).fetchone()[0]
        defects = c.execute("SELECT COUNT(*) FROM judgment_defects WHERE project_id=?", (pid,)).fetchone()[0]
        bonds = c.execute("SELECT COUNT(*) FROM warranty_bonds WHERE project_id=?", (pid,)).fetchone()[0]
        liab = c.execute("SELECT COUNT(*) FROM liability_aggregation WHERE project_id=?", (pid,)).fetchone()[0]
        name_short = proj[1][:26] if len(proj[1]) > 26 else proj[1]
        print(f"{i:>4} {pid:>5} {proj[0]:>18} {name_short:<28} {parties:>4} {defects:>4} {bonds:>4} {liab:>4}")
    else:
        print(f"{i:>4} {pid:>5} {'*** DB 누락! ***':>18}")

# 2. JSON 파일 존재 확인
print(f"\n[2] JSON 파일 존재 확인")
print("-" * 90)
for i in range(45, 53):
    pid = f'P0{i}'
    jf = os.path.join(STRUCTURED, f'{pid}_judgment.json')
    if os.path.exists(jf):
        d = json.load(open(jf, encoding='utf-8'))
        p = d['project']
        print(f"  ✅ {pid}: {p['project_name']} ({p['case_no']}) — {len(d['defect_items'])}하자, {len(d['parties'])}당사자")
    else:
        print(f"  ❌ {pid}: JSON 파일 없음!")

# 3. DB vs JSON 교차 검증
print(f"\n[3] DB ↔ JSON 교차 검증 (정합성)")
print("-" * 90)
mismatch = 0
for i in range(45, 53):
    pid = f'P0{i}'
    jf = os.path.join(STRUCTURED, f'{pid}_judgment.json')
    if not os.path.exists(jf):
        print(f"  ⚠️  {pid}: JSON 없음 → 스킵")
        continue
    d = json.load(open(jf, encoding='utf-8'))
    jp = d['project']
    
    db_proj = c.execute("SELECT case_no, project_name FROM judgment_projects WHERE project_id=?", (pid,)).fetchone()
    db_defects = c.execute("SELECT COUNT(*) FROM judgment_defects WHERE project_id=?", (pid,)).fetchone()[0]
    db_parties = c.execute("SELECT COUNT(*) FROM parties WHERE project_id=?", (pid,)).fetchone()[0]
    db_bonds = c.execute("SELECT COUNT(*) FROM warranty_bonds WHERE project_id=?", (pid,)).fetchone()[0]
    db_liab = c.execute("SELECT COUNT(*) FROM liability_aggregation WHERE project_id=?", (pid,)).fetchone()[0]
    
    json_defects = len(d['defect_items'])
    json_parties = len(d['parties'])
    json_bonds = len(d['warranty_bonds'])
    json_liab = len(d['liability_aggregation'])
    
    checks = []
    if db_proj[0] != jp['case_no']: checks.append(f"case_no 불일치: DB={db_proj[0]} vs JSON={jp['case_no']}")
    if db_defects != json_defects: checks.append(f"하자 불일치: DB={db_defects} vs JSON={json_defects}")
    if db_parties != json_parties: checks.append(f"당사자 불일치: DB={db_parties} vs JSON={json_parties}")
    if db_bonds != json_bonds: checks.append(f"보증 불일치: DB={db_bonds} vs JSON={json_bonds}")
    if db_liab != json_liab: checks.append(f"책임 불일치: DB={db_liab} vs JSON={json_liab}")
    
    if checks:
        print(f"  ❌ {pid} ({jp['project_name']}): {'; '.join(checks)}")
        mismatch += 1
    else:
        print(f"  ✅ {pid} ({jp['project_name'][:20]}): 모든 항목 정합 확인")

# 4. 사건번호 중복 검사
print(f"\n[4] 사건번호(case_no) 중복 검사")
print("-" * 90)
dupes = c.execute("""
    SELECT case_no, GROUP_CONCAT(project_id), COUNT(*) 
    FROM judgment_projects 
    WHERE project_id BETWEEN 'P045' AND 'P052'
    GROUP BY case_no 
    HAVING COUNT(*) > 1
""").fetchall()
if dupes:
    for d in dupes:
        print(f"  ⚠️  중복: {d[0]} → {d[1]}")
else:
    print("  ✅ 중복 없음")

# 5. 요약
print(f"\n[5] 종합 요약")
print("-" * 90)
total_d = c.execute("SELECT COUNT(*) FROM judgment_defects WHERE project_id BETWEEN 'P045' AND 'P052'").fetchone()[0]
total_p = c.execute("SELECT COUNT(*) FROM parties WHERE project_id BETWEEN 'P045' AND 'P052'").fetchone()[0]
total_b = c.execute("SELECT COUNT(*) FROM warranty_bonds WHERE project_id BETWEEN 'P045' AND 'P052'").fetchone()[0]
total_l = c.execute("SELECT COUNT(*) FROM liability_aggregation WHERE project_id BETWEEN 'P045' AND 'P052'").fetchone()[0]
print(f"  P045~P052 합계: 프로젝트 8건, 하자 {total_d}건, 당사자 {total_p}건, 보증 {total_b}건, 책임 {total_l}건")
print(f"  정합성 이슈: {mismatch}건")

# 전체 DB
total_all = c.execute("SELECT COUNT(*) FROM judgment_projects").fetchone()[0]
print(f"\n  전체 DB: {total_all}개 프로젝트 적재 완료")

conn.close()
print("\n" + "=" * 90)
