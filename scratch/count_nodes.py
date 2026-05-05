"""
전체 차원별 고유 노드 수 집계
- 모든 정규화된 필드의 고유값 카운트
- 조직(parties) 정보 포함
"""
import json, os, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# 수집기
dims = {
    "item_type": Counter(),
    "work_class": Counter(),
    "work_type_standard": Counter(),
    "work_type_major": Counter(),
    "location_category": Counter(),
    "location_space": Counter(),
    "warranty_year": Counter(),
    "judgment_result": Counter(),
    "defect_type": Counter(),
    "bond_type": Counter(),
    "bond_year": Counter(),
    "bond_issuer": Counter(),
    # 조직 관련
    "party_role": Counter(),
    "party_name": Counter(),
    "law_firm": Counter(),
    "liability_ratio": Counter(),
    # 프로젝트 관련
    "court_name": Counter(),
    "extraction_confidence": Counter(),
}

total_projects = 0
total_defects = 0
total_parties = 0
total_bonds = 0

for i in range(1, 107):
    fpath = os.path.join(BASE, f"P{i:03d}_judgment.json")
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    total_projects += 1
    
    # parties
    for p in data.get("parties", []):
        total_parties += 1
        dims["party_role"][p.get("party_role", "N/A")] += 1
        dims["party_name"][p.get("party_name", "N/A")] += 1
        lf = p.get("law_firm", "")
        if lf:
            dims["law_firm"][lf] += 1
        lr = p.get("liability_ratio")
        if lr is not None:
            dims["liability_ratio"][str(lr)] += 1
    
    # defect_items
    for d in data.get("defect_items", []):
        total_defects += 1
        for key in ["item_type", "work_class", "work_type_standard", "work_type_major",
                     "location_category", "location_space", "warranty_year",
                     "judgment_result", "defect_type"]:
            val = d.get(key)
            if val is not None:
                dims[key][val] += 1
    
    # warranty_bonds
    for b in data.get("warranty_bonds", []):
        total_bonds += 1
        dims["bond_type"][b.get("bond_type", "N/A")] += 1
        by = b.get("bond_year")
        if by is not None:
            dims["bond_year"][str(by)] += 1
        dims["bond_issuer"][b.get("issuer", "N/A")] += 1
    
    # court
    cn = data.get("project", {}).get("court_name", "")
    if cn:
        dims["court_name"][cn] += 1
    ec = data.get("metadata", {}).get("extraction_confidence", "")
    if ec:
        dims["extraction_confidence"][ec] += 1

# 출력
print(f"{'='*70}")
print(f"  전체 Knowledge Graph 노드 인벤토리")
print(f"  프로젝트: {total_projects} | 당사자: {total_parties} | 하자항목: {total_defects} | 보증: {total_bonds}")
print(f"{'='*70}")

total_nodes = 0
for dim_name, counter in dims.items():
    n = len(counter)
    total_nodes += n
    total_records = sum(counter.values())
    print(f"\n  [{dim_name}] 고유값: {n}개, 총 {total_records}건")
    for val, cnt in counter.most_common(30):
        print(f"    {str(val):45s} {cnt:5d}")
    if n > 30:
        print(f"    ... 외 {n-30}개")

print(f"\n{'='*70}")
print(f"  총 차원 수: {len(dims)}개")
print(f"  총 고유 노드 수: {total_nodes}개")
print(f"{'='*70}")
