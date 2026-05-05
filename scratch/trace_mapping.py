"""
location_category, bond_type 정규화 매핑 상세 추적
- 원본값(raw) → 정규화값 전수 출력
"""
import json, os, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

lc_mapping = defaultdict(list)  # normalized → [raw values]
bt_mapping = defaultdict(list)

for i in range(1, 107):
    fpath = os.path.join(BASE, f"P{i:03d}_judgment.json")
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    for d in data.get("defect_items", []):
        raw = d.get("location_category_raw", d.get("location_category", ""))
        norm = d.get("location_category", "")
        if raw and norm:
            lc_mapping[norm].append(raw)
    
    for b in data.get("warranty_bonds", []):
        raw = b.get("bond_type_raw", b.get("bond_type", ""))
        norm = b.get("bond_type", "")
        if raw and norm:
            bt_mapping[norm].append(raw)

print("=" * 80)
print("  location_category 정규화 매핑 상세")
print("=" * 80)
for norm_val in sorted(lc_mapping.keys()):
    raw_counts = Counter(lc_mapping[norm_val])
    total = sum(raw_counts.values())
    print(f"\n  [{norm_val}] (총 {total}건)")
    for raw, cnt in raw_counts.most_common():
        marker = "" if raw == norm_val else " ◀ 변환됨"
        print(f"    {raw:50s} → {cnt:3d}건{marker}")

print(f"\n{'=' * 80}")
print("  bond_type 정규화 매핑 상세")
print("=" * 80)
for norm_val in sorted(bt_mapping.keys()):
    raw_counts = Counter(bt_mapping[norm_val])
    total = sum(raw_counts.values())
    print(f"\n  [{norm_val}] (총 {total}건)")
    for raw, cnt in raw_counts.most_common():
        marker = "" if raw == norm_val else " ◀ 변환됨"
        print(f"    {raw:50s} → {cnt:3d}건{marker}")
