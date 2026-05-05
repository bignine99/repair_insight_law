"""
정규화 v3 Phase 1: 4차원 분리 + 공사분류체계 적용
1. item_type 신설 (하자/법리/비용/보증)
2. work_class 신설 (6대 공사분류)
3. work_type_major → 표준 대공종 매핑
4. location_category 정제 (법리 제거)
5. location_sub → location_space 정제 (공종/조직 정보 제거)
"""
import json, os, sys, re
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# ============================================================
# 1. item_type 분류
# ============================================================
def classify_item_type(d):
    """defect_item의 성격을 판별: 하자/법리/비용/보증"""
    raw_wm = d.get("work_type_major_raw", d.get("work_type_major", ""))
    raw_lc = d.get("location_category_raw", d.get("location_category", ""))
    raw_ls = d.get("location_sub_raw", d.get("location_sub", ""))
    detail = d.get("work_type_detail", "")
    defect_id = d.get("defect_id", "")
    
    # 법리 판별
    legal_keywords = ["§9", "제척기간", "직접책임", "무자력", "채권양도", "회생절차",
                       "집합건물", "본안항변", "위탁종료", "소멸시효", "담보추급",
                       "분양자 지위", "시공사 면책", "책임제한", "책임비율",
                       "분양사 겸업", "감시공후분양", "부당이득"]
    if raw_wm in ("법리", "벽리") or raw_lc == "법리":
        return "법리"
    for kw in legal_keywords:
        if kw in detail or kw in defect_id or kw in raw_ls:
            return "법리"
    
    # 비용 판별
    cost_keywords = ["보수비", "산정", "간접비", "감정비", "부가가치세", "비용",
                      "단가", "물량", "품셈", "할증"]
    if raw_wm in ("기타",) and any(kw in detail for kw in cost_keywords):
        # 비용 산정 관련이지만 실제 하자를 다루는 경우 구분
        if any(hw in detail for hw in ["하자 인정", "하자보수", "감정인"]):
            return "하자"  # 하자 판시에서 비용도 언급
        return "비용"
    for kw in cost_keywords:
        if kw in defect_id and "하자" not in defect_id:
            return "비용"
    
    # 보증 판별
    bond_keywords = ["보증", "보증금", "보증서", "보증구조", "보증책임", "보증범위"]
    if any(kw in defect_id for kw in bond_keywords):
        return "보증"
    
    return "하자"

# ============================================================
# 2. work_class 매핑 (6대 공사분류)
# ============================================================
WORK_CLASS_MAP = {
    # 건축공사 (1)
    "건축": ("건축공사", "1"),
    "마감": ("건축공사", "1"),
    "방수": ("건축공사", "1"),
    "단열": ("건축공사", "1"),
    "철근콘크리트": ("건축공사", "1"),
    # 토목공사 (2)
    "토목": ("토목공사", "2"),
    # 조경공사 (3)
    "조경": ("조경공사", "3"),
    # 전기공사 (4)
    "전기": ("전기공사", "4"),
    # 기계설비공사 (5)
    "기계설비": ("기계설비공사", "5"),
    # 소방공사 (6)
    "소방": ("소방공사", "6"),
}

def get_work_class(work_type_major):
    if work_type_major in WORK_CLASS_MAP:
        return WORK_CLASS_MAP[work_type_major]
    return (None, None)

