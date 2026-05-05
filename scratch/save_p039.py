import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p039 = {
  "project": {
    "project_id": "P039",
    "case_no": "2018가합504482",
    "case_name": "하자보수보증금 등 청구의 소",
    "project_name": "꿈의숲SK뷰아파트",
    "location": "서울 노원구 월계로42길 97 (월계동)",
    "total_units": 504,
    "total_buildings": 6,
    "use_approval_date": "2016-01-27",
    "lawsuit_date": "2018-01-00",
    "judgment_date": "2020-07-08",
    "court_name": "서울중앙지방법원",
    "court_division": "제45민사부"
  },
  "parties": [
    {
      "party_name": "꿈의숲SK뷰아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "이승규",
      "law_firm": "법무법인 산하",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "월계3주택재건축정비사업조합",
      "party_role": "피고_사업주체(분양자/조합)",
      "representative": "최경호(조합장)",
      "law_firm": "변호사 김재철 외",
      "construction_scope": "분양자(재건축정비사업조합). 구 집합건물법§9① 하자담보책임",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "에스케이건설 주식회사",
      "party_role": "피고_시공사_청구기각",
      "representative": "조기행, 안재현",
      "law_firm": "법무법인 민주",
      "construction_scope": "시공사(수급인). 원고의 시공사 직접 청구 기각(본문 누락으로 사유 미상→조합이 분양자로서 직접 책임→시공사 직접 청구 기각 추정)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "건설공제조합",
      "party_role": "피고_보증기관",
      "representative": "박승준(이사장)",
      "law_firm": "법무법인 민주",
      "construction_scope": "하자보수보증계약. 보증금액 합계 2,904,462,871원. 보증채권자=노원구청→원고 변경",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 경동나비엔",
      "party_role": "피고보조참가인",
      "representative": "손연호",
      "law_firm": None,
      "construction_scope": "보일러 납품업체",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 현대리바트",
      "party_role": "피고보조참가인",
      "representative": "김화응",
      "law_firm": None,
      "construction_scope": "빌트인 가구 납품업체",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "건식균열_1안_2안",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용001] 건식균열(1안/2안 제시). 1안: 외벽 부분2회 도장(311,864,663원), 2안: 외벽 부분1회+전체1회 도장(471,193,903원). 0.3mm 이하/이상/망상/층간 세분화. 층간균열 242,617,040원(1안)→외벽 보수 핵심",
      "location_category": "공용부분",
      "location_sub": "각동 외벽·계단실·천장·벽체·바닥",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "별지 집계표 기준. 1안/2안 금액 차이=외벽 도장 방식(부분2회 vs 부분1회+전체1회)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "습식균열_백화",
      "work_type_major": "방수",
      "work_type_detail": "[공용002] 습식균열·백화 발생 674,383원. 수성페인트·무늬코트·지하주차장·외벽 등",
      "location_category": "공용부분",
      "location_sub": "각 위치",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "습식균열=누수 관련→방수 관련 하자",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "결로_변색오염_부식",
      "work_type_major": "마감",
      "work_type_detail": "[공용003] 결로·변색/오염·부식/녹 39,408,414원. 2년차 하자로 분류",
      "location_category": "공용부분",
      "location_sub": "각 위치",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "결로 및 변색/오염→마감 하자",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "건설공제조합", "bond_amount": 290446287, "coverage_period": "1년차", "judgment_amount": None, "status": "별지 기준"},
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 726115717, "coverage_period": "2년차", "judgment_amount": None, "status": "별지 기준"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 580892574, "coverage_period": "3년차", "judgment_amount": None, "status": "별지 기준"},
    {"bond_type": "하자보수보증(4년)", "issuer": "건설공제조합", "bond_amount": 435669431, "coverage_period": "4년차", "judgment_amount": None, "status": "별지 기준"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 435669431, "coverage_period": "5년차", "judgment_amount": None, "status": "별지 기준"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 435669431, "coverage_period": "10년차", "judgment_amount": None, "status": "별지 기준"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "월계3재건축조합(분양자)",
      "area_type": "전체(채권양도 467.5/504세대)",
      "warranty_year": "전체",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 608670237,
      "joint_liability_amount": None,
      "final_liability_amount": 608670237,
      "notes": "주문 기준: 608,670,237원(1차 201M+2차 406M+3차 1.3M)"
    },
    {
      "responsible_party": "에스케이건설(시공사)",
      "area_type": "청구 기각",
      "warranty_year": "해당없음",
      "repair_cost_subtotal": 0,
      "repair_cost_adjusted": 0,
      "joint_liability_amount": 0,
      "final_liability_amount": 0,
      "notes": "원고의 시공사 직접 청구 전액 기각. 본문 6~26페이지 누락으로 기각 사유 미상"
    },
    {
      "responsible_party": "건설공제조합(보증기관)",
      "area_type": "보증계약(사용검사 후 하자)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 494564752,
      "joint_liability_amount": 470617634,
      "final_liability_amount": 494564752,
      "notes": "주문: 공동470,617,634원+단독23,947,118원=494,564,752원"
    }
  ],
  "metadata": {
    "total_defect_items_found": 3,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 집계표), 별지2(전유부분 집계표)→6~27페이지에 혼입",
    "extraction_confidence": "medium",
    "extraction_notes": "OCR 품질 저하: (1)본문 6~26페이지가 별지로 분류→핵심 판결이유(하자 판단·책임제한·채권양도비율·손해배상 범위) 누락. (2)주문에서 확인 가능: 조합 608M, 보증 494M, 시공사 청구 기각. (3)재건축정비사업조합=분양자 지위(도시정비법). (4)시공사 직접 청구 기각 사유: 재건축조합이 분양자→집합건물법§9① 적용→시공사 직접 책임 부정 가능성(구 집합건물법 시기). (5)보증기관=건설공제조합(주택도시보증공사가 아님→시공사 보증). (6)보조참가인: 경동나비엔(보일러), 현대리바트(빌트인). (7)0.5세대 채권양도 철회(신분증 누락). (8)책임제한비율 미확인(본문 누락). 감정인 미상."
  }
}

outpath = os.path.join('structured_v2', 'P039_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p039, f, ensure_ascii=False, indent=2)
print(f'P039 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
