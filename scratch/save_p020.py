import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P020",
    "case_no": "2016가합578021",
    "case_name": "하자보수비 등",
    "project_name": "백련산힐스테이트2차아파트",
    "location": "서울 은평구 백련산로 38(응암동)",
    "total_units": 1148,
    "total_buildings": 12,
    "use_approval_date": "2011-12-22",
    "lawsuit_date": "2016-12-30",
    "judgment_date": "2019-01-24",
    "court_name": "서울중앙지방법원",
    "court_division": "제47민사부"
  },
  "parties": [
    {
      "party_name": "백련산힐스테이트2차 입주자대표회의",
      "party_role": "원고",
      "representative": "이성희",
      "law_firm": "법무법인 민본",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9451
    },
    {
      "party_name": "응암제8구역 주택재개발정비사업조합",
      "party_role": "피고_사업주체",
      "representative": "윤현주(청산인)",
      "law_firm": "변호사 유규종",
      "construction_scope": "사업시행자(분양자, 구 집합건물법§9)",
      "liability_ratio": 0.65,
      "area_assignment_ratio": None
    },
    {
      "party_name": "현대건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "박동욱",
      "law_firm": "법무법인 우면",
      "construction_scope": "시공사 - 부제소합의로 소 각하",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증보험",
      "representative": "이재광",
      "law_firm": "법무법인 우면",
      "construction_scope": "하자보수보증계약 보증인(1~10년차)",
      "liability_ratio": 0.65,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "화강석백화변색",
      "work_type_major": "마감",
      "work_type_detail": "[공용1.013/014] 각동 필로티 벽체·바닥 화강석 백화 및 변색/오염 - 흡수율 불량 재료적 현상 추정. 청소+철거재시공",
      "location_category": "공용부분",
      "location_sub": "필로티",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 현장확인: 화강석 백화·변색·습윤. 흡수율 불량 재료적 현상. 유지관리 소홀 주장 배척",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "조경수고사활착불량",
      "work_type_major": "조경",
      "work_type_detail": "[공용1.026] 단지내 조경수 일부 고사 및 활착불량 - 원감정 624,460,814원 → 50% 감액 312,230,407원",
      "location_category": "공용부분",
      "location_sub": "단지",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "고사 원인: 부실시공+환경+관리 복합원인. 구체적 원인 특정 불가 → 50% 감액. 원고 관리소홀 증거 없음",
        "secondary_causes": ["조경수 수형변경(1.073)은 전액 인정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "코너비드미시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용1.035] 각동 지상1층 및 지하층 엘리베이터홀 벽타일 코너비드 미시공 - 설계도면·시방서 미명시 → 하자 제외",
      "location_category": "공용부분",
      "location_sub": "엘리베이터홀",
      "defect_type": "미시공",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도면·시방서에 코너비드 시공지시 없음. 모델하우스 미공개 부위 무관",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "옥상출입구단높이",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1.038] 각동 옥상 출입구 단높이 오시공(법규 H=180mm미만/시공 H=250mm) - 옥상 출입문 턱≠계단 → 하자 제외",
      "location_category": "공용부분",
      "location_sub": "옥상",
      "defect_type": "부실시공",
      "warranty_year": "4년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "옥상 출입문 턱은 계단이 아님 → 주택건설기준 단높이(180mm) 적용 불가. 안전사고 위험 미인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "욕실거울변색",
      "work_type_major": "마감",
      "work_type_detail": "[전유1.27] 세대 욕실 거울 변색 - 전체교체(40,829,811원) → 테두리 몰딩보수(14,985,571원)으로 감액",
      "location_category": "전유부분",
      "location_sub": "욕실",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "변색 테두리 국한. 준공 후 6년 경과. 시공하자/관리하자 구분 곤란 → 몰딩 마감비용으로 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "욕실벽타일들뜸추가감정",
      "work_type_major": "마감",
      "work_type_detail": "[추가전유1.32] 각 세대 욕실 벽타일 들뜸·균열/파손 및 메지 박리 - 153,600,160원 전액 인정(다수세대 발생, 간접사실 추정)",
      "location_category": "전유부분",
      "location_sub": "욕실",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "다수 세대 동시 발생 → 시공상 잘못 추정. 하자담보책임기간 내 발생으로 추인(간접사실 입증법리)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "01212011-201-0010401", "period": "2011.12.22~2012.12.21", "amount": 495565356, "year": "1년차"},
    {"bond_no": "01212011-201-0010402", "period": "2011.12.22~2013.12.21", "amount": 1238913392, "year": "2년차"},
    {"bond_no": "01212011-201-0010403", "period": "2011.12.22~2014.12.21", "amount": 991130713, "year": "3년차"},
    {"bond_no": "01212011-201-0010404", "period": "2011.12.22~2015.12.21", "amount": 743348036, "year": "4년차"},
    {"bond_no": "01212011-201-0010405", "period": "2011.12.22~2016.12.21", "amount": 743348036, "year": "5년차"},
    {"bond_no": "01212011-201-0010406", "period": "2011.12.22~2021.12.21", "amount": 743348036, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "응암제8구역 주택재개발정비사업조합",
      "area_type": "사업시행자(분양자) - 채권양도세대 844+3/11세대(94.51%)",
      "warranty_year": "전체(사용검사전+후)",
      "repair_cost_subtotal": 1860609247,
      "repair_cost_adjusted": 1209396010,
      "joint_liability_amount": None,
      "final_liability_amount": 1209396010
    },
    {
      "responsible_party": "현대건설 주식회사",
      "area_type": "시공사 - 부제소합의로 소 각하(권리보호이익 부존재)",
      "warranty_year": "N/A",
      "repair_cost_subtotal": 0,
      "repair_cost_adjusted": 0,
      "joint_liability_amount": None,
      "final_liability_amount": 0
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "1~10년차 하자보수보증",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 1567755286,
      "repair_cost_adjusted": 1019040932,
      "joint_liability_amount": 966365084,
      "final_liability_amount": 1019040932
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "26-45",
    "extraction_confidence": "high",
    "extraction_notes": "현대건설 부제소합의(정산합의서 2016.6.) → 소 각하. 조합 해산등기(2017.3.3), 청산인 윤현주. 책임제한 65%. 분양 893세대/임대 255세대(212동). 감정인 오승열. 존재하지 않는 12세대 하자보수비(382,922원) 제외. 조경수 50% 감액. 거울변색 테두리 몰딩 감액. 연15% 지연이율. 부가가치세 공제 배척(입주자대표회의는 부가세법상 사업자 아님)."
  }
}

outpath = os.path.join('structured_v2', 'P020_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
