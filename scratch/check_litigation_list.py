import openpyxl, sys, os
sys.stdout.reconfigure(encoding='utf-8')

path = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation\litigation_list.xlsx'
print(f"File size: {os.path.getsize(path):,} bytes\n")

wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
print(f"Sheets: {wb.sheetnames}\n")

for sname in wb.sheetnames:
    ws = wb[sname]
    rows = list(ws.iter_rows(max_row=5, values_only=False))
    if not rows:
        print(f"=== {sname}: EMPTY ===\n")
        continue
    
    max_col = max(len(r) for r in rows)
    print(f"=== Sheet: {sname} (cols={max_col}) ===")
    
    # 헤더 (R1)
    if rows:
        header = [str(cell.value)[:50] if cell.value is not None else '' for cell in rows[0][:max_col]]
        for i, h in enumerate(header):
            print(f"  Col {i+1:2d} ({chr(65+i) if i<26 else chr(64+i//26)+chr(65+i%26)}): {h}")
    
    print(f"\n  --- Sample Data ---")
    for ri in range(1, min(4, len(rows))):
        vals = [str(cell.value)[:40] if cell.value is not None else '' for cell in rows[ri][:min(max_col, 25)]]
        print(f"  R{ri+1}: {vals}")
    
    # 행 수
    count = 0
    for row in ws.iter_rows(min_row=2, max_col=1, values_only=True):
        if row[0] is not None:
            count += 1
    print(f"\n  Total rows with data: {count}")
    print()

wb.close()
