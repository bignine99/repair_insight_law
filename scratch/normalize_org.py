"""
조직 정보 정규화
1. party_name → contractor_group (시공사 그룹화)
2. law_firm → firm_name (법무법인명 분리)
3. court_name 통합 (지원→본원, 2심 통합)
"""
import json, os, sys, re
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# ============================================================
# 1. 시공사 그룹 매핑
# ============================================================
CONTRACTOR_GROUPS = {
    "롯데건설": ["롯데건설", "롯데"],
    "대림산업": ["대림산업", "대림", "DL이앤씨", "디엘이앤씨"],
    "태영건설": ["태영건설", "태영"],
    "포스코건설": ["포스코건설", "포스코이앤씨", "포스코"],
    "현대산업개발": ["현대산업개발", "현대산업", "HDC현대"],
    "대우건설": ["대우건설", "대우"],
    "GS건설": ["GS건설", "지에스건설", "지에스"],
    "SK건설": ["SK건설", "에스케이건설", "SK에코플랜트"],
    "삼성물산": ["삼성물산", "삼성"],
    "코오롱글로벌": ["코오롱글로벌", "코오롱"],
    "계룡건설": ["계룡건설", "계룡"],
    "쌍용건설": ["쌍용건설", "쌍용"],
    "금호건설": ["금호건설", "금호"],
    "한양건설": ["한양건설", "한양"],
    "중흥건설": ["중흥건설", "중흥"],
    "한화건설": ["한화건설", "한화"],
    "동부건설": ["동부건설", "동부"],
    "한신공영": ["한신공영", "한신"],
    "두산건설": ["두산건설", "두산"],
    "현대건설": ["현대건설"],
    "호반건설": ["호반건설", "호반"],
    "우미건설": ["우미건설", "우미"],
    "동원개발": ["동원개발", "동원"],
    "벽산건설": ["벽산건설", "벽산"],
    "경남기업": ["경남기업", "경남"],
    "반도건설": ["반도건설", "반도"],
    "한라건설": ["한라건설", "한라"],
    "동광건설": ["동광건설", "동광"],
    "서희건설": ["서희건설", "서희"],
    "이수건설": ["이수건설", "이수"],
    "고려개발": ["고려개발"],
    "극동건설": ["극동건설", "극동"],
    "남광건설": ["남광건설", "남광"],
    "대보건설": ["대보건설", "대보"],
    "일성건설": ["일성건설", "일성"],
    "진흥기업": ["진흥기업"],
    "한일건설": ["한일건설"],
    "효성건설": ["효성건설", "효성"],
}

# 보증사 그룹
GUARANTOR_GROUPS = {
    "주택도시보증공사": ["주택도시보증공사", "HUG", "주택보증"],
    "건설공제조합": ["건설공제조합"],
    "서울보증보험": ["서울보증보험"],
    "SGI서울보증": ["SGI서울보증", "SGI"],
    "한국주택금융공사": ["한국주택금융공사"],
}

# 분양자 유형
DEVELOPER_TYPES = {
    "재개발조합": ["재개발", "정비사업", "주택재건축"],
    "재건축조합": ["재건축"],
    "LH": ["LH", "한국토지주택공사", "대한주택공사"],
    "SH": ["SH", "서울주택도시공사"],
    "도시공사": ["도시공사", "도시개발공사"],
    "민간시행사": [],  # default for 시행사/분양자
}

def get_contractor_group(name):
    for group, keywords in CONTRACTOR_GROUPS.items():
        for kw in keywords:
            if kw in name:
                return group
    return None

def get_guarantor_group(name):
    for group, keywords in GUARANTOR_GROUPS.items():
        for kw in keywords:
            if kw in name:
                return group
    return None

def get_developer_type(name):
    for dtype, keywords in DEVELOPER_TYPES.items():
        for kw in keywords:
            if kw in name:
                return dtype
    if "조합" in name:
        return "재개발조합"
    if "신탁" in name:
        return "신탁사"
    return "민간시행사"

# ============================================================
# 2. 법무법인 분리
# ============================================================
def extract_firm_name(law_firm_str):
    if not law_firm_str:
        return None
    
    s = law_firm_str.strip()
    
    # "법무법인 XXX" 또는 "법무법인(유한) XXX" 패턴
    m = re.match(r'법무법인\s*(?:\(유한\)\s*)?(\S+)', s)
    if m:
        return m.group(1)
    
    # "변호사 XXX" 패턴 (개인)
    m2 = re.match(r'변호사\s+(\S+)', s)
    if m2:
        return "개인변호사"
    
    # "법률사무소 XXX"
    m3 = re.match(r'법률사무소\s+(\S+)', s)
    if m3:
        return m3.group(1)
    
    return s[:10]  # fallback

# ============================================================
# 3. 법원 통합
# ============================================================
def normalize_court(court_name):
    if not court_name:
        return None
    
    c = court_name.strip()
    
    # (2심), 2심 제거
    c = re.sub(r'\s*\(?2심\)?\s*', '', c).strip()
    
    # 지원 → 본원
    # "XXX지방법원 YYY지원" → "XXX지방법원"
    m = re.match(r'(.+지방법원)\s+\S+지원', c)
    if m:
        return m.group(1)
    
    return c

# ============================================================
# 메인 실행
# ============================================================
stats = {
    "contractor_group": Counter(),
    "guarantor_group": Counter(),
    "developer_type": Counter(),
    "firm_name": Counter(),
    "court_normalized": Counter(),
    "party_role": Counter(),
}

for i in range(1, 107):
    fpath = os.path.join(BASE, f"P{i:03d}_judgment.json")
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    changed = False
    
    # parties 정규화
    for p in data.get("parties", []):
        role = p.get("party_role", "")
        name = p.get("party_name", "")
        
        # 시공사 그룹
        if "시공" in role:
            grp = get_contractor_group(name)
            if grp:
                p["contractor_group"] = grp
                changed = True
            stats["contractor_group"][grp or "기타시공사"] += 1
        
        # 보증사 그룹
        if "보증" in role:
            grp = get_guarantor_group(name)
            if grp:
                p["guarantor_group"] = grp
                changed = True
            stats["guarantor_group"][grp or "기타보증사"] += 1
        
        # 분양자 유형
        if "분양" in role or "사업주체" in role or "시행" in role:
            dtype = get_developer_type(name)
            p["developer_type"] = dtype
            changed = True
            stats["developer_type"][dtype] += 1
        
        # 법무법인 분리
        lf = p.get("law_firm", "")
        if lf:
            fn = extract_firm_name(lf)
            if fn:
                p["firm_name"] = fn
                changed = True
            stats["firm_name"][fn or "미분류"] += 1
        
        stats["party_role"][role] += 1
    
    # court_name 통합
    proj = data.get("project", {})
    cn = proj.get("court_name", "")
    if cn:
        norm = normalize_court(cn)
        if norm != cn:
            proj["court_name_raw"] = cn
            proj["court_name"] = norm
            changed = True
        stats["court_normalized"][norm] += 1
    
    if changed:
        with open(fpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

# 결과
for var_name, counter in stats.items():
    total = sum(counter.values())
    print(f"--- {var_name} ({len(counter)}개, 총 {total}건) ---")
    for val, cnt in counter.most_common(30):
        print(f"  {val:35s} {cnt:5d}")
    if len(counter) > 30:
        print(f"  ... 외 {len(counter)-30}개")
    print()
