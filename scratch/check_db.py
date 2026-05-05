import sqlite3

db_path = 'database/construction_defect_v3.db'
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row

tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
print(f"Tables: {tables}")

for t in tables:
    cols = [r[1] for r in conn.execute(f"PRAGMA table_info({t})").fetchall()]
    print(f"\n  {t}: {cols}")
    # Show sample
    row = conn.execute(f"SELECT * FROM {t} LIMIT 1").fetchone()
    if row:
        d = dict(row)
        for k,v in d.items():
            vstr = repr(v)[:100]
            print(f"    {k} = {vstr}")

conn.close()
