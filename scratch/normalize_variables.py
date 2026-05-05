"""
P001~P106 JSON v3.0 변수 정규화 스크립트
- 원본 보존 (_raw 접미사) + 표준 카테고리 매핑
- 8개 변수 정규화: party_role, judgment_result, work_type_major, 
  warranty_year, location_category, location_sub, bond_type, defect_type
"""
import json, os, sys, re, shutil
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# ============================================================
# 1. party_role 매핑 (155 → 7)
# ============================================================
def normalize_party_role(raw):
    if not raw:
        return "기타"
    r = raw.strip()
    
    # 원고 계열
    if r.startswith("원고") or "채권양도" in r or "입주자" in r:
        return "원고"
    
    # 보증 계열 (보증을 시공보다 먼저 체크)
    if any(k in r for k in ["보증", "보험", "보증공사", "보증기관"]):
        if "시공" in r:
            return "피고_시공사"  # 보증/시공사 → 시공사
        return "피고_보증사"
    
    # 시행겸시공 / 분양겸시공
    if ("시행" in r and "시공" in r) or ("분양" in r and "시공" in r and "겸" in r):
        return "피고_시공겸분양"
    if "겸업" in r or "겸시공" in r:
        return "피고_시공겸분양"
    
    # 시공사 계열
    if "시공" in r:
        return "피고_시공사"
    
    # 분양자/사업주체/시행사 계열
    if any(k in r for k in ["분양", "사업주체", "시행", "발주", "지자체", "도시공사", "LH", "도공"]):
        return "피고_분양자"
    
    # 비소송당사자
    if "비소송" in r or "비당사자" in r:
        return "피고_기타"
    
    # 피고 일반
    if r.startswith("피고"):
        return "피고_기타"
    
    return "기타"

# ============================================================
# 2. judgment_result 매핑 (39 → 5)
# ============================================================
def normalize_judgment_result(raw):
    if not raw:
        return "기타"
    r = raw.strip().upper()
    
    if r.startswith("ACCEPTED") or r == "ACCEPTED_INCREASED":
        return "ACCEPTED"
    if r.startswith("REJECTED") or r == "REJECTED_DESIGN" or r == "REJECTED_EXPIRED" or r == "REJECTED_STATUTE_OF_LIMITATIONS":
        return "REJECTED"
    if r.startswith("PARTIAL") or r == "PARTIALLY_ACCEPTED":
        return "PARTIAL"
    if r.startswith("EXCLUDED") or r == "DISMISSED":
        return "EXCLUDED"
    if r == "OFFSET_EXTINGUISHED":
        return "OFFSET"
    if r == "RECLASSIFIED":
        return "EXCLUDED"
    
    # 한글 값
    raw_lower = raw.strip()
    if "인용" in raw_lower or "채택" in raw_lower:
        return "ACCEPTED"
    if "기각" in raw_lower or "배척" in raw_lower:
        return "REJECTED"
    if "일부" in raw_lower:
        return "PARTIAL"
    if "제외" in raw_lower or "각하" in raw_lower:
        return "EXCLUDED"
    
    return "기타"

# ============================================================
# 3. work_type_major 매핑 (48 → 12)
# ============================================================
def normalize_work_type_major(raw):
    if not raw:
        return "기타"
    r = raw.strip()
    
    # 슬래시 복합 → 앞부분만 취함 (Option A)
    base = r.split("/")[0].strip()
    
    mapping = {
        "마감": "마감",
        "방수": "방수",
        "벽리": "벽리",
        "기계": "기계설비",
        "기계설비": "기계설비",
        "조경": "조경",
        "철근콘크리트": "철근콘크리트",
        "건축": "건축",
        "토목": "토목",
        "전기": "전기",
        "단열": "단열",
        "소방": "소방",
        "잡호": "기타",
        "간접비": "기타",
        "공통": "기타",
        "구조": "건축",
        "도장": "마감",
        "미장": "마감",
        "창호": "마감",
        "타일": "마감",
        "방화": "건축",
        "설비": "기계설비",
        "통신": "전기",
        "배수": "방수",
    }
    
    if base in mapping:
        return mapping[base]
    
    # 기계(비용) 등 괄호 처리
    base_clean = re.sub(r'\(.*?\)', '', base).strip()
    if base_clean in mapping:
        return mapping[base_clean]
    
    return "기타"

