import openpyxl, sys, os
sys.stdout.reconfigure(encoding='utf-8')

path = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation\하자보수DB.xlsx'
print(f"File size: {os.path.getsize(path):,} bytes\n")

wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
print(f"Sheet names: {wb.sheetnames}\n")

for sname in wb.sheetnames:
    ws = wb[sname]
    # read_only에서는 max_row/max_column을 미리 알 수 없으므로 직접 탐색
    rows = list(ws.iter_rows(max_row=8, values_only=False))
    if not rows:
        print(f"=== {sname}: EMPTY ===\n")
        continue
    
    max_col = max(len(r) for r in rows)
    print(f"=== Sheet: {sname} (cols={max_col}) ===")
    
    for i, row in enumerate(rows):
        vals = [str(cell.value)[:35] if cell.value is not None else '' for cell in row[:min(max_col, 20)]]
        print(f"  R{i+1}: {vals}")
    
    # 대략적 행 수 확인 (첫 1000행)
    count = 0
    for row in ws.iter_rows(min_row=2, max_col=1, values_only=True):
        if row[0] is not None:
            count += 1
        if count > 50000:
            break
    print(f"  ~Data rows: {count}+")
    print()

wb.close()
