"""실패 10건 구조 진단"""
import openpyxl, sys, os
sys.stdout.reconfigure(encoding='utf-8')

RAW = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation'
fails = ['P009','P017','P026','P034','P038','P041','P044','P051','P063','P103']

for pid in fails:
    files = [f for f in os.listdir(RAW) if f.startswith(pid) and f.endswith('.xlsx') and '공종분류' in f]
    if not files:
        files = [f for f in os.listdir(RAW) if f.startswith(pid) and f.endswith('.xlsx')]
    if not files:
        print(f"=== {pid}: xlsx 없음 ===\n")
        continue
    
    fname = sorted(files)[0]
    path = os.path.join(RAW, fname)
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb[wb.sheetnames[0]]
    
    print(f"=== {pid} ({ws.max_row}rows x {ws.max_column}cols) ===")
    print(f"  File: {fname[:70]}")
    for r in range(1, min(5, ws.max_row+1)):
        row = [str(ws.cell(r,c).value or '')[:25] for c in range(1, min(ws.max_column+1, 16))]
        print(f"  R{r}: {row}")
    print()
    wb.close()
