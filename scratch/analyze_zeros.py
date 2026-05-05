"""0건 파일 15개의 엑셀 구조 분석"""
import openpyxl, sys, os
sys.stdout.reconfigure(encoding='utf-8')

RAW = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation'
zeros = ['P001','P017','P019','P022','P038','P047','P050','P051','P072','P077','P078','P086','P095','P098','P103']

for pid in zeros:
    # 해당 PID의 xlsx 파일 찾기
    files = [f for f in os.listdir(RAW) if f.startswith(pid) and f.endswith('.xlsx')]
    for fname in files:
        path = os.path.join(RAW, fname)
        wb = openpyxl.load_workbook(path, data_only=True)
        ws = wb[wb.sheetnames[0]]
        
        # Row 2~3 헤더 확인
        headers_r2 = [ws.cell(2,c).value for c in range(1, min(ws.max_column+1, 16))]
        headers_r3 = [ws.cell(3,c).value for c in range(1, min(ws.max_column+1, 16))]
        
        # col D, E 샘플 확인 (row 5~8)
        samples = []
        for r in range(5, min(10, ws.max_row+1)):
            d = ws.cell(r,4).value
            e = ws.cell(r,5).value
            b = ws.cell(r,2).value
            samples.append(f"D={d}, E={e}, B={b}")
        
        print(f"=== {pid} ({fname[:50]}...) ===")
        print(f"  Sheet: {wb.sheetnames[0]}, Rows={ws.max_row}, Cols={ws.max_column}")
        print(f"  R2 headers: {[str(h)[:20] if h else '' for h in headers_r2]}")
        print(f"  R3 headers: {[str(h)[:20] if h else '' for h in headers_r3]}")
        for s in samples[:3]:
            print(f"  Sample: {s}")
        print()
        wb.close()
