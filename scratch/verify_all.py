import os, json

d = "c:/Users/cho/Desktop/Temp/05_1_code/260501_Construction_Defect_Litigation/structured_v2"
files = sorted([f for f in os.listdir(d) if f.endswith(".json")])
print(f"Total files: {len(files)}")

stats = {}
total = 0

for f in files:
    with open(os.path.join(d, f), encoding="utf-8") as fh:
        data = json.load(fh)
    pid = data["project"]["project_id"]
    pname = data["project"]["project_name"]
    conf = data["metadata"]["extraction_confidence"]
    stats[conf] = stats.get(conf, 0) + 1
    la = data.get("liability_aggregation", [])
    amt = sum(e.get("final_liability_amount") or 0 for e in la)
    total += amt
    if pid >= "P055":
        print(f"  {pid}: {pname} [{conf}] -> {amt:,.0f} won")

print(f"\nConfidence distribution: {stats}")
print(f"Grand total liability (63 cases): {total:,.0f} won ({total/1e8:,.1f} billion KRW)")
