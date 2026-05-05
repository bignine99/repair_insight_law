path = 'service/retriever.py'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old_sources = """const links=d.sources.map(s=>`<a href="/repair-law/kg?node=${s}" target="_blank" title="${s} Knowledge Graph">${s}</a>`).join(' ');"""
new_sources = """const links=d.sources.map(s=>{const label=typeof s==='string'?s:(s.project_id||s.case_no||'');return `<a href="/repair-law/kg?node=${label}" target="_blank" title="${label}">${label}</a>`}).join(' ');"""

if old_sources in content:
    content = content.replace(old_sources, new_sources)
    print("[OK] Fixed sources rendering")
else:
    print("[SKIP] Source pattern not found, trying alternate")
    # Try simpler pattern match
    old2 = 'const links=d.sources.map(s=>'
    if old2 in content:
        idx = content.index(old2)
        end_idx = content.index('.join(', idx) + len(".join(' ');")
        old_full = content[idx:end_idx]
        content = content[:idx] + new_sources + content[end_idx:]
        print(f"[OK] Fixed via substring: {len(old_full)} chars replaced")
    else:
        print("[FAIL] Could not find sources map pattern")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
