"""엑셀 107개 → defect_items JSON 변환 스크립트 v2
다양한 엑셀 구조를 자동 감지하여 처리:
  Type A (14cols): No | 시설공사 | 세부공종 | 하자목록(번호) | 내용 | 미시공 | 변경시공 | 설계상 | 1년~10년 | 합계
  Type B (13cols): No | 시설공사 | 세부공종 | 하자목록(번호) | 내용 | 미시공 | 변경시공 | 1년~10년 | 합계
  Type C (12cols): No | 시설공사 | 세부공종 | 하자목록(번호) | 내용 | 미시공 | 변경시공 | 2년~10년 | 합계
공통 특징: col D가 비어있고 col E에 하자내용이 있는 경우에도 데이터 행으로 처리
"""
import openpyxl
import json
import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

RAW_DIR = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation'
OUT_DIR = r'C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured'

def extract_project_id(filename):
    m = re.match(r'(P\d+)', filename)
    return m.group(1) if m else None

def _parse_warranty_headers(headers, cost_start, total_col):
    """헤더 문자열 리스트에서 warranty_map 생성"""
    wmap = {}
    for ci in range(cost_start, total_col):
        h = headers[ci-1] if ci-1 < len(headers) else ''
        hl = h.replace(' ','').lower()
        
        if '미시공' in hl:
            wmap[ci] = ("사용승인전", "미시공")
        elif '임의설계' in hl:
            wmap[ci] = ("사용승인전", "임의설계")
        elif '변경' in hl or '오시공' in hl:
            wmap[ci] = ("사용승인전", "변경시공")
        elif '설계' in hl:
            wmap[ci] = ("사용승인전", "설계상")
        elif '1년' in hl:
            wmap[ci] = ("1년차", None)
        elif '2년' in hl:
            wmap[ci] = ("2년차", None)
        elif '3년' in hl:
            wmap[ci] = ("3년차", None)
        elif '4년' in hl:
            wmap[ci] = ("4년차", None)
        elif '5년' in hl:
            wmap[ci] = ("5년차", None)
        elif '10년' in hl:
            wmap[ci] = ("10년차", None)
        elif '긴급' in hl:
            wmap[ci] = ("긴급보수", None)
    return wmap

def detect_column_layout(ws):
    """Row 2~4 헤더를 분석하여 컬럼 레이아웃 자동 감지 (3행/4행 헤더 모두 지원)"""
    max_c = min(ws.max_column+1, 20)
    headers_r2 = [str(ws.cell(2,c).value or '').strip() for c in range(1, max_c)]
    headers_r3 = [str(ws.cell(3,c).value or '').strip() for c in range(1, max_c)]
    headers_r4 = [str(ws.cell(4,c).value or '').strip() for c in range(1, max_c)]
    
    # 합계/계 컬럼 위치 찾기 (R2 → R3 → R4 순서)
    total_col = None
    for row_headers in [headers_r2, headers_r3, headers_r4]:
        for i, h in enumerate(row_headers):
            if h in ('합계', '계') or '합계' in h:
                total_col = i + 1
                break
        if total_col:
            break
    
    if total_col is None:
        total_col = ws.max_column
    
    cost_start = 6  # F열부터
    
    # 먼저 R3에서 시도 (3행 헤더 - 일반적 구조)
    warranty_map = _parse_warranty_headers(headers_r3, cost_start, total_col)
    data_start_row = 4
    
    # R3에서 충분한 매핑이 안 되면 R4에서 시도 (4행 헤더 구조)
    if len(warranty_map) < 3:
        wmap_r4 = _parse_warranty_headers(headers_r4, cost_start, total_col)
        if len(wmap_r4) > len(warranty_map):
            warranty_map = wmap_r4
            data_start_row = 5  # 4행 헤더이므로 데이터는 5행부터
    
    # R2에서도 시도 (혹시 2행에 직접 있는 경우)
    if len(warranty_map) < 3:
        wmap_r2 = _parse_warranty_headers(headers_r2, cost_start, total_col)
        if len(wmap_r2) > len(warranty_map):
            warranty_map = wmap_r2
            data_start_row = 3
    
    return warranty_map, total_col, data_start_row


def is_section_header(text):
    """공용부분/전유부분 섹션 헤더 감지"""
    if not text:
        return None
    t = str(text).strip().replace('▶','').replace('▷','').strip()
    if '공용' in t and ('부문' in t or '부분' in t):
        return "공용부분"
    if '전유' in t and ('부문' in t or '부분' in t):
        return "전유부분"
    return None

def is_skip_row(row, total_col):
    """소계/합계/빈 행 스킵 판정"""
    for val in row:
        s = str(val or '').strip()
        if '소계' in s or '합계' in s:
            return True
    return False

