"""
사용자 제공 5건 JSON을 파싱하여 개별 파일로 저장하는 스크립트.
stdin에서 전체 텍스트를 읽어 JSON 객체 5개를 분리합니다.
"""
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')

STRUCTURED = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured'
os.makedirs(STRUCTURED, exist_ok=True)

def clean_cite(obj):
    if isinstance(obj, dict):
        return {k: clean_cite(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [clean_cite(v) for v in obj]
    elif isinstance(obj, str):
        return re.sub(r'\[cite:\s*\d+\]', '', obj).strip()
    return obj

# Read from file
input_file = sys.argv[1] if len(sys.argv) > 1 else None
if not input_file:
    print("Usage: python split_and_save.py <input_file>")
    sys.exit(1)

with open(input_file, 'r', encoding='utf-8') as f:
    text = f.read()

# Split JSON objects by finding top-level braces
# Strategy: find balanced { } blocks
objects = []
depth = 0
start = None
for i, ch in enumerate(text):
    if ch == '{':
        if depth == 0:
            start = i
        depth += 1
    elif ch == '}':
        depth -= 1
        if depth == 0 and start is not None:
            objects.append(text[start:i+1])
            start = None

print(f"Found {len(objects)} JSON objects")

# project_id correction map
pid_map = {
    "260501": "P001",
    "P001": "P002",  # 두번째 P001은 실제 P002 (월배힐스테이트)
}

# Track if P001 already used
p001_used = False

for idx, obj_text in enumerate(objects):
    try:
        data = json.loads(obj_text)
    except json.JSONDecodeError as e:
        print(f"  Object {idx+1}: JSON parse error: {e}")
        continue
    
    data = clean_cite(data)
    
    orig_pid = data.get('project', {}).get('project_id', f'UNKNOWN_{idx}')
    
    # Smart P001 remapping
    if orig_pid == "260501":
        new_pid = "P001"
    elif orig_pid == "P001" and not p001_used:
        # This is actually P002 (월배힐스테이트, case 2013가합512846)
        new_pid = "P002"
    else:
        new_pid = orig_pid
    
    if new_pid == "P001":
        p001_used = True
    
    data['project']['project_id'] = new_pid
    
    out_path = os.path.join(STRUCTURED, f'{new_pid}_judgment.json')
    with open(out_path, 'w', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, indent=2)
    
    pname = data['project'].get('project_name', '')
    n_d = len(data.get('defect_items', []))
    n_p = len(data.get('parties', []))
    n_b = len(data.get('warranty_bonds', []))
    n_l = len(data.get('liability_aggregation', []))
    print(f"  {idx+1}. {orig_pid} → {new_pid} | {pname} | P={n_p} D={n_d} B={n_b} L={n_l}")

print(f"\nSaved to {STRUCTURED}")
