import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p025 = {
  "project": {
    "project_id": "P025",
    "case_no": "2017가합500728",
    "case_name": "하자보수보증금 등 청구",
    "project_name": "계룡대림e편한세상아파트",
    "location": "계룡시 두마면 사계로 51(두계리)",
    "total_units": 918,
    "total_buildings": 15,
    "use_approval_date": "2007-12-28",
    "lawsuit_date": "2017-01-05",
    "judgment_date": "2018-07-12",
    "court_name": "서울중앙지방법원",
    "court_division": "제47민사부"
  },
  "parties": [
    {
      "party_name": "계룡대림e편한세상 입주자대표회의",
      "party_role": "원고",
      "representative": "김태관",
      "law_firm": "법무법인 메리트",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증보험",
      "representative": "김선덕",
      "law_firm": "법무법인(유한) 한별",
      "construction_scope": "하자보수보증계약 보증인(1~10년차)",
      "liability_ratio": 0.50,
      "area_assignment_ratio": None
    },
    {
      "party_name": "대림산업 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "이해욱, 김재율, 강영국, 김한기",
      "law_firm": "법무법인(유한) 한별",
      "construction_scope": "시공사(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "층간균열충전식10년",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "외벽·옥탑 벽체 층간균열(0.3mm 미만 포함) 충전식 공법 적용. 발코니 하부·편복도 난간도 비내력벽이나 10년차 하자로 인정",
      "location_category": "공용부분",
      "location_sub": "외벽/옥탑",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "철근콘크리트 벽식구조에서 발코니 하부·난간 벽체도 하중 영향→내력벽과 동일시. 충전식 공법이 표면처리보다 적정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.50
      }
    },
    {
      "defect_id": "5년차하자",
      "work_type_major": "기타",
      "work_type_detail": "5년차 하자 59,357,575원. 원고가 2012.12.11 참가인에게 보수요청 확인→기간 내 발생 추정 인정",
      "location_category": "공용부분",
      "location_sub": "기타",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "원고가 하자담보책임기간 만료 전 보수요청 공문 발송. 참가인 일부 보수 후에도 하자 잔존",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.50
      }
    },
    {
      "defect_id": "1_3년차시효소멸",
      "work_type_major": "기타",
      "work_type_detail": "1·3년차 하자(176,801원+129,943,034원) → 원고 자체 종결 주장·보증증권 반납·소장에서 제외→기간 후 발생 추정. 가사 기간 내여도 5년 상사시효 소멸",
      "location_category": "공용부분",
      "location_sub": "기타",
      "defect_type": "부실시공",
      "warranty_year": "1·3년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "원고 소장·감정신청서에서 5·10년차만 대상 특정. 보증증권 '해지' 기재. 보수요청 공문에 1~3년차 미포함. 소 제기 시 시효(5년) 도과",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "01212007-201-0006701", "period": "사용검사일~1년", "amount": 1034489802, "year": "1년차"},
    {"bond_no": "01212007-201-0006702", "period": "사용검사일~2년", "amount": 1034489802, "year": "2년차"},
    {"bond_no": "01212007-201-0006703", "period": "사용검사일~3년", "amount": 1551734702, "year": "3년차"},
    {"bond_no": "01212007-201-0006704", "period": "사용검사일~5년", "amount": 775867352, "year": "5년차"},
    {"bond_no": "01212007-201-0006705", "period": "사용검사일~10년", "amount": 775867352, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "5·10년차 하자보수보증(공용부분만 청구, 채권양도 아님)",
      "warranty_year": "5·10년차",
      "repair_cost_subtotal": 406889868,
      "repair_cost_adjusted": 203444933,
      "joint_liability_amount": None,
      "final_liability_amount": 203444933
    }
  ],
  "metadata": {
    "total_defect_items_found": 3,
    "has_appendix_table": True,
    "appendix_pages": "14-23(OCR노이즈심함)",
    "extraction_confidence": "high",
    "extraction_notes": "보증공사만 피고(사업주체 미피고). 공용부분 5·10년차만 청구. 1·3년차: 원고 자체 종결+보증증권 반납+상사시효 5년 도과→배척. 내력구조부 가중책임 제한 주장 배척(대법원2007다83908). 비내력벽(발코니하부/난간)도 벽식구조 특성상 10년차 인정. 층간균열 충전식 공법. 책임제한 50%(9년7개월 경과·자연노화·관리잘못). 연6%→15% 지연이율(상사). 감정인 조원택. 보증채권자 계룡시장→입주자대표회의 자동변경."
  }
}

outpath = os.path.join('structured_v2', 'P025_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p025, f, ensure_ascii=False, indent=2)
print(f'P025 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
