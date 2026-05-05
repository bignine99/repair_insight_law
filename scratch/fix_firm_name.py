"""
법무법인명 정규화 수정: "(담당변호사" 잘림 문제 해결
"""
import json, os, sys, re
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

def extract_firm_name_v2(law_firm_str):
    if not law_firm_str:
        return None
    s = law_firm_str.strip()
    
    # "법무법인(유한) XXX(담당변호사 YYY)" → XXX
    m = re.match(r'법무법인\s*(?:\(유한\)\s*)?(\S+?)(?:\(|（|$)', s)
    if m:
        name = m.group(1).rstrip(',')
        return name
    
    # "변호사 XXX" → 개인변호사
    if s.startswith("변호사"):
        return "개인변호사"
    
    # "법률사무소 XXX"
    m3 = re.match(r'법률사무소\s+(\S+)', s)
    if m3:
        return m3.group(1)
    
    return None

stats = Counter()
for i in range(1, 107):
    fpath = os.path.join(BASE, f"P{i:03d}_judgment.json")
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    changed = False
    for p in data.get("parties", []):
        lf = p.get("law_firm", "")
        if lf:
            fn = extract_firm_name_v2(lf)
            if fn and fn != p.get("firm_name"):
                p["firm_name"] = fn
                changed = True
            stats[fn or "미분류"] += 1
    
    if changed:
        with open(fpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

print(f"--- firm_name ({len(stats)}개) ---")
for val, cnt in stats.most_common():
    print(f"  {val:25s} {cnt:5d}")
