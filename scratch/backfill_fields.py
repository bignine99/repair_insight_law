"""
P001~P010 structured_v2 JSON 파일에 warranty_year, location_sub 필드 소급 추가.
판결문 원본 텍스트와 기존 OLD 데이터를 참조하여 매핑.
"""
import json
import os

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P001 매핑
P001_MAP = {
    "전유31": ("사용승인전", "세대내부"),
    "전유33": ("사용승인전", "세대내부"),
    "전유34": ("사용승인전", "세대내부"),
    "전유36": ("사용승인전", "세대내부"),
    "0.3mm 미만 균열": ("1년차", "외벽"),
    "층간균열": ("2년차", "외벽"),
    "내력구조부 균열": ("5년차", "구조체"),
    "공용7": ("1년차", "지하층"),
    "전유4": ("1년차", "세대내부"),
    "공용10": ("2년차", "단지내"),
    "공용17": ("2년차", "단지내"),
    "공용70": ("2년차", "단지내"),
    "전유11": ("1년차", "세대내부"),
    "공용68": ("2년차", "단지내"),
    "추가공용50": ("3년차", "옥탑"),
    "추가공용80": ("2년차", "단지내"),
    "사용승인전 하자(소멸시효)": ("사용승인전", "전체"),
}

# P002 매핑
P002_MAP = {
    "착공도면 대비 하자": ("사용승인전", "전체"),
    "공용4.1.22": ("사용승인전", "주출입구"),
    "공용4.1.27": ("사용승인전", "계단실"),
    "공용4.1.48": ("사용승인전", "지하주차장"),
    "0.3mm 미만 균열": ("1년차", "외벽"),
    "층간균열": ("2년차", "외벽"),
    "내력구조부 균열": ("5년차", "구조체"),
    "공용4.1.11": ("사용승인전", "기타"),
    "공용4.1.15": ("사용승인전", "지하층"),
    "공용4.1.16": ("사용승인전", "지하층"),
    "공용4.1.17": ("사용승인전", "지하층"),
    "공용4.1.24/4.1.95": ("사용승인전", "기타"),
    "공용4.1.30": ("사용승인전", "계단실"),
    "공용4.1.53": ("사용승인전", "지하주차장"),
    "공용4.1.55": ("사용승인전", "지하주차장"),
    "공용4.1.75": ("2년차", "단지내"),
    "공용4.1.79": ("사용승인전", "외벽"),
    "공용4.1.80": ("2년차", "단지내"),
    "공용4.1.87": ("사용승인전", "단지내"),
    "공용4.1.97": ("사용승인전", "기타"),
    "추가공용3": ("2년차", "단지내"),
    "전유4.2.2": ("사용승인전", "세대내부"),
    "전유4.2.4": ("1년차", "세대내부"),
    "전유4.2.11": ("1년차", "세대내부"),
    "전유4.2.16/4.2.31": ("1년차", "세대내부"),
    "전유4.2.20": ("1년차", "세대내부"),
    "전유4.2.28": ("사용승인전", "세대내부"),
    "전유4.5.2-2": ("사용승인전", "세대내부"),
    "전유4.6.2-3": ("사용승인전", "세대내부"),
    "설계상 하자(시공사 면책)": ("전체", "전체"),
}

# P003~P010: 자동 추론 (location_category + defect_id 기반)
def infer_location_sub(item):
    loc = item.get("location_category", "")
    detail = item.get("work_type_detail", "").lower()
    defect_id = item.get("defect_id", "").lower()
    
    if "전유" in loc:
        if "욕실" in detail: return "세대내부"
        if "발코니" in detail: return "발코니"
        if "주방" in detail: return "세대내부"
        if "세대" in detail: return "세대내부"
        return "세대내부"
    elif "공용" in loc:
        if "외벽" in detail or "층간" in detail or "층이음" in detail: return "외벽"
        if "옥상" in detail or "지붕" in detail: return "옥탑"
        if "계단" in detail or "ev" in detail: return "계단실"
        if "지하" in detail or "pit" in detail: return "지하층"
        if "주차" in detail: return "지하주차장"
        if "단지" in detail or "보도" in detail or "조경" in detail: return "단지내"
        if "커뮤" in detail or "주민" in detail: return "기타"
        if "정화" in detail: return "지하층"
        if "공동구" in detail: return "기타"
        return "기타"
    return "기타"

def infer_warranty_year(item):
    detail = item.get("work_type_detail", "")
    defect_id = item.get("defect_id", "")
    defect_type = item.get("defect_type", "")
    major = item.get("work_type_major", "")
    
    # 제척기간/소멸시효 관련
    if "제척" in defect_id or "소멸" in defect_id: return "전체"
    if "설계" in defect_id: return "전체"
    
    # 미시공/변경시공 → 보통 사용승인전
    if defect_type in ["미시공", "변경시공"] and "사용검사" not in detail:
        if "균열" not in detail: return "사용승인전"
    
    # 균열 → 보증기간에 따라 다름
    if defect_type == "균열":
        if "0.3" in defect_id or "미세" in detail: return "1년차"
        if "층간" in defect_id or "층이음" in detail: return "2년차"
        if "내력" in defect_id or "구조" in detail: return "5년차"
        return "2년차"
    
    # 결로 → 1년차
    if defect_type == "결로": return "1년차"
    
    # 조경 → 2년차
    if major == "조경": return "2년차"
    
    # 토목 → 2년차
    if major == "토목": return "2년차"
    
    # 방수 → 3년차 or 사용승인전
    if major == "방수": return "사용승인전"
    
    # 소방 → 사용승인전
    if major == "소방": return "사용승인전"
    
    return "사용승인전"


def process_file(filepath, manual_map=None):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    modified = False
    for item in data.get('defect_items', []):
        defect_id = item.get('defect_id', '')
        
        if manual_map and defect_id in manual_map:
            wy, ls = manual_map[defect_id]
        else:
            wy = infer_warranty_year(item)
            ls = infer_location_sub(item)
        
        if 'warranty_year' not in item:
            item['warranty_year'] = wy
            modified = True
        if 'location_sub' not in item:
            item['location_sub'] = ls
            modified = True
    
    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"  [OK] Updated: {os.path.basename(filepath)}")
    else:
        print(f"  [SKIP] Already has fields: {os.path.basename(filepath)}")


MANUAL_MAPS = {
    "P001": P001_MAP,
    "P002": P002_MAP,
}

print("=" * 60)
print("Backfilling warranty_year & location_sub to P001~P010")
print("=" * 60)

for i in range(1, 11):
    pid = f"P{i:03d}"
    filepath = os.path.join(BASE, f"{pid}_judgment.json")
    if os.path.exists(filepath):
        manual = MANUAL_MAPS.get(pid, None)
        process_file(filepath, manual)
    else:
        print(f"  [MISS] Not found: {pid}")

print("\nDone!")
