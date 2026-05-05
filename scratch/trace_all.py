import json, os, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

lc = defaultdict(lambda: Counter())
ls = defaultdict(lambda: Counter())
wm = defaultdict(lambda: Counter())
dt = defaultdict(lambda: Counter())
bt = defaultdict(lambda: Counter())

for i in range(1, 107):
    with open(os.path.join(BASE, f"P{i:03d}_judgment.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    for d in data.get("defect_items", []):
        raw_lc = d.get("location_category_raw", d.get("location_category",""))
        norm_lc = d.get("location_category","")
        lc[norm_lc][raw_lc] += 1

        raw_ls = d.get("location_sub_raw", d.get("location_sub",""))
        norm_ls = d.get("location_sub","")
        ls[norm_ls][raw_ls] += 1

        raw_wm = d.get("work_type_major_raw", d.get("work_type_major",""))
        norm_wm = d.get("work_type_major","")
        wm[norm_wm][raw_wm] += 1

        raw_dt = d.get("defect_type_raw", d.get("defect_type",""))
        norm_dt = d.get("defect_type","")
        if raw_dt or norm_dt:
            dt[norm_dt][raw_dt] += 1

    for b in data.get("warranty_bonds", []):
        raw_bt = b.get("bond_type_raw", b.get("bond_type",""))
        norm_bt = b.get("bond_type","")
        bt[norm_bt][raw_bt] += 1

def show(title, mapping):
    sep = "=" * 70
    print(f"\n{sep}")
    print(f"  {title}")
    print(sep)
    for n in sorted(mapping):
        total = sum(mapping[n].values())
        print(f"\n  [{n}] total={total}")
        for r, c in mapping[n].most_common():
            tag = "" if r == n else " << CHANGED"
            print(f"    {r:55s} {c:4d}{tag}")

show("1. location_category (17->3)", lc)
show("2. location_sub (257->17)", ls)
show("3. work_type_major (48->11)", wm)
show("4. defect_type (41->13)", dt)
show("5. bond_type (38->2)", bt)
