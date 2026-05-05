import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P013",
    "case_no": "2016가합4643",
    "case_name": "하자보수에 갈음하는 손해배상 등",
    "project_name": "당진롯데캐슬아파트",
    "location": "당진시 송악읍 반촌로 108(반촌리)",
    "total_units": 706,
    "total_buildings": 11,
    "use_approval_date": "2012-04-10",
    "lawsuit_date": "2016-01-12",
    "judgment_date": "2017-10-25",
    "court_name": "서울중앙지방법원",
    "court_division": "제19민사부"
  },
  "parties": [
    {
      "party_name": "당진롯데캐슬아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "강용만",
      "law_firm": "변호사 김남식 외",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9786
    },
    {
      "party_name": "아시아신탁 주식회사",
      "party_role": "피고_시행사",
      "representative": "배일규",
      "law_firm": "법무법인 민주",
      "construction_scope": "아파트 건축·분양 사업주체",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 민주",
      "construction_scope": "아파트 건축공사 시공",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증기관",
      "representative": "김선덕",
      "law_firm": "법무법인 민주",
      "construction_scope": "하자보수의무 보증",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "롯데건설 대위청구",
      "work_type_major": "기타",
      "work_type_detail": "시행사(아시아신탁)→시공사(롯데건설) 채권자대위 청구",
      "location_category": "전체",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "피고 아시아신탁(도급인) 무자력 미입증 → 채권자대위 보전 필요성 불인정 → 소 각하",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용19,20",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "천정슬라브 균열·누수균열",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "감정보완 결과 건식균열 재분류 → 하자보수비 감액(공용19: 5,479,107원, 공용20: 4,726,752원)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용47",
      "work_type_major": "마감",
      "work_type_detail": "각동 각부분 바닥 석재 균열/들뜸/수평불량",
      "location_category": "공용부분",
      "location_sub": "전체",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "감정보완: 화강석 물갈기 저렴 단가(33,000/m2) 적용 → 하자보수비 4,503,769원으로 감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용48",
      "work_type_major": "마감",
      "work_type_detail": "각동 각부분 바닥 타일 균열·파손/들뜸/오염",
      "location_category": "공용부분",
      "location_sub": "전체",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "타일 시공 부적절로 발생. 2014.3.20 하자보수 요청 이력(2년차 내). 주입공법 적용 불가 → 철거 후 재시공 타당",
        "secondary_causes": ["광범위 시공 타일 발생시기 정확 단정 곤란 → 전체 인정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용78",
      "work_type_major": "설비",
      "work_type_detail": "단지내 각종 배관류 파손·누수(회랑 기둥 배수관 동파)",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "동결가능성 있는 부분에 보온 없이 배관 → 동파 발생. 미관 지장, 보행자 낙상 우려",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용85",
      "work_type_major": "소방",
      "work_type_detail": "지하주차장 소화전함 돌출시공(보호시설 미설치)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계도서에 보호대 설치 지시 없으나, 충돌 위험 높고 보호가치 큰 소화전함 주변 충돌방지장치 필요. 감정인 판단 수용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용102",
      "work_type_major": "조경",
      "work_type_detail": "단지내 목재데크(방부목) 파손/이격/변색",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "파손",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "2013.4.2, 2014.3.20 하자보수요청 이력 → 하자담보책임기간 내 발생 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용105,125",
      "work_type_major": "조경",
      "work_type_detail": "단지내 수목 고사 및 일부 미식재",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "고사",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "감정보완 수량 오류 수정 → 감액(공용105: 77,065,704원, 공용125: 61,895,523원). 고사 자체 시공상 하자 인정",
        "secondary_causes": ["유지관리 과실 확대 가능성은 책임제한에 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용121",
      "work_type_major": "마감",
      "work_type_detail": "지하주차장·부속실·지하각실 창호 인방 미시공",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "일부 U-블럭 인방 확인 → 수량 조정, 하자보수비 1,452,548원으로 감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용146,147,148",
      "work_type_major": "방수",
      "work_type_detail": "각동 옥상 지붕 바닥 도막방수 누락/축소시공(두께 2mm 미달)",
      "location_category": "공용부분",
      "location_sub": "옥탑",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "두께 부족으로 내구성 저하 인정. 일부 두꺼운 부분이 얇은 부분 방수성능 보완 불가",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용152~165,전유72~74",
      "work_type_major": "방수",
      "work_type_detail": "각 시멘트 액체방수 두께 부족(다수 항목)",
      "location_category": "공용부분+전유부분",
      "location_sub": "전체",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공시방서 벽 6~9mm/바닥 10~15mm 규정. 2013 개정 표준시방서 소급적용 불가. 내구성 저하 인정",
        "secondary_causes": ["두께와 성능 비례하지는 않으나 통상 수준 방수성능 위해 일정 두께 필요"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "공용149,150,163",
      "work_type_major": "마감",
      "work_type_detail": "각동 PD/AD 등 조적쌓기 불량(벽체 시멘트몰탈 두께 부족)",
      "location_category": "공용부분",
      "location_sub": "전체",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "감정보완: 산술평균 18.62mm ≥ 기준 18mm → 하자보수비 전액 삭제",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증서", "issuer": "주택도시보증공사", "beneficiary": "당진롯데캐슬아파트 입주자대표회의", "warranty_year": "1년차", "bond_period_start": "2012-04-10", "bond_period_end": "2013-04-09", "bond_amount": 328207737, "work_scope": "마감공사 등"},
    {"bond_type": "하자보수보증서", "issuer": "주택도시보증공사", "beneficiary": "당진롯데캐슬아파트 입주자대표회의", "warranty_year": "2년차", "bond_period_start": "2012-04-10", "bond_period_end": "2014-04-09", "bond_amount": 820519334, "work_scope": "대지조성공사 등"},
    {"bond_type": "하자보수보증서", "issuer": "주택도시보증공사", "beneficiary": "당진롯데캐슬아파트 입주자대표회의", "warranty_year": "3년차", "bond_period_start": "2012-04-10", "bond_period_end": "2015-04-09", "bond_amount": 656415467, "work_scope": "지정 및 기초 등"},
    {"bond_type": "하자보수보증서", "issuer": "주택도시보증공사", "beneficiary": "당진롯데캐슬아파트 입주자대표회의", "warranty_year": "4년차", "bond_period_start": "2012-04-10", "bond_period_end": "2016-04-09", "bond_amount": 492311600, "work_scope": "하자담보책임기간(4년)"},
    {"bond_type": "하자보수보증서", "issuer": "주택도시보증공사", "beneficiary": "당진롯데캐슬아파트 입주자대표회의", "warranty_year": "5년차", "bond_period_start": "2012-04-10", "bond_period_end": "2017-04-09", "bond_amount": 492311600, "work_scope": "보, 바닥, 지붕"},
    {"bond_type": "하자보수보증서", "issuer": "주택도시보증공사", "beneficiary": "당진롯데캐슬아파트 입주자대표회의", "warranty_year": "10년차", "bond_period_start": "2012-04-10", "bond_period_end": "2022-04-09", "bond_amount": 492311600, "work_scope": "기둥, 내력벽"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "아시아신탁 주식회사",
      "area_type": "공용부분(채권양도비율)+전유부분(채권양도세대)",
      "warranty_year": "전체(사용승인전+1~10년차)",
      "repair_cost_subtotal": 1994769468,
      "repair_cost_adjusted": 1952725738,
      "joint_liability_amount": 535543339,
      "final_liability_amount": 1464544303
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "사용승인후 1~10년차 하자(보증기간 내)",
      "warranty_year": "1년차~10년차",
      "repair_cost_subtotal": 728769468,
      "repair_cost_adjusted": 546433170,
      "joint_liability_amount": 535543339,
      "final_liability_amount": 546433170
    },
    {
      "responsible_party": "롯데건설 주식회사",
      "area_type": "시공사(채권자대위 각하)",
      "warranty_year": None,
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": 0
    }
  ],
  "metadata": {
    "total_defect_items_found": 12,
    "has_appendix_table": True,
    "appendix_pages": "15-20",
    "extraction_confidence": "high",
    "extraction_notes": "시행사(아시아신탁) 직접 책임, 시공사(롯데건설) 채권자대위 무자력 미입증으로 각하. 채권양도비율 97.86%. 책임제한 75%. 보증공사 공동 535,543,339원+단독 10,889,831원. 감정보완 통한 다수 항목 감액 반영. 조경수 고사 복합원인 인정(시공+환경+유지관리). 액체방수 두께 부족 하자 인정(준공시방서 기준)."
  }
}

outpath = os.path.join('structured_v2', 'P013_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
