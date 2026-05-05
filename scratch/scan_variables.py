"""
P001~P106 JSON v3.0 변수 분포 전수 스캔
- 모든 카테고리컬 변수의 고유값과 빈도를 추출
- Knowledge Graph / Categorical Analysis용 정규화 대상 식별
"""
import json, os, sys
from collections import defaultdict, Counter

sys.stdout.reconfigure(encoding='utf-8')
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# 수집할 변수들
party_roles = Counter()
work_type_majors = Counter()
work_type_details = []  # 너무 다양 → 샘플만
warranty_years = Counter()
judgment_results = Counter()
defect_types = Counter()
court_names = Counter()
court_divisions = Counter()
bond_types = Counter()
bond_issuers = Counter()
liability_ratios = Counter()
confidence_levels = Counter()
location_categories = Counter()
location_subs = Counter()
primary_causes = Counter()

# 필드 존재율 추적
field_presence = defaultdict(int)
total_files = 0
total_defects = 0
total_parties = 0
total_bonds = 0

for i in range(1, 107):
    pid = f"P{i:03d}"
    fpath = os.path.join(BASE, f"{pid}_judgment.json")
    if not os.path.exists(fpath):
        continue
    
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    total_files += 1
    
    # project 필드
    proj = data.get("project", {})
    for k in proj:
        if proj[k] is not None:
            field_presence[f"project.{k}"] += 1
    
    cn = proj.get("court_name", "")
    if cn: court_names[cn] += 1
    cd = proj.get("court_division", "")
    if cd: court_divisions[cd] += 1
    
    # parties
    for p in data.get("parties", []):
        total_parties += 1
        role = p.get("party_role", "MISSING")
        party_roles[role] += 1
        
        lr = p.get("liability_ratio")
        if lr is not None:
            liability_ratios[str(lr)] += 1
        
        for k in p:
            if p[k] is not None:
                field_presence[f"parties.{k}"] += 1
    
    # defect_items
    for d in data.get("defect_items", []):
        total_defects += 1
        
        wm = d.get("work_type_major", "MISSING")
        work_type_majors[wm] += 1
        
        wd = d.get("work_type_detail", "")
        if wd: work_type_details.append(wd[:60])
        
        wy = d.get("warranty_year", "MISSING")
        warranty_years[wy] += 1
        
        jr = d.get("judgment_result", "MISSING")
        judgment_results[jr] += 1
        
        dt = d.get("defect_type", "MISSING")
        if dt: defect_types[dt] += 1
        
        lc = d.get("location_category", "MISSING")
        if lc: location_categories[lc] += 1
        
        ls = d.get("location_sub", "MISSING")
        if ls: location_subs[ls] += 1
        
        # cause_profile (v1/v2 스키마)
        cp = d.get("cause_profile", {})
        if isinstance(cp, dict):
            pc = cp.get("primary_cause", "")
            if pc: primary_causes[pc] += 1
        
        for k in d:
            if d[k] is not None:
                field_presence[f"defect_items.{k}"] += 1
    
    # warranty_bonds
    for b in data.get("warranty_bonds", []):
        total_bonds += 1
        bt = b.get("bond_type", "MISSING")
        bond_types[bt] += 1
        bi = b.get("issuer", "MISSING")
        bond_issuers[bi] += 1
    
    # metadata
    meta = data.get("metadata", {})
    ec = meta.get("extraction_confidence", "MISSING")
    confidence_levels[ec] += 1

# 출력
def print_counter(title, counter, limit=50):
    print(f"\n{'='*70}")
    print(f"  {title} (고유값: {len(counter)}개)")
    print(f"{'='*70}")
    for val, cnt in counter.most_common(limit):
        pct = cnt / sum(counter.values()) * 100
        bar = '█' * int(pct / 2)
        print(f"  {val:45s} {cnt:5d} ({pct:5.1f}%) {bar}")
    if len(counter) > limit:
        print(f"  ... 외 {len(counter)-limit}개")

print(f"총 파일: {total_files}, 총 당사자: {total_parties}, 총 하자항목: {total_defects}, 총 보증: {total_bonds}")

print_counter("1. party_role (당사자 역할)", party_roles)
print_counter("2. work_type_major (공종 대분류)", work_type_majors)
print_counter("3. warranty_year (하자담보기간)", warranty_years)
print_counter("4. judgment_result (판결결과)", judgment_results)
print_counter("5. defect_type (하자유형) - v1/v2만", defect_types)
print_counter("6. location_category (위치분류)", location_categories)
print_counter("7. location_sub (위치상세)", location_subs)
print_counter("8. primary_cause (주요원인) - v1/v2만", primary_causes)
print_counter("9. court_name (법원)", court_names)
print_counter("10. bond_type (보증유형)", bond_types)
print_counter("11. bond_issuer (보증사)", bond_issuers)
print_counter("12. liability_ratio (책임제한)", liability_ratios)
print_counter("13. extraction_confidence (추출신뢰도)", confidence_levels)

# 필드 존재율
print(f"\n{'='*70}")
print(f"  필드 존재율 (전체 파일 기준)")
print(f"{'='*70}")
for field in sorted(field_presence.keys()):
    cnt = field_presence[field]
    section = field.split('.')[0]
    if section == 'project':
        total = total_files
    elif section == 'parties':
        total = total_parties
    elif section == 'defect_items':
        total = total_defects
    else:
        total = total_files
    pct = cnt / total * 100 if total > 0 else 0
    marker = " ◀ LOW" if pct < 50 else ""
    print(f"  {field:45s} {cnt:5d}/{total:5d} ({pct:5.1f}%){marker}")
