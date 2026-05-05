import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p041 = {
  "project": {
    "project_id": "P041",
    "case_no": "2021나2007243 (1심: 2018가합517310)",
    "case_name": "하자보수보증금 등",
    "project_name": "안성롯데캐슬아파트 (롯데캐슬센트럴시티)",
    "location": "안성시 대덕면 서동대로 4725 (신령리)",
    "total_units": None,
    "total_buildings": None,
    "use_approval_date": "2016-02-22",
    "lawsuit_date": "2018-03-16",
    "judgment_date": "2022-06-22",
    "court_name": "서울고등법원",
    "court_division": "제7민사부 (2심)",
    "first_instance_court": "서울중앙지방법원",
    "first_instance_date": "2021-01-13"
  },
  "parties": [
    {
      "party_name": "안성롯데캐슬아파트 입주자대표회의",
      "party_role": "원고(피항소인 겸 부대항소인)",
      "representative": "한종심(회장)",
      "law_firm": "법무법인 산하",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.951015
    },
    {
      "party_name": "신동해투자일호피에프브이 주식회사",
      "party_role": "피고_시행사(분양자)(항소인 겸 부대피항소인)",
      "representative": "이명호",
      "law_firm": "법무법인 세결",
      "construction_scope": "시행사(분양자). 구 집합건물법§9①→하자담보책임. 확약사항 이행의무 포함. 5차 채권양도 반영.",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사(항소인 겸 부대피항소인)",
      "representative": "하석주",
      "law_firm": "법무법인(유한) 로고스 / 법무법인 로제",
      "construction_scope": "시공사. 신축공사 부분 하자보수 의무. 확약사항 공동 이행의무. 구 건설산업기본법§28→하자담보책임기간=하자발생기간(제척기간 아님)",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증(항소인 겸 부대피항소인)",
      "representative": "이재광",
      "law_firm": "법무법인(유한) 로고스 / 법무법인 로제",
      "construction_scope": "하자보수보증서(1,2,3,5,10년). 4년차 하자→3년차 하자로 재분류(구 주택법 시행령 부칙§4 적용). 2년차 초과분→다른 보증기간 보증서 범위 포함",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "공용6_벽체천장_누수백화_확대",
      "work_type_major": "방수",
      "work_type_detail": "[공용6] 벽체·천장 누수·백화→1심: 23,623,926원(1년+4년). 2심 감정보완: 현장조사시점 기준 250,389,219원(확대 인정). 1년차 10,100,090원+4년차 240,289,129원. 피고 제척기간 도과 주장 배척→소제기=권리행사→확대분도 포함",
      "location_category": "공용부분",
      "location_sub": "벽체·천장",
      "defect_type": "방수",
      "warranty_year": "1+4년차",
      "judgment_result": "ACCEPTED_INCREASED",
      "cause_profile": {
        "primary_cause": "소 제기=권리행사→확대 하자도 재판상 행사 포함→제척기간 미도과",
        "secondary_causes": ["현장조사 시점 기준 보수비 산정 합리적"],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "공용변경9_액체방수_두께부족_제외",
      "work_type_major": "방수",
      "work_type_detail": "[공용변경시공9] 지하주차장·피트 벽체 액체방수 두께 부족→1심 42,323,526원 인정. 2심: 평균 두께 4.74mm→2013 표준시방서 최소 4mm 초과→하자 아님으로 변경(제외). 1999년 시방서 개정으로 두께 규정 삭제→성능 기준 전환",
      "location_category": "공용부분",
      "location_sub": "지하주차장·피트 벽체",
      "defect_type": "방수",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED_2심변경",
      "cause_profile": {
        "primary_cause": "2013 표준시방서 4mm=최소기준. 평균 4.74mm→초과→하자 아님",
        "secondary_causes": ["1999년 시방서 개정→두께 규정 삭제→성능 기준 변경", "사용승인도면 두께 기준 누락"],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "공용미시공31_제외",
      "work_type_major": "마감",
      "work_type_detail": "[공용미시공31] 92,659,549원→2심에서 제외(1심 전체 인용액 416,351,710원에서 차감). 구체적 사유 미기재(1심판결 인용 형식)",
      "location_category": "공용부분",
      "location_sub": "미상",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED_2심변경",
      "cause_profile": {
        "primary_cause": "2심에서 제외(1심 판결 변경)",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "타일균열파손_철거재시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용29] 계단실·EV홀 타일 균열·파손·들뜸. 피고: 접착제 주입공법. 2심: 접착제 주입 부착강도시험→3개 샘플 중 2개 기준치 미달→불합격. 철거후 재시공비 산정 합리적",
      "location_category": "공용부분",
      "location_sub": "계단실·EV홀",
      "defect_type": "마감",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "접착제 주입공법 부적정(부착강도 시험 2/3 불합격)→철거 재시공 필수",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "확약사항_미이행",
      "work_type_major": "기타",
      "work_type_detail": "확약서(갑7호증): ①지하주차장 동출입문 유리슬라이딩도어 변경, ②택배보관소 설치, ③우편물 수취함 안전성 확보. 피고: 추상적 약정→구체적 의무 아님. 법원: 구체적 민원사항 기재+관할행정청 제출→구체적 이행의무. 주관사 구분≠책임분리→공동책임",
      "location_category": "기타",
      "location_sub": "확약사항",
      "defect_type": "기타",
      "warranty_year": "해당없음",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "확약서=구체적 의무사항. 시행사+시공사+신탁사 공동 확약→공동 이행 책임",
        "secondary_causes": ["주관사 부기는 책임 분리가 아닌 업무 구분에 불과"],
        "liability_limit_applied": False,
        "liability_ratio": 1.0
      }
    },
    {
      "defect_id": "4년차→3년차_재분류",
      "work_type_major": "기타",
      "work_type_detail": "감정인 4년차 하자 분류→주택법 시행령(2007.3.16 개정) [별표6] 제2호 부칙§4: 시행령 시행 후 최초 사업계획승인 건부터 적용. 이 사건 아파트 사업계획승인 1998.5.27→개정 전 적용→4년차=본래 3년차. 공용 344,072,131원+전유 17,013,524원→3년차로 합산",
      "location_category": "공용+전유",
      "location_sub": "해당 하자 전체",
      "defect_type": "기타",
      "warranty_year": "4년차→3년차",
      "judgment_result": "RECLASSIFIED",
      "cause_profile": {
        "primary_cause": "구 주택법 시행령 부칙 적용→사업계획승인 시점 기준→4년차 하자=3년차로 재분류",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 1725131622, "coverage_period": "1년차", "judgment_amount": 401883926, "status": "인용(보증한도 이내). 2년차 초과분(198,634,411원)도 1년 보증서 범위 포함"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1725131622, "coverage_period": "2년차", "judgment_amount": 1725131622, "status": "인용(보증한도 초과→한도액). 책임제한 후 1,923,766,033원 중 한도 적용"},
    {"bond_type": "하자보수보증(3년, 4년차 포함)", "issuer": "주택도시보증공사", "bond_amount": 2587697434, "coverage_period": "3년차(4년차포함)", "judgment_amount": 398170757, "status": "인용(보증한도 이내). 4년차→3년차 재분류 합산"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1293848716, "coverage_period": "5년차", "judgment_amount": 70989943, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1293848716, "coverage_period": "10년차", "judgment_amount": 193527174, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "신동해투자일호PFV(시행사/분양자)",
      "area_type": "전체(5차 채권양도, 채권양도비율 합계 95.1015%)",
      "warranty_year": "전체+확약사항",
      "repair_cost_subtotal": 5575186841,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": 4590146398,
      "notes": "하자보수 손해배상: 전체 5,575M(공용3,186M+전유2,388M). 채권양도비율 반영→5,330M→85%=4,531M. 확약사항 미이행 58,897,007원 별도. 총 4,590,146,398원"
    },
    {
      "responsible_party": "롯데건설(시공사)",
      "area_type": "신축공사 부분(5차 채권양도)",
      "warranty_year": "전체+확약사항",
      "repair_cost_subtotal": 5507802480,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": 4534381362,
      "notes": "신축공사 부분 5,507M→채권양도비율 반영→5,265M→85%=4,475M. 확약사항 58,897,007원 공동. 총 4,534,381,362원. 공동분양자X→신축공사 수급인 하자담보책임. 구 건설산업기본법§28→하자담보책임기간=하자발생기간"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별, 85% 제한, 4년차→3년차 합산)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 2988337833,
      "joint_liability_amount": 2865549093,
      "final_liability_amount": 2988337833,
      "notes": "공동: 2,865,549,093원(채권양도세대 공용95.1015%+전유+85% 제한). 단독: 122,788,740원. 2년차 초과분→다른 보증기간 보증서 범위 포함(대법원 2001다63728 등). [공용6] 확대분 192,750,499원 추가(2심)"
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "별지: 수정된 하자보수비 반영표",
    "extraction_confidence": "high",
    "extraction_notes": "2심(서울고법) 판결. 핵심 변경사항: (1)1심 인용 형식→변경 부분만 기재. (2)[공용6] 누수·백화 확대 인정(250M, 1심23M→2심250M). (3)[공용변경시공9] 액체방수 두께: 1심=하자인정→2심=평균4.74mm>최소4mm→하자 제외. (4)[공용미시공31] 92M→제외. (5)4년차→3년차 재분류(구 주택법 시행령 부칙). (6)2년차 초과분→다른 보증기간 범위 포함(대법원 판례). (7)확약사항: 구체적 이행의무 인정, 주관사 부기≠책임분리→공동. (8)가지급물반환신청: 기각(2심 추가 지급 명령). (9)구 건설산업기본법§28→하자담보책임기간=하자발생기간(제척기간 아님, 대법원 2015다212541). 감정인 정덕우."
  }
}

outpath = os.path.join('structured_v2', 'P041_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p041, f, ensure_ascii=False, indent=2)
print(f'P041 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