def process_excel(filepath):
    """단일 엑셀 파일을 defect_items JSON으로 변환 (v2: 다양한 구조 지원)"""
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb[wb.sheetnames[0]]
    
    # 최소 행/열 체크
    if ws.max_row < 5 or ws.max_column < 8:
        wb.close()
        return None  # 데이터 부족
    
    project_id = extract_project_id(os.path.basename(filepath))
    
    # 컬럼 레이아웃 자동 감지
    warranty_map, total_col, data_start_row = detect_column_layout(ws)
    
    if not warranty_map:
        wb.close()
        return None  # warranty 컬럼 감지 실패
    
    defect_items = []
    current_section = None
    current_group = None
    
    for r in range(data_start_row, ws.max_row + 1):
        row = [ws.cell(r, c).value for c in range(1, max(total_col+1, ws.max_column+1))]
        
        no_val = row[0]       # A: No
        facility = row[1]     # B: 시설공사
        sub_type = row[2]     # C: 세부공종
        col_d = row[3]        # D: 하자목록/번호 또는 섹션
        col_e = row[4] if len(row) > 4 else None  # E: 하자내용
        
        # 섹션 헤더 감지 (col D 또는 col E에서)
        sec = is_section_header(col_d) or is_section_header(col_e)
        if sec:
            current_section = sec
            continue
        
        # 소계/합계 행 스킵
        if is_skip_row(row[:6], total_col):
            continue
        
        # No 컬럼이 숫자인지 확인
        try:
            no_int = int(no_val)
        except (ValueError, TypeError):
            continue
        
        # 하자 번호와 내용 결정
        defect_no = None
        defect_desc = None
        
        col_d_str = str(col_d or '').strip()
        col_e_str = str(col_e or '').strip()
        
        if col_d_str and col_e_str:
            # Type A: D에 번호, E에 내용
            defect_no = col_d_str
            defect_desc = col_e_str
        elif not col_d_str and col_e_str:
            # Type B: D 비어있고 E에 번호+내용 합쳐져 있음
            defect_no = None
            defect_desc = col_e_str
        elif col_d_str and not col_e_str:
            # D에만 값이 있는 경우 (공구 표시 등)
            # 금액이 있는지 확인
            has_cost = any(
                row[ci-1] is not None and isinstance(row[ci-1], (int,float)) and row[ci-1] > 0
                for ci in warranty_map.keys()
                if ci-1 < len(row)
            )
            if not has_cost:
                # 그룹 헤더로 간주
                current_group = col_d_str
                continue
            defect_no = col_d_str
            defect_desc = None
        else:
            # 둘 다 비어있으면 스킵
            continue
        
        # 금액이 하나도 없고 시설공사도 없으면 그룹 헤더
        has_cost = any(
            row[ci-1] is not None and isinstance(row[ci-1], (int,float)) and row[ci-1] > 0
            for ci in warranty_map.keys()
            if ci-1 < len(row)
        )
        if not has_cost and facility is None:
            if defect_desc:
                current_group = defect_desc
            continue
        
        # cost_records 생성
        cost_records = []
        for col_idx, (warranty_year, cost_subtype) in warranty_map.items():
            if col_idx - 1 >= len(row):
                continue
            cost_val = row[col_idx - 1]
            if cost_val is not None and isinstance(cost_val, (int, float)) and cost_val > 0:
                cost_records.append({
                    "cost_type": "original" if cost_subtype is None else cost_subtype,
                    "area_type": current_section or "공용부분",
                    "warranty_year": warranty_year,
                    "repair_cost_raw": cost_val,
                    "repair_cost_adjusted": None,
                    "responsible_party": None
                })
        
        # 합계
        total_val = row[total_col - 1] if total_col - 1 < len(row) else None
        
        defect_item = {
            "defect_id": defect_no if defect_no else f"item_{no_int}",
            "project_id": project_id,
            "work_type_major": str(facility).strip() if facility else None,
            "work_type_detail": str(sub_type).strip() if sub_type else None,
            "location_category": current_section or "공용부분",
            "defect_description": defect_desc,
            "cost_records": cost_records,
            "total_cost": total_val if isinstance(total_val, (int, float)) else None,
            "source": "excel_appendix"
        }
        
        defect_items.append(defect_item)
    
    wb.close()
    return {
        "project_id": project_id,
        "source_file": os.path.basename(filepath),
        "total_defect_items": len(defect_items),
        "defect_items": defect_items
    }

# === 메인 실행 ===
xlsx_files = sorted([f for f in os.listdir(RAW_DIR) if f.endswith('.xlsx')])
print(f"엑셀 파일 {len(xlsx_files)}개 발견\n")

# 동일 PID에 여러 xlsx가 있는 경우 ★공종분류 파일 우선
pid_files = {}
for fname in xlsx_files:
    pid = extract_project_id(fname)
    if not pid:
        continue
    if pid not in pid_files:
        pid_files[pid] = fname
    elif '공종분류' in fname:
        pid_files[pid] = fname  # ★공종분류 파일 우선

success = 0
errors = []
zero_items = []

for pid in sorted(pid_files.keys()):
    fname = pid_files[pid]
    fpath = os.path.join(RAW_DIR, fname)
    
    try:
        result = process_excel(fpath)
        if result is None:
            errors.append((pid, "구조 감지 실패 또는 데이터 부족"))
            print(f"  ✗ {pid}: 구조 감지 실패")
            continue
        
        out_path = os.path.join(OUT_DIR, f"{pid}_defects.json")
        with open(out_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        if result['total_defect_items'] == 0:
            zero_items.append(pid)
        
        print(f"  ✓ {pid}: {result['total_defect_items']:>4d}건 → {pid}_defects.json")
        success += 1
    except Exception as e:
        errors.append((pid, str(e)))
        print(f"  ✗ {pid}: {e}")

print(f"\n=== 완료: {success}/{len(pid_files)} 성공 ===")
print(f"총 프로젝트: {len(pid_files)}개 (중복 xlsx 제거 후)")
if zero_items:
    print(f"\n0건 항목: {len(zero_items)}개 → {zero_items}")
if errors:
    print(f"\n실패 {len(errors)}건:")
    for pid, err in errors:
        print(f"  - {pid}: {err}")
