"""5건의 판결문 JSON을 개별 파일로 저장하는 래퍼 스크립트"""
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')

STRUCTURED = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured'
SCRATCH = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\scratch'
os.makedirs(STRUCTURED, exist_ok=True)

def clean_cite(obj):
    if isinstance(obj, dict):
        return {k: clean_cite(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [clean_cite(v) for v in obj]
    elif isinstance(obj, str):
        return re.sub(r'\[cite:\s*\d+\]', '', obj).strip()
    return obj

# 사용자가 제공한 5개 JSON의 project_id 매핑
# 원본 → 보정
pid_map = {
    "260501": "P001",  # 프라이어팰리스 (사건번호 2013가합6976)
    "P001": "P002",    # 월배힐스테이트 (사건번호 2013가합512846)  
}

# scratch/raw_judgments/ 디렉토리에서 로드
raw_dir = os.path.join(SCRATCH, 'raw_judgments')
os.makedirs(raw_dir, exist_ok=True)

# 이미 raw_judgments에 저장된 파일이 있으면 처리
for f in sorted(os.listdir(raw_dir)):
    if not f.endswith('.json'):
        continue
    fpath = os.path.join(raw_dir, f)
    with open(fpath, 'r', encoding='utf-8') as fp:
        data = json.load(fp)
    
    data = clean_cite(data)
    
    # project_id 보정
    orig_pid = data['project']['project_id']
    new_pid = pid_map.get(orig_pid, orig_pid)
    data['project']['project_id'] = new_pid
    
    out_path = os.path.join(STRUCTURED, f'{new_pid}_judgment.json')
    with open(out_path, 'w', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, indent=2)
    
    n_d = len(data.get('defect_items', []))
    n_p = len(data.get('parties', []))
    print(f"  {orig_pid} → {new_pid} | {data['project'].get('project_name','')} | defects={n_d}, parties={n_p}")

print("\nDone!")
