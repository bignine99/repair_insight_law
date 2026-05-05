import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

# ─── P050 ───
p050 = {
  "project": {
    "project_id": "P050", "case_no": "2019가합10978",
    "case_name": "손해배상(기)", "project_name": "이편한세상남양산2차아파트",
    "location": "양산시 동면 금오13길 71(석산리)", "total_units": 998, "total_buildings": 17,
    "use_approval_date": "2013-05-08", "lawsuit_date": "2019-03-09",
    "judgment_date": "2021-09-15", "court_name": "울산지방법원", "court_division": "제12민사부"
  },
  "parties": [
    {"party_name": "이편한세상남양산2차아파트입주자대표회의", "party_role": "원고",
     "representative": "권혁준(회장)", "law_firm": "법무법인 로앤케이(담당변호사 이상훈)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "디엘이앤씨 주식회사(구 대림산업)", "party_role": "피고_시공사/시행사",
     "representative": "마창민", "law_firm": "법무법인 김장리(담당변호사 김경준)",
     "construction_scope": "시행사+시공사. 2021.1.4 건설사업 분할→디엘이앤씨 설립→소송수계",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 김장리(담당변호사 김경준)",
     "construction_scope": "하자보수보증. 디엘이앤씨와 공동하여 부진정연대",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "전유_방수_상이시공", "work_type_major": "방수",
     "work_type_detail": "세대 욕실 벽/바닥 방수(두께 및 공정) 상이시공 211,589,459원, 발코니 방수 50,069,827원",
     "location_category": "전유부분", "location_sub": "욕실/발코니",
     "defect_type": "부실시공", "warranty_year": "미시공/변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "설계도면 대비 방수 두께·공정 상이", "secondary_causes": [], "liability_limit_applied": True, "liability_ratio": None}},
    {"defect_id": "전유_아트월_뒷채움부족", "work_type_major": "마감",
     "work_type_detail": "전 세대 거실 아트월 대리석 타일 뒷채움 부족 220,442,517원",
     "location_category": "전유부분", "location_sub": "거실 아트월",
     "defect_type": "부실시공", "warranty_year": "미시공/변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "대리석 타일 뒷채움 부족시공", "secondary_causes": [], "liability_limit_applied": True, "liability_ratio": None}},
    {"defect_id": "공용_지하주차장_방수", "work_type_major": "방수",
     "work_type_detail": "지하주차장 상부 비노출 우레탄방수 및 보호판깔기 상이시공 243,271,552원, 인공지반 방근시트 미시공",
     "location_category": "공용부분", "location_sub": "지하주차장",
     "defect_type": "부실시공", "warranty_year": "미시공/변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "지하주차장 방수 상이시공", "secondary_causes": [], "liability_limit_applied": True, "liability_ratio": None}},
    {"defect_id": "공용_외벽_균열_누수", "work_type_major": "구조",
     "work_type_detail": "공용12-1: 각 동 외벽 콘크리트 균열 누수 240,915,624원(부분도장 포함). 외벽 철근 노출 부식 84,771,882원",
     "location_category": "공용부분", "location_sub": "각 동 외벽",
     "defect_type": "부실시공", "warranty_year": "10년차", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "구조체 균열 및 철근 부식", "secondary_causes": [], "liability_limit_applied": True, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(불명)", "issuer": "주택도시보증공사", "bond_amount": None,
     "coverage_period": "사용검사일~보증기간별", "judgment_amount": 590115182,
     "status": "보증금 상세 미확인(본문 누락). 보증공사 인용액=590,115,182원"}
  ],
  "liability_aggregation": [
    {"responsible_party": "디엘이앤씨(단독)", "area_type": "전체", "warranty_year": "전체",
     "repair_cost_subtotal": 2244237794, "repair_cost_adjusted": None,
     "joint_liability_amount": 1438228889, "final_liability_amount": 1438228889,
     "notes": "전유 1,085M+공용 1,158M=합계 2,244M→인용 1,438M. 청구 1,697M. 시행사+시공사 단독 책임"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자",
     "warranty_year": "보증기간별", "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 590115182, "final_liability_amount": 590115182,
     "notes": "디엘이앤씨와 공동하여 590,115,182원. 지연이자 연6%(상법)"}
  ],
  "metadata": {
    "total_defect_items_found": 4, "has_appendix_table": True,
    "appendix_pages": "별지(하자목록별 보수비 집계표 - 전유 41항목, 공용 108항목+)",
    "extraction_confidence": "medium",
    "extraction_notes": "OCR 본문 페이지 4~33(30페이지) 누락. 주문+별지에서 금액 확인. 특이사항: (1)대림산업→디엘이앤씨 분할(2021.1.4), (2)시행+시공 겸업→분양자 아닌 단독 시공사, (3)소송비용 원고15%(인용률 높음~85%), (4)보증공사 공동+단독 구분 미확인"
  }
}

# ─── P051 ───
p051 = {
  "project": {
    "project_id": "P051", "case_no": "2019가합47236",
    "case_name": "손해배상(기) 등", "project_name": "경성스마트W아파트",
    "location": "부산 사하구", "total_units": 234, "total_buildings": 4,
    "use_approval_date": "2015-08-06", "lawsuit_date": "2019-07-31",
    "judgment_date": "2021-11-03", "court_name": "부산지방법원", "court_division": "제11민사부"
  },
  "parties": [
    {"party_name": "A아파트입주자대표회의(경성스마트W)", "party_role": "원고",
     "representative": None, "law_firm": "변호사 경도",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.8718},
    {"party_name": "주식회사 B(경성리츠)", "party_role": "피고_시행/분양사",
     "representative": None, "law_firm": "변호사 신익철",
     "construction_scope": "건축·분양 사업주체. 집합건물(아파트182+오피스텔42+근생10)=234세대. 채권양도 214세대(87.18%)",
     "liability_ratio": 0.8, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": None, "law_firm": "변호사 신익철",
     "construction_scope": "하자보수보증(1/2/3/4/5/10년). 보증금 합계 420,248,691원. 공동주택 부분만 보증(74.28%). 오피스텔·근생은 보증 범위 외",
     "liability_ratio": 0.8, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "공용_주차장천정_변경시공", "work_type_major": "마감",
     "work_type_detail": "지하2~지상1층 주차장 천정 마감재 변경시공(경량철골천정틀/SMC→뿜칠) 351,576,500원. 피고: 준공도면 계단단면도 따름→법원: 재료마감표 우선→하자 인정",
     "location_category": "공용부분", "location_sub": "지하주차장 천정", "defect_type": "부실시공",
     "warranty_year": "미시공/변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "준공도면 재료마감표와 실시공 불일치", "secondary_causes": ["도면 간 기준 상이 시 재료마감표 우선"], "liability_limit_applied": True, "liability_ratio": 0.8}},
    {"defect_id": "공용_폐자재_미반출_제외", "work_type_major": "기타",
     "work_type_detail": "단지 내 폐기물/폐자재 미반출 1,380,500원→감정 후 처리 완료→하자 제외",
     "location_category": "공용부분", "location_sub": "단지 내", "defect_type": "기타",
     "warranty_year": "기타", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "감정 후 피고가 처리 완료→하자 제외", "secondary_causes": [], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "전유_바닥마루_변경시공", "work_type_major": "마감",
     "work_type_detail": "세대 바닥마루 마감재 변경시공(온돌마루→강마루) 85,300,400원. 피고: 분양책자에 강마루→법원: 준공도면 기준 원목마루판→하자 인정",
     "location_category": "전유부분", "location_sub": "거실/침실/주방 바닥", "defect_type": "부실시공",
     "warranty_year": "미시공/변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "준공도면 재료마감표 '온돌용 원목 마루판'↔실시공 '강마루'", "secondary_causes": ["분양책자·견본주택 증거 미제출"], "liability_limit_applied": True, "liability_ratio": 0.8}},
    {"defect_id": "벽체타일_뒷채움_제외", "work_type_major": "마감",
     "work_type_detail": "공용/전유 벽체타일 뒷채움 부족시공→법원: 80% 미만 미입증+균열·파손 미발생→하자 제외. cf. P048은 22.22%로 명백→인정",
     "location_category": "공용+전유", "location_sub": "욕실 벽체", "defect_type": "부실시공",
     "warranty_year": "미시공/변경시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "80% 미만 미입증+실제 손상 미발생→하자 부정", "secondary_causes": ["하자판정기준 제18조: 80% 미만 시 하자", "떠붙이기 공법 특성상 100% 충전 불가"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "계단실벽체_준공도면_제외", "work_type_major": "마감",
     "work_type_detail": "공용1-23(지하주차장 벽체 모르타르)+공용2-15(계단실 벽체 시멘트몰탈→면처리): 준공도면 재료마감표에 따라 시공→하자 아님",
     "location_category": "공용부분", "location_sub": "지하주차장/계단실", "defect_type": "부실시공",
     "warranty_year": "미시공/변경시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "준공도면(사용승인도면) 기준 시공→하자 부정(대법원 2012다18762)", "secondary_causes": ["사업승인도면≠준공도면"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 42024869, "coverage_period": "사용검사일~1년", "judgment_amount": 42024869, "status": "하자보수비 43,741,462→80%=43,741,462>보증금→보증금 한도 적용"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 105062172, "coverage_period": "사용검사일~2년", "judgment_amount": 56223653, "status": "하자보수비→80%=56,223,653<보증금→전액"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 84049738, "coverage_period": "사용검사일~3년", "judgment_amount": 3541388, "status": "하자보수비→80%=3,541,388<보증금"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 63037304, "coverage_period": "사용검사일~4년", "judgment_amount": 19083575, "status": "하자보수비→80%=19,083,575<보증금"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 63037304, "coverage_period": "사용검사일~5년", "judgment_amount": 22810258, "status": "하자보수비→80%=22,810,258<보증금"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 63037304, "coverage_period": "사용검사일~10년", "judgment_amount": 39348507, "status": "하자보수비→80%=39,348,507<보증금"}
  ],
  "liability_aggregation": [
    {"responsible_party": "경성리츠(사업주체)", "area_type": "채권양도 214세대(87.18%)",
     "warranty_year": "전체", "repair_cost_subtotal": 1027458300, "repair_cost_adjusted": 919018153,
     "joint_liability_amount": 735214522, "final_liability_amount": 735214522,
     "notes": "전유302M+공용725M=합계1,027M→채권양도비율87.18% 적용→919M×80%=735,214,522원"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "공동주택 부분(74.28%)",
     "warranty_year": "1~10년차", "repair_cost_subtotal": 230936056, "repair_cost_adjusted": None,
     "joint_liability_amount": 174025203, "final_liability_amount": 183032250,
     "notes": "합계 230M→80%=184M→보증한도 적용→183M. 공동174M+단독9M. 오피스텔·근생 부분 면적비율(74.28%) 안분으로 공동주택만 보증 대상"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1(채권양도 목록), 별지2(공용부분 하자항목별 보수비 집계표), 별지3(전유부분), 별지4(세대별 전유부분 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "OCR 본문 양호(19페이지). 특이사항: (1)집합건물(아파트+오피스텔+근생)→보증은 공동주택만(74.28%), (2)책임제한 80%(4년7개월 경과+자연노화), (3)타일뒷채움 80%미만 미입증→P048(22.22%인정)과 반대 결론, (4)준공도면 기준 하자판단(재료마감표 우선), (5)6종 보증(4년차 포함→특이), (6)1년차 보증금 초과→보증한도 적용"
  }
}

for pid, data in [('P050', p050), ('P051', p051)]:
    outpath = os.path.join('structured_v2', f'{pid}_judgment.json')
    with open(outpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'{pid} Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
