import sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
conn = sqlite3.connect('database/construction_defect.db')
c = conn.cursor()
c.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in c.fetchall()]
print("Tables:", tables)
for t in tables:
    c.execute(f"PRAGMA table_info({t})")
    cols = c.fetchall()
    print(f"\n=== {t} ({len(cols)} columns) ===")
    for col in cols:
        print(f"  {col[1]:30s} {col[2]:15s} {'PK' if col[5] else ''}")
    c.execute(f"SELECT COUNT(*) FROM {t}")
    print(f"  → Rows: {c.fetchone()[0]}")
conn.close()
