import re

# Fix chatbot fetch path in retriever.py
path = 'service/retriever.py'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the chatbot's /api/ask call
old = "fetch('/api/ask'"
new = "fetch('/repair-law/api/ask'"
if old in content:
    content = content.replace(old, new)
    print(f"[OK] Fixed chatbot fetch: {old} -> {new}")
else:
    print(f"[SKIP] Already fixed or not found: {old}")

# Also fix any /kg?node= links to /repair-law/kg?node=
old2 = 'href="/kg?node='
new2 = 'href="/repair-law/kg?node='
if old2 in content:
    content = content.replace(old2, new2)
    print(f"[OK] Fixed KG link")

# Avoid double prefix
content = content.replace("/repair-law/repair-law/", "/repair-law/")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
