import json, os

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

p060 = {
    "project": {
        "project_id": "P060",
        "case_no": "2019가합583321",
        "case_name": "손해배상(기)",
        "project_name": "판교알파리움2단지",
        "location": "성남시 분당구 판교역로 145(백현동)",
        "total_units": 514,
        "total_buildings": 5,
        "use_approval_date": "2015-11-24",
        "lawsuit_date": "2019-12-12",
        "judgment_date": "2022-01-21",
        "court_name": "서울중앙지방법원",
        "court_division": "제34민사부"
    },
    "parties": [
        {
            "party_name": "판교알파리움2단지입주자대표회의",
            "party_role": "원고",
            "representative": "신영인(회장)",
            "law_firm": "법무법인 해강(담당변호사 우지연, 김찬양)",
            "construction_scope": None,
            "liability_ratio": None,
            "area_assignment_ratio": None
        },
        {
            "party_name": "주식회사 알파돔시티",
            "party_role": "피고_분양자(시행사)",
            "representative": "박응한(대표이사)",
            "law_firm": "법무법인 세줄(담당변호사 강현준 외 4인)",
            "construction_scope": "사업주체/분양자. 414억 종합부가가치세 부과 등 다수 부동산 소유→충분한 자력→무자력 인정 불가",
            "liability_ratio": 0.80,
            "area_assignment_ratio": None
        },
        {
            "party_name": "롯데건설 외 5개사(공동시공사)",
            "party_role": "피고_시공사(각하/기각)",
            "representative": "롯데건설·두산건설·GS건설·SK에코플랜트·서희건설·모아종합건설",
            "law_firm": "법무법인 민주(담당변호사 허반석)",
            "construction_scope": "6개 공동시공사. (1)주위적 청구(채권자대위): 알파돔시티 무자력 미증명→소 각하, (2)예비적 청구(집합건물법§9③): 구 집합건물법 적용+개정법 요건 미충족→기각",
            "liability_ratio": None,
            "area_assignment_ratio": None
        },
        {
            "party_name": "주택도시보증공사",
            "party_role": "피고_보증",
            "representative": "이재광(사장)",
            "law_firm": "법무법인 민주(담당변호사 허반석)",
            "construction_scope": "하자보수보증(1/2/3/4/5/10년). 보증금합계 3,584,735,111원→사용승인 후 하자 보증. 책임제한 80%",
            "liability_ratio": 0.80,
            "area_assignment_ratio": None
        }
    ],
    "defect_items": [
        {
            "defect_id": "채권자대위_무자력_미증명",
            "work_type_major": "기타",
            "work_type_detail": "원고→공동시공사 주위적 청구(채권자대위). 법원: 알파돔시티 자력 충분(2017~2019 종합부가가치세 부과 6,908M, 세금 체납 없음)→보전 필요성 부정→소 각하",
            "location_category": "법리",
            "location_sub": "채권자대위",
            "defect_type": "기타",
            "warranty_year": "전체",
            "judgment_result": "REJECTED",
            "cause_profile": {
                "primary_cause": "알파돔시티 무자력 미증명→채권자대위 부적법",
                "secondary_causes": ["분당세무서 과세정보: 다수 부동산 소유", "세금 체납 없음"],
                "liability_limit_applied": False,
                "liability_ratio": None
            }
        },
        {
            "defect_id": "구집합건물법_적용",
            "work_type_major": "기타",
            "work_type_detail": "예비적 청구(집합건물법§9③). 법원: 이 사건 아파트에는 구 집합건물법 적용→개정 집합건물법 요건(회생/파산/해산/무자력) 미충족→공동시공사 직접 책임 부정",
            "location_category": "법리",
            "location_sub": "집합건물법",
            "defect_type": "기타",
            "warranty_year": "전체",
            "judgment_result": "REJECTED",
            "cause_profile": {
                "primary_cause": "구 집합건물법 적용→시공사 직접 책임 요건 미충족",
                "secondary_causes": ["개정법 시행 전 건축물"],
                "liability_limit_applied": False,
                "liability_ratio": None
            }
        }
    ],
    "warranty_bonds": [
        {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 512105015, "coverage_period": "2015.11.23~2016.11.22", "judgment_amount": 56704888, "status": "하자70M×80%=56M<보증금512M"},
        {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1280262540, "coverage_period": "2015.11.23~2017.11.22", "judgment_amount": 115361676, "status": "하자144M×80%=115M<보증금1,280M"},
        {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1024210031, "coverage_period": "2015.11.23~2018.11.22", "judgment_amount": 614716, "status": "하자0.76M×80%=0.61M<보증금1,024M"},
        {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 768157525, "coverage_period": "2015.11.23~2019.11.22", "judgment_amount": 48264, "status": "하자0.06M×80%=0.04M<보증금768M"},
        {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 768157525, "coverage_period": "2015.11.23~2020.11.22", "judgment_amount": 60584936, "status": "하자75M×80%=60M<보증금768M"},
        {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 768157525, "coverage_period": "2015.11.23~2025.11.22", "judgment_amount": 143712772, "status": "하자179M×80%=143M<보증금768M"}
    ],
    "liability_aggregation": [
        {
            "responsible_party": "알파돔시티(분양자/시행사)",
            "area_type": "채권양도세대(3차 514세대 중 양도분)",
            "warranty_year": "전체",
            "repair_cost_subtotal": 1245344993,
            "repair_cost_adjusted": 1147991198,
            "joint_liability_amount": None,
            "final_liability_amount": 921972307,
            "notes": "공용653M+전유494M=1,147M(채권양도비율 반영)+안전관리비5M→921,972,307원(×80%). 1차: 913,068,981원(2020.1.29~), 2차: 7,584,776원(2020.3.6~), 3차: 1,318,550원. 상법 연6%→판결선고일 후 연12%"
        },
        {
            "responsible_party": "주택도시보증공사(보증)",
            "area_type": "사용승인 후 하자",
            "warranty_year": "1~10년차",
            "repair_cost_subtotal": None,
            "repair_cost_adjusted": None,
            "joint_liability_amount": 346694502,
            "final_liability_amount": 378636791,
            "notes": "합계378M(1년56M+2년115M+3년0.61M+4년0.04M+5년60M+10년143M). 공동346M(알파돔시티와)+단독31M. 중첩관계: 동일 하자 보수 목적→일방 지급 시 타방 소멸(대법원 2012다107662)"
        }
    ],
    "metadata": {
        "total_defect_items_found": 2,
        "has_appendix_table": True,
        "appendix_pages": "별지1(공용부분 하자목록별 집계표 27~37페이지), 별지2(전유부분 하자목록별 집계표)",
        "extraction_confidence": "high",
        "extraction_notes": "37페이지 전체 추출. 주요 판시: (1)분양자 알파돔시티 단독 책임(6개 공동시공사 전부 각하/기각), (2)채권자대위 부적법(알파돔시티 무자력 미증명: 6,908M 세금 부과+체납 없음), (3)구 집합건물법 적용→시공사 직접 책임 불가, (4)보증공사: 사용승인 후 하자 378M 인용, (5)알파돔시티와 보증공사 중첩관계(공동 346M, 단독 31M), (6)보증채권자 변경(성남시장→입주자대표회의), (7)5개동 514세대 대규모 판교 단지, (8)책임제한 80%"
    }
}

with open(os.path.join(BASE, "P060_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(p060, f, ensure_ascii=False, indent=2)
print("P060 saved successfully")
