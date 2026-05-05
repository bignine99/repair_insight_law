import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P016",
    "case_no": "2016가합206936",
    "case_name": "하자보수에 갈음한 손해배상",
    "project_name": "율하리버파크뷰아파트",
    "location": "대구 동구",
    "total_units": 442,
    "total_buildings": 10,
    "use_approval_date": "2010-08-10",
    "lawsuit_date": "2016-10-12",
    "judgment_date": "2020-07-03",
    "court_name": "대구지방법원",
    "court_division": "제13민사부"
  },
  "parties": [
    {
      "party_name": "A 입주자대표회의(율하리버파크뷰)",
      "party_role": "원고",
      "representative": None,
      "law_firm": "변호사 김성근",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.989
    },
    {
      "party_name": "한국토지주택공사",
      "party_role": "피고_시행사",
      "representative": None,
      "law_firm": "변호사 송태석(복대리 심은규)",
      "construction_scope": "아파트 건축·분양 사업주체",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    },
    {
      "party_name": "B 주식회사(금호건설)",
      "party_role": "피고보조참가인_시공사",
      "representative": None,
      "law_firm": None,
      "construction_scope": "엘리베이터 공사 하도급",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "스프링클러배관",
      "work_type_major": "설비",
      "work_type_detail": "스프링클러 배관(동관) 설계불량 - 전 세대 배관 전체 스테인리스 강관 교체(2,459,390,018원)",
      "location_category": "공용부분",
      "location_sub": "세대내부/전체동",
      "defect_type": "설계불량",
      "warranty_year": "3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "물 정체환경 스프링클러에 동관 사용 → 공식부식(pitting corrosion) 발생. 56세대 59건 누수 확인, 비누수 세대에도 부식염 관찰. 전 세대 강관 교체 인정",
        "secondary_causes": ["동관M형 부적합 설계", "감정 후에도 누수 세대 지속 증가", "에어샌딩 공법 불인정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공용198-11",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "아파트 외벽 층이음부 건식균열 폭 0.3mm 미만(충전식 보수)",
      "location_category": "공용부분",
      "location_sub": "외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "서울중앙지법 건설감정실무에 따라 균열폭 무관 충전식 공법 적용. 표면처리공법은 구조적 안전성 보완 불가",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공용125/전유59-3,4",
      "work_type_major": "마감",
      "work_type_detail": "관리동 결로 마감재 오염 및 세대 발코니 벽체·천장 결로·곰팡이",
      "location_category": "공용부분/전유부분",
      "location_sub": "관리동/세대내부",
      "defect_type": "결로",
      "warranty_year": "3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "환기·단열 기능 불충분 설계·시공. 사용상 과실만으로 발생 불가 → 하자 인정",
        "secondary_causes": ["입주자 사용상 과실 기여 가능성 → 책임제한에 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "전유7",
      "work_type_major": "마감",
      "work_type_detail": "주방 싱크대 하부 마감재 미시공",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "싱크대 하부 분진·해충 서식 위험 → 기능상·안전상 하자. 에폭시페인트 2회칠 기준 보수비 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "전유18",
      "work_type_major": "마감",
      "work_type_detail": "세대 내 욕실 타일 뒷채움 부족 및 붙임 몰탈/시멘트 몰탈 부족시공",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "Y학회 건축기술지침 80%는 최소한의 기준. 100% 기준 하자보수비 산정 타당. 노무비 포함 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "전유52",
      "work_type_major": "마감",
      "work_type_detail": "욕실 거울 변색 오염·파손(교체 시공)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "부식",
      "warranty_year": "1년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "습윤환경 고려 시공 의무. 테두리 몰딩 보수는 일시적, 거울 교체가 근본 치유",
        "secondary_causes": ["입주자 관리상 과실 기여 가능성 → 책임제한에 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "전유9",
      "work_type_major": "설비",
      "work_type_detail": "세대 내 주방 싱크대 하부 온수 분배기 보온재 일부 미시공",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "시방서에 명시, 사용승인도면 미기재는 미시공 지시 아님. 보온 기능상 지장 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "한국토지주택공사",
      "area_type": "공용부분(채권양도비율 98.9%)+전유부분(437세대)+스프링클러(전세대)",
      "warranty_year": "전체(사용승인전+1~10년차)",
      "repair_cost_subtotal": 4006086260,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": 2403651756
    }
  ],
  "metadata": {
    "total_defect_items_found": 7,
    "has_appendix_table": True,
    "appendix_pages": "30-124",
    "extraction_confidence": "high",
    "extraction_notes": "LH(한국토지주택공사) 시행, 금호건설 보조참가(EV공사 하도급). 당사자명 익명 처리(A아파트, B주식회사). 채권양도세대 437세대(98.9%), 9차에 걸쳐 양도통지. 책임제한 60%. 스프링클러 배관 동관 설계불량이 최대 쟁점 - 전 세대 스테인리스 강관 교체 인정(2,459,390,018원). 하자보수종결합의 효력 부인(적법한 처분권한 결여). 소멸시효 5년 주장 배척(법정책임으로 10년). 산업안전관리비 5,349,000원 별도 포함. 지연이율 연12%(소촉법 개정 반영)."
  }
}

outpath = os.path.join('structured_v2', 'P016_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
