import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p049 = {
  "project": {
    "project_id": "P049",
    "case_no": "2018가합589001",
    "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "복현푸르지오아파트",
    "location": "대구 북구 동북로 345(복현동)",
    "total_units": 1199,
    "total_buildings": 17,
    "use_approval_date": "2013-12-30",
    "lawsuit_date": "2018-12-18",
    "judgment_date": "2021-02-05",
    "court_name": "서울중앙지방법원",
    "court_division": "제27민사부"
  },
  "parties": [
    {
      "party_name": "복현푸르지오 입주자대표회의",
      "party_role": "원고",
      "representative": "채정수(회장)",
      "law_firm": "변호사 김남식, 김민정",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "복현주공1단지아파트주택재건축정비사업조합",
      "party_role": "피고_분양자(조합)",
      "representative": "이상우(청산인)",
      "law_firm": None,
      "construction_scope": "분양자. 대우건설과 공동하여 손해배상책임",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 대우건설",
      "party_role": "피고_시공사",
      "representative": "김형",
      "law_firm": "법무법인 화인(담당변호사 류지원)",
      "construction_scope": "시공사. 초과청구 4,172,732,745원 부분 각하(소송요건 흠결). 나머지 부분 조합과 공동하여 손해배상",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증",
      "representative": "이재광(사장)",
      "law_firm": "법무법인 화인(담당변호사 류지원)",
      "construction_scope": "하자보수보증(1/2/3/5/10년). 보증금 합계 3,813,586,410원. 대우건설과 공동하여 부진정연대 및 단독 부담 구분",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "초과청구_각하",
      "work_type_major": "기타",
      "work_type_detail": "원고의 피고 대우건설에 대한 소 중 4,172,732,745원 및 이에 대한 지연손해금 청구 부분 각하. OCR 본문 누락으로 각하 사유 미확인(소의 이익/부적법 추정)",
      "location_category": "법리",
      "location_sub": "소송요건",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "DISMISSED",
      "cause_profile": {
        "primary_cause": "소의 적법성 흠결→각하(본문 페이지 5~24 누락으로 상세사유 미확인)",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용_외벽균열_10년차",
      "work_type_major": "구조",
      "work_type_detail": "공용01.01-03~08: 외벽 내력벽 균열(0.3mm미만/이상), 층간균열(447,622,979원), 습식균열, 망상균열(113,269,755원). 10년차 하자보증 적용. 층간균열이 최대 단일 항목",
      "location_category": "공용부분",
      "location_sub": "각 동 외벽",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "시공상 하자→구조체 균열→별지 집계표 기준 인정",
        "secondary_causes": ["층간균열 447M이 주요 항목"],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용_지하주차장_균열",
      "work_type_major": "구조",
      "work_type_detail": "공용01.06: 지하주차장 및 램프 벽체 천장 균열(0.3mm미만/이상/습식/블록/이질접합부). 10년차 구조체 하자",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "지하주차장 구조체 균열→하자 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 762717282, "coverage_period": "2013.12.30~2014.12.29", "judgment_amount": None, "status": "보증금액 7.6억"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 762717282, "coverage_period": "2013.12.30~2015.12.29", "judgment_amount": None, "status": "보증금액 7.6억"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1144075924, "coverage_period": "2013.12.30~2016.12.29", "judgment_amount": None, "status": "보증금액 11.4억"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 572037961, "coverage_period": "2013.12.30~2018.12.29", "judgment_amount": None, "status": "보증금액 5.7억"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 572037961, "coverage_period": "2013.12.30~2023.12.29", "judgment_amount": None, "status": "보증금액 5.7억"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "조합 + 대우건설 공동(부진정연대)",
      "area_type": "전체(각하 부분 제외)",
      "warranty_year": "전체",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": None,
      "joint_liability_amount": 1549177248,
      "final_liability_amount": 1549177248,
      "notes": "주문: 조합+대우건설 공동 1,549,177,248원. 초과청구 4,172,732,745원 부분은 각하. 소송비용 70% 원고 부담(청구의 상당 부분 기각). OCR 본문(페이지5~24) 누락으로 책임제한 비율, 채권양도 비율 등 상세 미확인"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": None,
      "joint_liability_amount": 1011574833,
      "final_liability_amount": 1094062199,
      "notes": "보증금 합계 3,813,586,410원. 공동부분(대우건설과)=1,011,574,833원 (201M은 2018.12.18~, 810M은 2019.1.8~), 단독=82,487,366원(2019.1.8~). 합계=1,094,062,199원. 지연이자 연5%(민법). 1년차 보증(보증기간 2013.12.30~2014.12.29)도 포함"
    }
  ],
  "metadata": {
    "total_defect_items_found": 3,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 하자목록별 보수비 집계표), 별지2(전유부분 하자목록별 보수비 집계표, 추정), 별지3(세대별 하자보수비 집계표, 추정)",
    "extraction_confidence": "medium",
    "extraction_notes": "OCR 품질 중: 본문 페이지 5~24가 별지로 분류→판결이유 핵심(책임제한 비율, 채권양도 세부, 개별 하자 판단)이 누락됨. 주문(페이지 1~4)과 결론(페이지 25)에서 금액 확인 가능. 주요 특이사항: (1)대우건설 초과청구 4,172,732,745원 각하, (2)5종 보증(1/2/3/5/10년)→1년차 보증 포함(일반적으로 4종), (3)소송비용 원고 70%(인용비율 낮음→약 27% 인용), (4)청구 5,721,909,993원→인용 1,549,177,248원(인용률 약 27%), (5)보증공사 지연이자 연5%(민법)→상법 적용 안함(특이)"
  }
}

outpath = os.path.join('structured_v2', 'P049_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p049, f, ensure_ascii=False, indent=2)
print(f'P049 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
