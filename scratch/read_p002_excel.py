import openpyxl
import sys
sys.stdout.reconfigure(encoding='utf-8')

path = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation\P002_2013가합512846현대건설_서울중앙지법_월배힐스테이트아파트_★공종분류_참조3.xlsx'
wb = openpyxl.load_workbook(path, data_only=True)
print('Sheet names:', wb.sheetnames)
ws = wb[wb.sheetnames[0]]
print(f'Rows: {ws.max_row}, Cols: {ws.max_column}\n')

for r in range(1, min(16, ws.max_row+1)):
    row = []
    for c in range(1, min(ws.max_column+1, 15)):
        v = ws.cell(r,c).value
        row.append(str(v)[:40] if v is not None else '')
    print(f'R{r:3d}| ' + ' | '.join(row))

print('\n... (middle rows omitted) ...\n')

for r in range(ws.max_row-3, ws.max_row+1):
    row = []
    for c in range(1, min(ws.max_column+1, 15)):
        v = ws.cell(r,c).value
        row.append(str(v)[:40] if v is not None else '')
    print(f'R{r:3d}| ' + ' | '.join(row))
