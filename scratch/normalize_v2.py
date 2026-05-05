"""
정규화 v2: 과도 축약 문제 수정
1. location_category: 3→6개 (공용+전유, 법리, 부대시설 분리)
2. work_type_major: 기타에서 법리 분리 → 12개
3. defect_type: 기타 축소 (들뜸→시공불량, 설계류→설계하자 등)
4. bond_type: bond_year 필드 추가
5. location_sub: 기타 축소 (도장, 미장, 설비 등 재분류)
"""
import json, os, sys, re
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# ============================================================
# 수정 함수들
# ============================================================

def fix_location_category(d):
    """3→6개: 공용+전유, 법리, 부대시설 분리"""
    raw = d.get("location_category_raw", d.get("location_category", ""))
    
    if not raw:
        return "기타"
    
    # 법리 (법적 쟁점 항목)
    if raw == "법리":
        return "법리"
    
    # 부대시설
    if raw in ("부대시설", "단지내"):
        return "부대시설"
    
    # 공용+전유 복합
    if ("공용" in raw and "전유" in raw) or ("전유" in raw and "공용" in raw):
        return "공용+전유"
    
    # 공용부분
    if "공용" in raw:
        return "공용부분"
    
    # 전유부분
    if "전유" in raw:
        return "전유부분"
    
    return "기타"


def fix_work_type_major(d):
    """기타에서 법리 분리 → 12개"""
    raw = d.get("work_type_major_raw", d.get("work_type_major", ""))
    current = d.get("work_type_major", "")
    
    if not raw:
        return current
    
    # 법리/벽리 → 법리
    if raw in ("벽리", "법리") or raw.startswith("벽리"):
        return "법리"
    
    # 나머지는 기존 정규화 유지
    return current


def fix_defect_type(d):
    """기타 축소"""
    raw = d.get("defect_type_raw", d.get("defect_type", ""))
    current = d.get("defect_type", "")
    
    if current != "기타" or not raw:
        return current
    
    # 기타에서 꺼내야 할 것들
    if raw in ("들뜸",):
        return "시공불량"
    if raw in ("설계불량", "설계", "설계상 하자"):
        return "설계하자"
    if raw in ("설계변경",):
        return "변경시공"
    if raw in ("사양불량",):
        return "자재불량"
    if raw in ("제척기간", "비용산정", "간접비", "보수비산정"):
        return "법리/비용"
    
    return "기타"


def fix_location_sub(d):
    """기타 축소: 분류 가능 항목 재매핑"""
    raw = d.get("location_sub_raw", d.get("location_sub", ""))
    current = d.get("location_sub", "")
    
    if current != "기타" or not raw:
        return current
    
    # 기타에서 꺼내야 할 것들
    r = raw.strip()
    
    # 법리/비용 관련
    legal_keywords = ["제척기간", "설계기간", "보수비", "산정기준", "하자산정", "단가비용",
                       "시공사 직접", "직접책임", "시공사 면책", "보증", "채권양도",
                       "집합건물", "본안항변", "회생절차", "위탁종료", "부가가치세",
                       "법리", "법규", "쟁점", "판시", "피고", "당사자"]
    for kw in legal_keywords:
        if kw in r:
            return "법리/비용"
    
    # 마감 관련
    if r in ("미장", "도장", "타일", "뿜칠", "마감", "창호"):
        return "마감상세"
    if "미장" in r or "도장" in r or "타일" in r:
        return "마감상세"
    
    # 설비 관련
    if r in ("설비", "배관", "전기설비") or "설비" in r or "배관" in r:
        return "기계/전기실"
    
    # 구조체
    if r in ("구조체", "벽체", "천정", "바닥", "슬래브"):
        return "구조체"
    if "벽체" in r or "천정" in r or "슬래브" in r:
        return "구조체"
    
    # 균열
    if "균열" in r:
        return "외벽"
    
    # 단열
    if "단열" in r:
        return "단열"
    
    # 통신/네트워크
    if "통신" in r or "네트워크" in r or "홈넷" in r:
        return "기계/전기실"
    
    return "기타"


def fix_bond_type_add_year(b):
    """bond_year 필드 추가"""
    raw = b.get("bond_type_raw", b.get("bond_type", ""))
    
    # 연차 추출: (N년) 또는 (N년차) 패턴
    m = re.search(r'(\d+)년', raw)
    if m:
        b["bond_year"] = int(m.group(1))
    
    # 공종 범위 추출: (N년/공종설명) 패턴
    m2 = re.search(r'\d+년[/차]?\s*[,)]?\s*(.+?)\s*\)', raw)
    if m2:
        scope = m2.group(1).strip()
        if scope and not scope.isdigit():
            b["bond_scope"] = scope
    
    # 시공사 구분: _롯데, _태영 등
    m3 = re.search(r'_(.+?)\(', raw)
    if m3:
        b["bond_contractor"] = m3.group(1)
    
    # 블록 구분
    if "4블록합산" in raw:
        b["bond_note"] = "4블록합산"


# ============================================================
# 메인 실행
# ============================================================
stats = {
    "location_category": Counter(),
    "work_type_major": Counter(),
    "defect_type": Counter(),
    "location_sub": Counter(),
    "bond_year_added": 0,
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
        # location_category 수정
        new_lc = fix_location_category(d)
        if new_lc != d.get("location_category"):
            d["location_category"] = new_lc
            changed = True
        stats["location_category"][new_lc] += 1
        
        # work_type_major 수정
        new_wm = fix_work_type_major(d)
        if new_wm != d.get("work_type_major"):
            d["work_type_major"] = new_wm
            changed = True
        stats["work_type_major"][new_wm] += 1
        
        # defect_type 수정
        raw_dt = d.get("defect_type_raw", d.get("defect_type", ""))
        if raw_dt:
            new_dt = fix_defect_type(d)
            if new_dt != d.get("defect_type"):
                d["defect_type"] = new_dt
                changed = True
            stats["defect_type"][new_dt] += 1
        
        # location_sub 수정
        new_ls = fix_location_sub(d)
        if new_ls != d.get("location_sub"):
            d["location_sub"] = new_ls
            changed = True
        stats["location_sub"][new_ls] += 1
    
    # bond_type에 bond_year 추가
    for b in data.get("warranty_bonds", []):
        if "bond_year" not in b:
            fix_bond_type_add_year(b)
            if "bond_year" in b:
                stats["bond_year_added"] += 1
                changed = True
    
    if changed:
        with open(fpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        modified_files += 1

# 결과 리포트
print(f"수정된 파일: {modified_files}/106")
print()

for var_name in ["location_category", "work_type_major", "defect_type", "location_sub"]:
    counter = stats[var_name]
    total = sum(counter.values())
    print(f"--- {var_name} ({len(counter)}개 카테고리, 총 {total}건) ---")
    for val, cnt in counter.most_common():
        pct = cnt / total * 100
        print(f"  {val:25s} {cnt:5d} ({pct:5.1f}%)")
    print()

print(f"bond_year 추가: {stats['bond_year_added']}건")
