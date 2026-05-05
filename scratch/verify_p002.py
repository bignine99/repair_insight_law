import sys,json
sys.stdout.reconfigure(encoding='utf-8')
data=json.load(open(r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured\P002_defects.json',encoding='utf-8'))
print(f"P002: {data['total_defect_items']}건")
for d in data['defect_items'][:3]:
    print(f"  {d['defect_id']} | {d['work_type_major']} | {d['defect_description'][:40]}")
    for cr in d['cost_records']:
        print(f"    -> {cr['warranty_year']}: {cr['repair_cost_raw']:,.0f}원")
