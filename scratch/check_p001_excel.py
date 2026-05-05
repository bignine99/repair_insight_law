import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')

# P001.xlsx 확인
path = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation\P001.xlsx'
wb = openpyxl.load_workbook(path, data_only=True)
print("Sheet names:", wb.sheetnames)
ws = wb[wb.sheetnames[0]]
print(f"Sheet '{wb.sheetnames[0]}': Rows={ws.max_row}, Cols={ws.max_column}\n")

for r in range(1, min(12, ws.max_row+1)):
    row = []
    for c in range(1, min(ws.max_column+1, 15)):
        v = ws.cell(r,c).value
        row.append(str(v)[:40] if v is not None else '')
    print(f"R{r:3d}| " + " | ".join(row))

print("\n--- P001 ★공종분류 파일도 확인 ---")
import os
raw = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation'
p001_files = [f for f in os.listdir(raw) if f.startswith('P001')]
for f in p001_files:
    sz = os.path.getsize(os.path.join(raw, f))
    print(f"  {f} ({sz:,} bytes)")
