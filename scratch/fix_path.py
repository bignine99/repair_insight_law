import re

path = 'service/retriever.py'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix BASE_DIR to server path
content = re.sub(r"BASE_DIR\s*=\s*r?'[^']*'", "BASE_DIR = '/root/repair_law'", content)
content = re.sub(r'BASE_DIR\s*=\s*r?"[^"]*"', "BASE_DIR = '/root/repair_law'", content)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("BASE_DIR patched successfully")
# Show what it is now
for i, line in enumerate(open(path, 'r', encoding='utf-8'), 1):
    if 'BASE_DIR' in line and '=' in line and 'os.path' not in line:
        print(f"  → line {i}: {line.strip()}")
        break
