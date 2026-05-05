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
    
    # Remove the nav button div: <div class="mt-6 md:mt-0 flex gap-N items-center">...<a>...</a>...</div>
    pattern = r'\s*<div class="mt-6 md:mt-0 flex gap-\d+ items-center">\s*(?:<a[^>]*>[^<]*</a>\s*)+</div>'
    new_content = re.sub(pattern, '', content)
    
    if new_content != content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'[OK] Removed nav buttons: {fname}')
    else:
        print(f'[SKIP] No match found: {fname}')

print('\nDone!')
