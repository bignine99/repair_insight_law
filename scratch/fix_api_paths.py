import re, os

BASE = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\public'

files = [
    'case_comparator.html',
    'litigation_map.html',
    'verdict_predictor.html',
    'system_status.html',
    'report_generator.html',
    'legal_timeline.html',
]

for fname in files:
    path = os.path.join(BASE, fname)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Replace fetch('/api/ with fetch('/repair-law/api/
    # But avoid double-replacing if already done
    content = content.replace("fetch('/api/", "fetch('/repair-law/api/")
    
    # Replace fetch('/geocoded_projects.json' with '/repair-law/geocoded_projects.json'
    # But avoid double-replacing
    content = content.replace("fetch('/geocoded_projects.json'", "fetch('/repair-law/geocoded_projects.json'")
    
    # Avoid double prefix
    content = content.replace("/repair-law/repair-law/", "/repair-law/")
    
    if content != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'[OK] Fixed API paths: {fname}')
    else:
        print(f'[SKIP] No changes: {fname}')

print('\nDone!')