# ============================================================
# 4. warranty_year 매핑 (36 → 9)
# ============================================================
def normalize_warranty_year(raw):
    if not raw:
        return "해당없음"
    r = raw.strip()
    
    # 범위형 → 상위 연차 (Option A)
    range_map = {
        "1~3년차": "3년차",
        "1∼3년차": "3년차",
        "2~3년차": "3년차",
        "2~5년차": "5년차",
        "2~10년차": "10년차",
        "3~10년차": "10년차",
        "3년차~10년차": "10년차",
        "5~10년차": "10년차",
        "4년차~5년차": "5년차",
        "1+4년차": "4년차",
        "5년차/10년차": "10년차",
        "3년차/5년차": "5년차",
        "1년차~3년차": "3년차",
    }
    if r in range_map:
        return range_map[r]
    
    # 단순 매핑
    simple_map = {
        "사용승인전": "사용검사전",
        "사용검사전": "사용검사전",
        "사용검사 전": "사용검사전",
        "사용검사전 다시효": "사용검사전",
        "사용검사후": "미시효",
        "사용승인후": "미시효",
        "사용검사 후": "미시효",
        "사용승인전/2년차": "2년차",
        "2년차/사용승인전": "2년차",
        "미시효": "미시효",
        "변경시효": "미시효",
        "미시효/변경시효": "미시효",
        "전체": "해당없음",
        "해당없음": "해당없음",
        "종합": "해당없음",
        "기타": "해당없음",
        "기계": "해당없음",
        "다수": "해당없음",
        "착공이전 설비": "사용검사전",
        "긴급보수": "해당없음",
        "하자보수비 산정": "해당없음",
        "설계기간": "사용검사전",
    }
    if r in simple_map:
        return simple_map[r]
    
    # N년차 패턴
    m = re.match(r'(\d+)년차', r)
    if m:
        n = int(m.group(1))
        if n <= 1: return "1년차"
        if n <= 2: return "2년차"
        if n <= 3: return "3년차"
        if n <= 4: return "4년차"
        if n <= 5: return "5년차"
        return "10년차"
    
    return "해당없음"

# ============================================================
# 5. location_category 매핑 (17 → 4)
# ============================================================
def normalize_location_category(raw):
    if not raw:
        return "기타"
    r = raw.strip()
    
    if "벽리" in r:
        return "벽리"
    if "전유" in r and "공용" in r:
        return "공용부분"  # 공용+전유 → 공용으로 통합
    if "공용" in r:
        return "공용부분"
    if "전유" in r:
        return "전유부분"
    
    return "기타"

# ============================================================
# 6. location_sub 매핑 (257 → 15)
# ============================================================
def normalize_location_sub(raw):
    if not raw:
        return "기타"
    r = raw.strip()
    
    patterns = [
        (["세대", "내부", "거실", "방", "침실", "주방", "다용도"], "세대내부"),
        (["지하주차", "지하층", "지하 "], "지하주차장"),
        (["외벽", "외단", "외부벽"], "외벽"),
        (["옥상", "지붕", "옥탑"], "옥상"),
        (["복도", "계단", "코아"], "복도/계단실"),
        (["발코니", "베란다", "전면발코니"], "발코니"),
        (["조경", "식재", "수목", "단지내", "단지 내", "녹지"], "단지조경"),
        (["로비", "현관", "공용로비"], "공용로비"),
        (["기계실", "전기실", "기계설비", "펌프", "변전"], "기계/전기실"),
        (["EV", "엘리베이터", "승강기"], "엘리베이터"),
        (["관리동", "부대시설", "분양", "경비", "노인정", "방재"], "부대시설"),
        (["경사로", "주차경사"], "주차경사로"),
        (["지상주차", "지상 "], "지상주차장"),
        (["화장실", "욕실", "세면", "변기"], "화장실/욕실"),
        (["방수", "우수", "배수", "방수층"], "방수"),
        (["시공사 직접", "직접책임"], "시공사직접책임"),
        (["설계기간", "하자보수비", "산정기준", "하자산정", "보수비산정", "단가비용"], "하자산정기준"),
        (["건물 전체", "전체", "종합", "공통"], "전체"),
    ]
    
    for keywords, label in patterns:
        for kw in keywords:
            if kw in r:
                return label
    
    # 미시효/변경시효 관련
    if "미시효" in r or "변경시효" in r or "해당없음" in r or "해당 없음" in r:
        return "해당없음"
    
    return "기타"

# ============================================================
# 7. bond_type 매핑 (38 → 3)
# ============================================================
def normalize_bond_type(raw):
    if not raw:
        return "하자보수보증"
    r = raw.strip()
    
    if "보험" in r or "증권" in r:
        return "하자보증보험"
    if "공제" in r:
        return "공제조합보증"
    return "하자보수보증"

