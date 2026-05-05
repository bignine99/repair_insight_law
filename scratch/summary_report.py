import os, json, sys
sys.stdout.reconfigure(encoding='utf-8')
d = 'structured_v2'
files = sorted([f for f in os.listdir(d) if f.endswith('.json')])
print(f'Total: {len(files)} JSON files\n')
print(f'PID    Project Name                        Conf       MaxAmt           Bonds')
print('-'*85)
for f in files:
    with open(os.path.join(d,f),'r',encoding='utf-8') as fp:
        data = json.load(fp)
    pid = data['project']['project_id']
    name = (data['project'].get('project_name') or '')[:33]
    conf = data['metadata'].get('extraction_confidence','?')
    bonds = len(data.get('warranty_bonds',[]))
    maxamt = 0
    for la in data.get('liability_aggregation',[]):
        amt = la.get('final_liability_amount') or 0
        if amt > maxamt: maxamt = amt
    amt_str = f'{maxamt/1e6:,.0f}M' if maxamt else 'N/A'
    print(f'{pid:<6} {name:<35} {conf:<10} {amt_str:<18} {bonds}')

# Summary stats
high = sum(1 for f in files if json.load(open(os.path.join(d,f),'r',encoding='utf-8'))['metadata'].get('extraction_confidence')=='high')
med = sum(1 for f in files if json.load(open(os.path.join(d,f),'r',encoding='utf-8'))['metadata'].get('extraction_confidence')=='medium')
low = sum(1 for f in files if json.load(open(os.path.join(d,f),'r',encoding='utf-8'))['metadata'].get('extraction_confidence')=='low')
print(f'\nConfidence: high={high}, medium={med}, low={low}')
