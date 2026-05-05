import json

data = json.load(open('public/geocoded_projects.json', encoding='utf-8'))
p = data[0]
print("=== First project keys ===")
for k in sorted(p.keys()):
    print(f"  {k}: {repr(p[k])[:80]}")

# Check if any defect-related field exists
defect_fields = [k for k in p.keys() if 'defect' in k.lower() or '하자' in k or 'type' in k.lower()]
print(f"\nDefect-related fields: {defect_fields}")

# Check for defect_types or similar
print("\n=== Sample of defect-like fields across first 5 projects ===")
for i, proj in enumerate(data[:5]):
    pid = proj.get('project_id', f'#{i}')
    # Show any field that might contain defect types
    for k in proj:
        val = proj[k]
        if isinstance(val, (list, dict)):
            print(f"  {pid}.{k} = {repr(val)[:100]}")
        elif isinstance(val, str) and any(d in val for d in ['균열','누수','결로','시공불량','미시공']):
            print(f"  {pid}.{k} = {repr(val)[:100]}")