# ============================================================
# 8. defect_type 매핑 (41 → 10)
# ============================================================
def normalize_defect_type(raw):
    if not raw:
        return "미분류"
    r = raw.strip()
    
    mapping = {
        "부실시공": "시공불량",
        "시공불량": "시공불량",
        "미시공": "미시공",
        "변경시공": "변경시공",
        "균열": "균열",
        "누수": "누수",
        "결로": "결로",
        "고사": "고사",
        "규격불량": "규격불량",
        "자재불량": "자재불량",
        "제품불량": "자재불량",
        "사양불량": "자재불량",
        "기능불량": "시공불량",
        "위치불량": "시공불량",
        "설계하자": "설계하자",
        "설비": "시공불량",
        "벽리": "벽리",
        "방수": "누수",
        "파손": "시공불량",
        "침하": "시공불량",
        "마감": "시공불량",
        "조경": "고사",
        "단열": "시공불량",
        "보수비산정": "보수비산정",
        "하자산정기준": "보수비산정",
        "해당없음": "해당없음",
        "종합": "해당없음",
        "규격변경": "변경시공",
        "규격 변경": "변경시공",
        "기간 경과": "해당없음",
        "미시공/변경시공": "미시공",
    }
    
    if r in mapping:
        return mapping[r]
    
    # 부분 매칭
    if "시공" in r and "불량" in r:
        return "시공불량"
    if "미시공" in r:
        return "미시공"
    if "균열" in r:
        return "균열"
    if "누수" in r or "방수" in r:
        return "누수"
    
    return "기타"

# ============================================================
# 메인 실행: 모든 JSON 파일 정규화
# ============================================================
stats = {
    "party_role": Counter(),
    "judgment_result": Counter(),
    "work_type_major": Counter(),
    "warranty_year": Counter(),
    "location_category": Counter(),
    "location_sub": Counter(),
    "bond_type": Counter(),
    "defect_type": Counter(),
}

processed = 0
for i in range(1, 107):
    pid = f"P{i:03d}"
    fpath = os.path.join(BASE, f"{pid}_judgment.json")
    if not os.path.exists(fpath):
        print(f"[SKIP] {pid} - 파일 없음")
        continue
    
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    modified = False
    
    # parties 정규화
    for p in data.get("parties", []):
        raw = p.get("party_role", "")
        normalized = normalize_party_role(raw)
        if raw != normalized:
            p["party_role_raw"] = raw
            p["party_role"] = normalized
            modified = True
        stats["party_role"][normalized] += 1
    
    # defect_items 정규화
    for d in data.get("defect_items", []):
        # judgment_result
        raw_jr = d.get("judgment_result", "")
        norm_jr = normalize_judgment_result(raw_jr)
        if raw_jr != norm_jr:
            d["judgment_result_raw"] = raw_jr
            d["judgment_result"] = norm_jr
            modified = True
        stats["judgment_result"][norm_jr] += 1
        
        # work_type_major
        raw_wm = d.get("work_type_major", "")
        norm_wm = normalize_work_type_major(raw_wm)
        if raw_wm != norm_wm:
            d["work_type_major_raw"] = raw_wm
            d["work_type_major"] = norm_wm
            modified = True
        stats["work_type_major"][norm_wm] += 1
        
        # warranty_year
        raw_wy = d.get("warranty_year", "")
        norm_wy = normalize_warranty_year(raw_wy)
        if raw_wy != norm_wy:
            d["warranty_year_raw"] = raw_wy
            d["warranty_year"] = norm_wy
            modified = True
        stats["warranty_year"][norm_wy] += 1
        
        # location_category
        raw_lc = d.get("location_category", "")
        norm_lc = normalize_location_category(raw_lc)
        if raw_lc != norm_lc:
            d["location_category_raw"] = raw_lc
            d["location_category"] = norm_lc
            modified = True
        stats["location_category"][norm_lc] += 1
        
        # location_sub
        raw_ls = d.get("location_sub", "")
        norm_ls = normalize_location_sub(raw_ls)
        if raw_ls != norm_ls:
            d["location_sub_raw"] = raw_ls
            d["location_sub"] = norm_ls
            modified = True
        stats["location_sub"][norm_ls] += 1
        
        # defect_type (v1/v2만 존재)
        raw_dt = d.get("defect_type", "")
        if raw_dt:
            norm_dt = normalize_defect_type(raw_dt)
            if raw_dt != norm_dt:
                d["defect_type_raw"] = raw_dt
                d["defect_type"] = norm_dt
                modified = True
            stats["defect_type"][norm_dt] += 1
    
    # warranty_bonds 정규화
    for b in data.get("warranty_bonds", []):
        raw_bt = b.get("bond_type", "")
        norm_bt = normalize_bond_type(raw_bt)
        if raw_bt != norm_bt:
            b["bond_type_raw"] = raw_bt
            b["bond_type"] = norm_bt
            modified = True
        stats["bond_type"][norm_bt] += 1
    
    # 저장
    if modified:
        with open(fpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        processed += 1

# 결과 리포트
print(f"\n{'='*60}")
print(f"  정규화 완료: {processed}/106 파일 수정됨")
print(f"{'='*60}")

for var_name, counter in stats.items():
    print(f"\n--- {var_name} ({len(counter)}개 카테고리) ---")
    for val, cnt in counter.most_common():
        print(f"  {val:25s} {cnt:5d}")
