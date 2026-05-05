import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P015",
    "case_no": "2016가합101505",
    "case_name": "하자보수금 등",
    "project_name": "첫마을7단지래미안아파트",
    "location": "세종특별자치시 나리로 38(한솔동)",
    "total_units": 1328,
    "total_buildings": 13,
    "use_approval_date": "2012-06-08",
    "lawsuit_date": "2016-04-07",
    "judgment_date": "2019-07-10",
    "court_name": "대전지방법원",
    "court_division": "제13민사부"
  },
  "parties": [
    {
      "party_name": "첫마을7단지래미안아파트입주자대표회의",
      "party_role": "원고",
      "representative": "김창구",
      "law_firm": "법무법인 산하",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.961981
    },
    {
      "party_name": "한국토지주택공사",
      "party_role": "피고_시행사",
      "representative": "변창흠",
      "law_firm": "법무법인 화인",
      "construction_scope": "아파트 신축·분양 사업주체",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 태영건설",
      "party_role": "피고보조참가인_시공사",
      "representative": "이재규, 윤석민",
      "law_firm": "법무법인 우면",
      "construction_scope": "신축공사 도급 시공사",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "삼성물산 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "최치훈",
      "law_firm": "법무법인 우면",
      "construction_scope": "신축공사 도급 시공사",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "금호산업 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "서재환",
      "law_firm": "법무법인 우면",
      "construction_scope": "신축공사 도급 시공사",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "공용추가(스프링클러)",
      "work_type_major": "설비",
      "work_type_detail": "스프링클러 배관(동관M형) 설계 부적합 - 전체 철거 후 강관 재시공",
      "location_category": "공용부분",
      "location_sub": "세대내부/전체동",
      "defect_type": "설계불량",
      "warranty_year": "3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "스프링클러 배관에 부적합한 동관M형 사용(설계상 과실). 물 정체 환경에서 공식부식 발생. 에어샌딩 갱생공법 불인정, 전체 철거 후 강관 재시공 인정",
        "secondary_causes": ["누수 세대 지속 증가(19→125→240세대)", "비누수 세대에도 부식 진행 중"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용1-11,1-12,2-27,2-28",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "아파트·옥탑 층이음부 건식균열(0.3mm 미만/이상, 충전식 공법)",
      "location_category": "공용부분",
      "location_sub": "외벽/옥탑",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "0.3mm 미만 균열도 내구성 저하·빗물침투 위험 있어 하자 인정. 충전식 공법 적용 타당",
        "secondary_causes": ["서울중앙지법 건설감정실무 기준 균열폭 무관 충전식 보수"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용5-18",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "지하주차장·지하부속실 바닥 건식균열(0.3mm 미만)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "균열",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 현장조사 확인, 시공상 하자 인정. 차량 진동에 의한 균열 확대 가능성은 책임제한에 반영",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용76",
      "work_type_major": "조경",
      "work_type_detail": "단지 내 조경수 고사 및 활착불량(이 사건 수목 53주 제외)",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "고사",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "하자종료합의서(2014.6.8) 이후 신규 확인된 53주는 담보책임기간(2년) 도과로 제외. 나머지 39,414,719원만 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용87",
      "work_type_major": "마감",
      "work_type_detail": "각 동 옥상 바닥 신축줄눈 규격 변경시공 및 일부 미시공",
      "location_category": "공용부분",
      "location_sub": "옥탑",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "변경시공 인정되나 기능상·미관상·안전상 지장 초래 정도 아님 → 하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용90,115",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "ELEV.기계실/지하저수조 바닥 무근콘크리트 두께 부족시공(레미콘 단가 감액)",
      "location_category": "공용부분",
      "location_sub": "기계실/지하",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "하자 인정하되 레미콘 규격 정정에 따라 보수비 감액(공용90: 6,323,664원, 공용115: 1,146,196원)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용92-1",
      "work_type_major": "마감",
      "work_type_detail": "각 동 계단실 ELEV.HALL 건식PD 프레임 고정용 앙카 변경시공",
      "location_category": "공용부분",
      "location_sub": "계단실",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "현장조사 결과 공포 시공 확인, 시방서 기준 적합 → 하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용186",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "지하주차장 바닥 콘크리트 들뜸(소음발생) 등 시공불량(펌프차 붐타설 적용 감액)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "들뜸",
      "warranty_year": "5년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "하자 인정, 펌프차 붐타설 품셈 적용하여 보수비 30,409,740원으로 감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용200",
      "work_type_major": "방수",
      "work_type_detail": "방근시트 미시공",
      "location_category": "공용부분",
      "location_sub": "지하주차장상부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "사업승인 당시 법규·설계도면·시방서에 방근시트 시공 지시 없음. 실제 뿌리 침투 미확인 → 하자 불인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "전유25-4",
      "work_type_major": "설비",
      "work_type_detail": "세대 홈오토 시스템 작동불량(빌트인 가전 중 유일 하자 인정)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "기능불량",
      "warranty_year": "1년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "전체 세대의 약 13%(185세대)에서 공통 불량 발생, 출입보안시스템 연계 → 시공상 하자 인정",
        "secondary_causes": ["나머지 빌트인 가전(절수페달·TV·오븐·비데·렌지후드·가스렌지·음식물탈수기)은 불인정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "전유8-3,8-4",
      "work_type_major": "마감",
      "work_type_detail": "발코니 벽체·천정 결로, 곰팡이 발생",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "결로",
      "warranty_year": "3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "분양자 시공 외부새시 발코니의 결로·곰팡이 → 기능상·위생상 하자 인정. 국토부 고시는 참고자료일 뿐",
        "secondary_causes": ["입주자 사용상 과실 기여 가능성은 책임제한에 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "전유16",
      "work_type_major": "마감",
      "work_type_detail": "세대 내 거울 부식 및 접착불량(교체 시공)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "부식",
      "warranty_year": "1년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "은경 피막 밀실 미제작 또는 절단면 파손에 의한 변색 → 시공상 하자. 몰딩 보수는 은폐에 불과, 교체 시공 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "전유51",
      "work_type_major": "전기",
      "work_type_detail": "세대 주방 수납장 뒷면 아울렛박스커버 미시공",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "아웃렛박스에 콘센트 커버 시공 확인, 기능상 지장 없음 → 하자 불인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "전유53",
      "work_type_major": "마감",
      "work_type_detail": "세대 욕실 천정재 말단부 몰딩 미시공",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "하자 인정하나 실리콘 기시공 상태이므로 공사비 차액 0원 → 실질 보수비 0원",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용99,151/전유75",
      "work_type_major": "방수",
      "work_type_detail": "단지 내·세대 액체방수 두께 부족시공(시방서 기준 1종16mm, 2종9mm)",
      "location_category": "공용부분/전유부분",
      "location_sub": "전체",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축시방서 기준 미달. 폴리머계방수와 시멘트액체방수는 별개 공법. 2013년 표준시방서(사업승인 이후) 기준 적용 불가",
        "secondary_causes": ["노무비 포함 하자보수비 인정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "한국토지주택공사",
      "area_type": "공용부분(채권양도비율 96.1981%)+전유부분(채권양도 1,276세대)",
      "warranty_year": "전체(사용승인전+1~10년차)",
      "repair_cost_subtotal": 9793542873,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": 6855480011
    }
  ],
  "metadata": {
    "total_defect_items_found": 15,
    "has_appendix_table": True,
    "appendix_pages": "34-68",
    "extraction_confidence": "high",
    "extraction_notes": "LH(한국토지주택공사) 시행, 3개 시공사(태영건설·삼성물산·금호산업) 보조참가. 채권양도비율 96.1981%, 채권양도 세대 1,276세대(5차에 걸쳐 양도통지). 책임제한 70%. 스프링클러 배관(동관M형) 설계불량이 최대 쟁점 - 전체 철거 후 강관 재시공 인정. 방근시트 미시공 불인정. 빌트인 가전 중 홈오토 시스템만 하자 인정. 발코니 결로·곰팡이는 분양자 시공 외부새시 기준 하자 인정. 산업안전관리비 5,349,000원 별도 포함."
  }
}

outpath = os.path.join('structured_v2', 'P015_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
