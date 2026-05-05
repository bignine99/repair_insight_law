import json, os, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

it = Counter()
pr = Counter()
it_ex = {}
pr_ex = {}

for i in range(1, 107):
    with open(os.path.join(BASE, f"P{i:03d}_judgment.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    for d in data.get("defect_items", []):
        v = d.get("item_type", "")
        if v:
            it[v] += 1
            if v not in it_ex:
                it_ex[v] = []
            if len(it_ex[v]) < 5:
                did = d.get("defect_id", "")[:50]
                wm = d.get("work_type_major", "")
                jr = d.get("judgment_result", "")
                it_ex[v].append(f"P{i:03d} | {did} | {wm} | {jr}")
    for p in data.get("parties", []):
        v = p.get("party_role", "")
        if v:
            pr[v] += 1
            if v not in pr_ex:
                pr_ex[v] = []
            if len(pr_ex[v]) < 5:
                pn = p.get("party_name", "")[:35]
                cg = p.get("contractor_group", p.get("guarantor_group", p.get("developer_type", "")))
                lr = p.get("liability_ratio", "")
                pr_ex[v].append(f"P{i:03d} | {pn} | grp={cg} | ratio={lr}")

print("=== item_type (3개 노드) ===")
total_it = sum(it.values())
for val, cnt in it.most_common():
    pct = cnt / total_it * 100
    print(f"\n  [{val}] {cnt}건 ({pct:.1f}%)")
    for ex in it_ex.get(val, []):
        print(f"    예: {ex}")

print()
print("=== party_role (7개 노드) ===")
total_pr = sum(pr.values())
for val, cnt in pr.most_common():
    pct = cnt / total_pr * 100
    print(f"\n  [{val}] {cnt}건 ({pct:.1f}%)")
    for ex in pr_ex.get(val, []):
        print(f"    예: {ex}")