# ============================================================
# 3. work_type_major → 표준 대공종 매핑
# ============================================================
def map_to_standard_work_type(raw_wm, detail=""):
    """현재 work_type_major_raw → 표준 대공종명 + 코드"""
    if not raw_wm:
        return None, None
    
    r = raw_wm.strip()
    
    # 슬래시 복합의 뒷부분으로 대공종 판별
    parts = r.split("/")
    base = parts[0].strip()
    sub = parts[1].strip() if len(parts) > 1 else ""
    
    # 건축공사 하위 대공종
    arch_map = {
        "구조": ("철근콘크리트공사", "1-03"),
        "철근콘크리트": ("철근콘크리트공사", "1-03"),
        "조적": ("조적공사", "1-06"),
        "미장": ("미장공사", "1-07"),
        "방수": ("방수코킹공사", "1-08"),
        "단열": ("단열공사", "1-09"),
        "타일": ("타일공사", "1-10"),
        "석": ("석공사", "1-11"),
        "창호": ("창호공사", "1-12"),
        "금속": ("금속공사", "1-13"),
        "유리": ("유리공사", "1-14"),
        "목수장": ("목수장공사", "1-15"),
        "도장": ("도장공사", "1-16"),
        "지붕잡": ("지붕잡공사", "1-17"),
        "가구": ("가구공사", "1-18"),
        "사인": ("사인공사", "1-20"),
        "방화": ("공통공사", "1-01"),  # 방화는 공통
        "균열": ("철근콘크리트공사", "1-03"),  # 균열=구조체
        "소재": ("공통공사", "1-01"),
        "바닥": ("미장공사", "1-07"),  # 기본적으로 미장
        "설비": ("공통공사", "1-01"),  # 건축/설비 → 공통
        "안전": ("공통공사", "1-01"),
    }
    
    # 건축/XXX 패턴
    if base == "건축" and sub:
        if sub in arch_map:
            return arch_map[sub]
        return ("공통공사", "1-01")
    
    # 단독 공종명
    standalone_map = {
        "건축": ("공통공사", "1-01"),
        "마감": ("공통공사", "1-01"),  # 마감은 여러 대공종에 걸침
        "방수": ("방수코킹공사", "1-08"),
        "단열": ("단열공사", "1-09"),
        "철근콘크리트": ("철근콘크리트공사", "1-03"),
        "구조": ("철근콘크리트공사", "1-03"),
        "토목": ("공통공사", "2-01"),
        "조경": ("공통공사", "3-01"),
        "전기": ("공통공사", "4-01"),
        "기계설비": ("공통공사", "5-01"),
        "기계": ("공통공사", "5-01"),
        "설비": ("공통공사", "5-01"),
        "소방": ("소화설비공사", "6-03"),
        "창호": ("창호공사", "1-12"),
        "도장": ("도장공사", "1-16"),
        "미장": ("미장공사", "1-07"),
        "타일": ("타일공사", "1-10"),
        "방화": ("공통공사", "1-01"),
    }
    
    if r in standalone_map:
        return standalone_map[r]
    if base in standalone_map:
        return standalone_map[base]
    
    # 토목 하위
    if base == "토목":
        if sub in ("배수", "우수"):
            return ("우오수및배수공사", "2-06")
        return ("공통공사", "2-01")
    
    # 전기 하위
    if base == "전기":
        if sub == "통신":
            return ("정보통신설비공사", "4-09")
        return ("공통공사", "4-01")
    
    # 소방 하위
    if base == "소방":
        if sub == "안전":
            return ("피난유도설비공사", "6-06")
        return ("소화설비공사", "6-03")
    
    # 기계설비 하위
    if base in ("기계", "설비", "기계설비"):
        if sub == "배관":
            return ("배관설비공사", "5-11")
        if sub == "전기":
            return ("공통공사", "5-01")
        return ("공통공사", "5-01")
    
    # 마감 상세 분류 (detail에서 힌트)
    if r == "마감" or base == "마감":
        if any(kw in detail for kw in ["타일", "뒤채움"]):
            return ("타일공사", "1-10")
        if any(kw in detail for kw in ["도장", "페인트", "뿜칠"]):
            return ("도장공사", "1-16")
        if any(kw in detail for kw in ["미장", "모르타르"]):
            return ("미장공사", "1-07")
        if any(kw in detail for kw in ["창호", "유리", "새시"]):
            return ("창호공사", "1-12")
        if any(kw in detail for kw in ["석재", "화강석"]):
            return ("석공사", "1-11")
        return ("공통공사", "1-01")
    
    return None, None

# ============================================================
# 4. location_category 정제
# ============================================================
def fix_location_category_v3(d):
    raw = d.get("location_category_raw", d.get("location_category", ""))
    
    if not raw or raw in ("법리", "기타", "공통", "전체", "해당없음", ""):
        return None  # item_type으로 처리, location에는 null
    if "부대시설" in raw or raw == "단지내":
        return None
    
    if ("공용" in raw and "전유" in raw) or ("전유" in raw and "공용" in raw):
        return "공용+전유"
    if "공용" in raw:
        return "공용부분"
    if "전유" in raw:
        return "전유부분"
    
    return None

