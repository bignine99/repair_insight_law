import json, os, glob

def analyze(folder):
    results = []
    for f in sorted(glob.glob(os.path.join(folder, 'P0*_judgment.json'))):
        with open(f, 'r', encoding='utf-8') as fp:
            d = json.load(fp)
        size = os.path.getsize(f)
        defects = len(d.get('defect_items', []))
        bonds = len(d.get('warranty_bonds', []))
        agg = len(d.get('liability_aggregation', []))
        conf = d.get('metadata', {}).get('extraction_confidence', 'N/A')
        notes_len = len(d.get('metadata', {}).get('extraction_notes', ''))
        
        # Check cause description quality
        has_cause_note = any('cause_note' in item.get('cause_profile', {}) 
                           for item in d.get('defect_items', []))
        detailed_causes = sum(1 for item in d.get('defect_items', [])
                            if len(item.get('cause_profile', {}).get('primary_cause', '')) > 10)
        
        # Check for warranty_year field in defect_items
        has_warranty_year = any('warranty_year' in item 
                              for item in d.get('defect_items', []))
        
        # Check for location_sub field
        has_location_sub = any('location_sub' in item 
                             for item in d.get('defect_items', []))
        
        # Check party detail
        parties = len(d.get('parties', []))
        has_construction_scope = any(p.get('construction_scope') 
                                   for p in d.get('parties', []))
        
        name = os.path.basename(f)
        results.append({
            'name': name,
            'size': size,
            'defects': defects,
            'bonds': bonds,
            'agg': agg,
            'conf': conf,
            'notes_len': notes_len,
            'has_cause_note': has_cause_note,
            'detailed_causes': detailed_causes,
            'has_warranty_year': has_warranty_year,
            'has_location_sub': has_location_sub,
            'parties': parties,
            'has_scope': has_construction_scope
        })
    return results

print('=' * 110)
print(f"{'File':<22} {'Size':>6} {'Defect':>7} {'Bond':>5} {'Agg':>4} {'Conf':>6} {'Notes':>6} {'CNote':>6} {'Detail':>7} {'WYear':>6} {'LocSub':>7} {'Party':>6} {'Scope':>6}")
print('=' * 110)

print('--- OLD (structured/) ---')
old = analyze('structured')
for r in old:
    print(f"{r['name']:<22} {r['size']:>6} {r['defects']:>7} {r['bonds']:>5} {r['agg']:>4} {r['conf']:>6} {r['notes_len']:>6} {str(r['has_cause_note']):>6} {r['detailed_causes']:>7} {str(r['has_warranty_year']):>6} {str(r['has_location_sub']):>7} {r['parties']:>6} {str(r['has_scope']):>6}")

print()
print('--- NEW (structured_v2/) ---')
new = analyze('structured_v2')
for r in new:
    print(f"{r['name']:<22} {r['size']:>6} {r['defects']:>7} {r['bonds']:>5} {r['agg']:>4} {r['conf']:>6} {r['notes_len']:>6} {str(r['has_cause_note']):>6} {r['detailed_causes']:>7} {str(r['has_warranty_year']):>6} {str(r['has_location_sub']):>7} {r['parties']:>6} {str(r['has_scope']):>6}")

# Summary
print()
print('=' * 110)
print('SUMMARY COMPARISON')
print('=' * 110)

avg_old = {
    'size': sum(r['size'] for r in old) / len(old),
    'defects': sum(r['defects'] for r in old) / len(old),
    'bonds': sum(r['bonds'] for r in old) / len(old),
    'notes': sum(r['notes_len'] for r in old) / len(old),
    'detailed': sum(r['detailed_causes'] for r in old) / len(old),
}
avg_new = {
    'size': sum(r['size'] for r in new) / len(new),
    'defects': sum(r['defects'] for r in new) / len(new),
    'bonds': sum(r['bonds'] for r in new) / len(new),
    'notes': sum(r['notes_len'] for r in new) / len(new),
    'detailed': sum(r['detailed_causes'] for r in new) / len(new),
}

print(f"{'Metric':<30} {'OLD avg':>12} {'NEW avg':>12} {'Delta':>10}")
print(f"{'File size (bytes)':<30} {avg_old['size']:>12.0f} {avg_new['size']:>12.0f} {avg_new['size']-avg_old['size']:>+10.0f}")
print(f"{'Defect items count':<30} {avg_old['defects']:>12.1f} {avg_new['defects']:>12.1f} {avg_new['defects']-avg_old['defects']:>+10.1f}")
print(f"{'Warranty bonds count':<30} {avg_old['bonds']:>12.1f} {avg_new['bonds']:>12.1f} {avg_new['bonds']-avg_old['bonds']:>+10.1f}")
print(f"{'Notes length (chars)':<30} {avg_old['notes']:>12.0f} {avg_new['notes']:>12.0f} {avg_new['notes']-avg_old['notes']:>+10.0f}")
print(f"{'Detailed causes (>10 chars)':<30} {avg_old['detailed']:>12.1f} {avg_new['detailed']:>12.1f} {avg_new['detailed']-avg_old['detailed']:>+10.1f}")

# Schema consistency
print()
print('SCHEMA FIELDS COMPARISON')
old_has_cause = sum(1 for r in old if r['has_cause_note'])
old_has_wy = sum(1 for r in old if r['has_warranty_year'])
old_has_ls = sum(1 for r in old if r['has_location_sub'])
old_has_sc = sum(1 for r in old if r['has_scope'])

new_has_cause = sum(1 for r in new if r['has_cause_note'])
new_has_wy = sum(1 for r in new if r['has_warranty_year'])
new_has_ls = sum(1 for r in new if r['has_location_sub'])
new_has_sc = sum(1 for r in new if r['has_scope'])

print(f"{'has cause_note field':<30} {old_has_cause}/{len(old)} files   {new_has_cause}/{len(new)} files")
print(f"{'has warranty_year in defects':<30} {old_has_wy}/{len(old)} files   {new_has_wy}/{len(new)} files")
print(f"{'has location_sub in defects':<30} {old_has_ls}/{len(old)} files   {new_has_ls}/{len(new)} files")
print(f"{'has construction_scope':<30} {old_has_sc}/{len(old)} files   {new_has_sc}/{len(new)} files")
