"""structured_v2 전체 레코드 수 집계"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

d = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2'
files = sorted([f for f in os.listdir(d) if f.endswith('.json')])

total_defects = 0
total_parties = 0
total_bonds = 0
total_liab = 0
all_defect_fields = set()
all_party_fields = set()
all_bond_fields = set()

for f in files:
    with open(os.path.join(d, f), encoding='utf-8') as fp:
        data = json.load(fp)
    total_defects += len(data.get('defect_items', []))
    total_parties += len(data.get('parties', []))
    total_bonds += len(data.get('warranty_bonds', []))
    total_liab += len(data.get('liability_aggregation', []))
    for item in data.get('defect_items', []):
        all_defect_fields.update(item.keys())
    for item in data.get('parties', []):
        all_party_fields.update(item.keys())
    for item in data.get('warranty_bonds', []):
        all_bond_fields.update(item.keys())

print(f"=== structured_v2 집계 ===")
print(f"  파일 수: {len(files)}")
print(f"  당사자(parties): {total_parties}")
print(f"  하자항목(defect_items): {total_defects}")
print(f"  보증(warranty_bonds): {total_bonds}")
print(f"  책임집계(liability_agg): {total_liab}")
print(f"\n=== defect_items 필드 ({len(all_defect_fields)}개) ===")
for f in sorted(all_defect_fields):
    print(f"  {f}")
print(f"\n=== parties 필드 ({len(all_party_fields)}개) ===")
for f in sorted(all_party_fields):
    print(f"  {f}")
print(f"\n=== warranty_bonds 필드 ({len(all_bond_fields)}개) ===")
for f in sorted(all_bond_fields):
    print(f"  {f}")