# ============================================================
# 5. location_sub → location_space 정제
# ============================================================
def extract_location_space(d):
    """순수 공간/위치 정보만 추출"""
    raw = d.get("location_sub_raw", d.get("location_sub", ""))
    if not raw:
        return None
    r = raw.strip()
    
    # 법리/비용/조직 → 공간 아님
    non_space = ["시공사", "분양사", "직접책임", "면책", "보증", "채권양도",
                  "회생절차", "위탁종료", "제척기간", "설계기간", "비용",
                  "산정기준", "부가가치세", "하자산정", "보수비", "단가",
                  "쟁점", "법리", "법규", "피고", "당사자", "판시",
                  "겸업", "감시공", "집합건물", "본안", "소멸시효"]
    for kw in non_space:
        if kw in r:
            return None
    
    # 공종(내역) → 공간 아님 (별도 work_type으로 처리)
    work_types = ["미장", "도장", "타일", "방수", "마감", "뿜칠", "배관",
                   "설비", "전기", "통신", "네트워크", "홈넷", "단열",
                   "창호", "균열보수", "구조체", "석재", "벽돌"]
    if r in work_types:
        return None
    
    # 공간 매핑
    space_patterns = [
        (["세대내부", "세대 내부", "각세대", "거실", "주방", "침실", "방"], "세대내부"),
        (["지하주차장", "지하층", "지하 ", "지하PIT"], "지하주차장"),
        (["옥상", "지붕", "옥탑"], "옥상"),
        (["계단실", "코어", "코아"], "계단실"),
        (["EV홀", "EV PIT", "엘리베이터", "승강기", "E/V"], "엘리베이터홀"),
        (["복도"], "복도"),
        (["발코니", "베란다"], "발코니"),
        (["욕실", "화장실", "세면", "변기"], "욕실"),
        (["로비", "현관", "출입구"], "로비"),
        (["관리동", "부대시설", "경비", "노인정", "필로티"], "부대시설"),
        (["경사로", "주차경사"], "주차경사로"),
        (["지상주차", "지상 "], "지상주차장"),
        (["단지", "조경", "식재", "수목", "녹지"], "외부단지"),
        (["외벽", "외단"], "외벽"),
        (["전체", "건물 전체", "종합", "해당"], "전체"),
    ]
    
    for keywords, label in space_patterns:
        for kw in keywords:
            if kw in r:
                return label
    
    # 벽체/천정/바닥 등 부위 정보 → 공간으로는 부적절하지만 일단 유지
    object_terms = ["벽체", "천정", "천장", "바닥", "슬래브"]
    for t in object_terms:
        if t in r:
            return None  # 부위 정보는 location_object 차원
    
    return None  # 매핑 불가

# ============================================================
# 메인 실행
# ============================================================
stats = {
    "item_type": Counter(),
    "work_class": Counter(),
    "work_type_major_std": Counter(),
    "location_category": Counter(),
    "location_space": Counter(),
}

modified_files = 0

for i in range(1, 107):
    pid = f"P{i:03d}"
    fpath = os.path.join(BASE, f"{pid}_judgment.json")
    if not os.path.exists(fpath):
        continue
    
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    changed = False
    
    for d in data.get("defect_items", []):
        # 1. item_type
        it = classify_item_type(d)
        d["item_type"] = it
        stats["item_type"][it] += 1
        changed = True
        
        # 2. work_class (공사분류 6개)
        current_wm = d.get("work_type_major", "")
        wc_name, wc_code = get_work_class(current_wm)
        if wc_name:
            d["work_class"] = wc_name
            d["work_class_code"] = wc_code
        else:
            d["work_class"] = None
            d["work_class_code"] = None
        stats["work_class"][wc_name or "미분류"] += 1
        
        # 3. 표준 대공종 매핑
        raw_wm = d.get("work_type_major_raw", current_wm)
        detail = d.get("work_type_detail", "")
        std_name, std_code = map_to_standard_work_type(raw_wm, detail)
        if std_name:
            d["work_type_standard"] = std_name
            d["work_type_standard_code"] = std_code
        stats["work_type_major_std"][std_name or "미분류"] += 1
        
        # 4. location_category 정제
        new_lc = fix_location_category_v3(d)
        d["location_category"] = new_lc
        stats["location_category"][new_lc or "N/A(비하자)"] += 1
        
        # 5. location_space
        ls = extract_location_space(d)
        d["location_space"] = ls
        stats["location_space"][ls or "N/A"] += 1
    
    with open(fpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    modified_files += 1

# 결과 리포트
print(f"수정된 파일: {modified_files}/106\n")

for var_name in ["item_type", "work_class", "work_type_major_std", "location_category", "location_space"]:
    counter = stats[var_name]
    total = sum(counter.values())
    print(f"--- {var_name} ({len(counter)}개, 총 {total}건) ---")
    for val, cnt in counter.most_common():
        pct = cnt / total * 100
        print(f"  {val:30s} {cnt:5d} ({pct:5.1f}%)")
    print()
