# -*- coding: utf-8 -*-
import json, os, glob

files = sorted(glob.glob(r'structured_v2\P*_judgment.json'))
out = open(r'scratch\kg_analysis_result.txt', 'w', encoding='utf-8')

def p(s):
    out.write(s + '\n')

p(f'Total files: {len(files)}')
p('')

all_party_roles = set()
all_defect_types = set()
all_judgment_results = set()
all_work_type_majors = set()
all_warranty_years = set()
all_location_subs = set()
all_location_cats = set()
all_names = []

total_parties = 0
total_defects = 0
total_bonds = 0
total_agg = 0
multi_party_cases = 0
has_joint_liability = 0

# Check for None values
none_warranty = 0
none_location_sub = 0

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        d = json.load(fp)
    
    parties = d.get('parties', [])
    total_parties += len(parties)
    if len(parties) > 3:
        multi_party_cases += 1
    
    for pp in parties:
        all_party_roles.add(pp.get('party_role', ''))
        all_names.append(pp.get('party_name', ''))
    
    defects = d.get('defect_items', [])
    total_defects += len(defects)
    for item in defects:
        all_defect_types.add(item.get('defect_type', ''))
        all_judgment_results.add(item.get('judgment_result', ''))
        all_work_type_majors.add(item.get('work_type_major', ''))
        wy = item.get('warranty_year', None)
        if wy is None:
            none_warranty += 1
        else:
            all_warranty_years.add(wy)
        ls = item.get('location_sub', None)
        if ls is None:
            none_location_sub += 1
        else:
            all_location_subs.add(ls)
        all_location_cats.add(item.get('location_category', ''))
    
    total_bonds += len(d.get('warranty_bonds', []))
    agg = d.get('liability_aggregation', [])
    total_agg += len(agg)
    if any(a.get('joint_liability_amount') for a in agg):
        has_joint_liability += 1

p(f'Party roles ({len(all_party_roles)}): {sorted(all_party_roles)}')
p(f'Defect types ({len(all_defect_types)}): {sorted(all_defect_types)}')
p(f'Judgment results ({len(all_judgment_results)}): {sorted(all_judgment_results)}')
p(f'Work type majors ({len(all_work_type_majors)}): {sorted(all_work_type_majors)}')
p(f'Warranty years ({len(all_warranty_years)}): {sorted(all_warranty_years)}')
p(f'Location subs ({len(all_location_subs)}): {sorted(all_location_subs)}')
p(f'Location cats ({len(all_location_cats)}): {sorted(all_location_cats)}')
p('')
p(f'Avg parties/case: {total_parties/len(files):.1f}')
p(f'Avg defects/case: {total_defects/len(files):.1f}')
p(f'Avg bonds/case: {total_bonds/len(files):.1f}')
p(f'Multi-party (>3): {multi_party_cases}/{len(files)}')
p(f'Has joint liability: {has_joint_liability}/{len(files)}')
p(f'None warranty_year: {none_warranty}')
p(f'None location_sub: {none_location_sub}')

# Check for inconsistent party names
from collections import Counter
name_counts = Counter(all_names)
p('')
p('=== Repeated party names (top 20) ===')
for name, cnt in name_counts.most_common(20):
    p(f'  {cnt}x: {name}')

# Check liability_ratio variations
p('')
p('=== Liability ratios across cases ===')
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        d = json.load(fp)
    pid = d['project']['project_id']
    ratios = [(pp['party_name'][:15], pp.get('liability_ratio')) for pp in d.get('parties',[]) if pp.get('liability_ratio')]
    p(f'  {pid}: {ratios}')

# Check for relationship complexity
p('')
p('=== Cross-case entity relationships ===')
entity_cases = {}
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        d = json.load(fp)
    pid = d['project']['project_id']
    for pp in d.get('parties', []):
        name = pp['party_name']
        if name not in entity_cases:
            entity_cases[name] = []
        entity_cases[name].append(pid)

for name, cases in sorted(entity_cases.items(), key=lambda x: -len(x[1])):
    if len(cases) > 1:
        p(f'  {name}: {cases}')

out.close()
print('Done. See scratch/kg_analysis_result.txt')
