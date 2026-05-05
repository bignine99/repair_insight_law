"""기타(4건) + 피고_기타(7건) → 피고_제조납품사 통합"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

count = 0
for i in range(1, 107):
    fpath = os.path.join(BASE, f"P{i:03d}_judgment.json")
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    changed = False
    for p in data.get("parties", []):
        role = p.get("party_role", "")
        if role in ("기타", "피고_기타"):
            if "party_role_raw" not in p:
                p["party_role_raw"] = role
            p["party_role"] = "피고_제조납품사"
            changed = True
            count += 1
            print(f"  P{i:03d}: {p.get('party_name','')} | {role} → 피고_제조납품사")
    if changed:
        with open(fpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

print(f"\n통합 완료: {count}건")
