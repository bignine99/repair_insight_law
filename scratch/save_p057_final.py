import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p057 = {
  "project": {
    "project_id": "P057", "case_no": "2019가합550093", "case_name": "손해배상(기) 등",
    "project_name": "충주미진이지비아아파트",
    "location": "충주시 중앙탑면 기업도시로 189(용전리)", "total_units": 782, "total_buildings": 11,
    "use_approval_date": "2017-11-14", "lawsuit_date": "2019-07-22",
    "judgment_date": "2023-04-05", "court_name": "서울중앙지방법원", "court_division": "제45민사부"
  },
  "parties": [
    {"party_name": "충주미진이지비아아파트 입주자대표회의", "party_role": "원고",
     "representative": "고명진(회장)", "law_firm": "법무법인 일신(담당변호사 송지훈, 곽경도, 박영준)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.77367},
    {"party_name": "미진건설 주식회사(등록번호 180111-0096875)", "party_role": "피고_분양자(시행사)",
     "representative": "김종탁(대표이사)", "law_firm": "법무법인(유한) 우면(담당변호사 김동일, 이희용)",
     "construction_scope": "이 사건 아파트를 신축·분양한 분양자. 집합건물법§9①에 따른 하자보수에 갈음하는 손해배상책임. 무자력 미인정→시공사(소송수계인)에 대한 직접청구/채권자대위 불인정",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "미진건설 주식회사(소송수계인, 등록번호 180111-0313534)", "party_role": "피고_시공사(흡수합병후/소각하)",
     "representative": "김종탁(대표이사)", "law_firm": "법무법인(유한) 우면(담당변호사 김동일, 이희용)",
     "construction_scope": "시공사. 피고 미진건설(0096875)이 2020.10.5 이 회사를 흡수합병→소송수계. 분양자(미진건설) 무자력 아님→집합건물법§9③ 책임 없음. 채권자대위=보전필요성(무자력) 미증명→소 각하",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 우면(담당변호사 김동일, 이희용)",
     "construction_scope": "하자보수보증(2/3/5/10년). 보증금합계 2,849,982,398원. 보증사고 인정(피고 시공사 하자보수 미이행). 분양자 책임제한 동일 비율(85%) 적용",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "intervention_parties": [
    {"party_name": "거명건설 주식회사", "role": "피고보조참가인", "representative": "정명수, 임진재(대표이사)", "law_firm": "변호사 이성문"},
    {"party_name": "주식회사 원석조경", "role": "피고보조참가인", "representative": "정진우(사내이사)", "law_firm": "변호사 이성문"},
    {"party_name": "주식회사 시대건설", "role": "피고보조참가인", "representative": "임종락(대표이사)", "law_firm": "변호사 이성문"}
  ],
  "defect_items": [
    {"defect_id": "무늬코트_상도_미시공_인정", "work_type_major": "마감",
     "work_type_detail": "공용1-11: 각 동 계단실·EV홀·부대시설 계단실·복도·지하주차장 출입 계단실 무늬코트 상도 미시공. 피고: 공사시방서에 무늬코트 상도 지시 없음+자재승인 받음+수성싸인펜 시험 부정확. 법원: (1)시방서 누락 사항→표준시방서가 보충적 기준, (2)수성싸인펜 성능시험으로 미시공 확인, (3)일부 박리 발생, (4)피고 측 시험방법 이의제기 없었음→하자 인정",
     "location_category": "공용부분", "location_sub": "계단실/EV홀/복도", "defect_type": "부실시공",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "무늬코트 상도 미시공(표준시방서 기준→보충적 시공기준)", "secondary_causes": ["수성싸인펜 시험으로 미시공 확인", "자재승인만으로 실제 시공 증명 불가"], "liability_limit_applied": True, "liability_ratio": 0.85}},
    {"defect_id": "액체방수_두께부족_인정", "work_type_major": "방수",
     "work_type_detail": "공용2-14~2-18,2-28/전유2-4: 시멘트액체방수 두께 부족. 피고: 준공도면에 두께 미지시+2013 표준시방서가 성능기준 도입→두께만으로 하자 부당+노무비 제외. 법원: (1)통상 방수성능=일정 두께 필요, (2)1999 시방서 두께기준 폐지는 측정 어려움 때문(성능 무관 아님), (3)2013 시방서 '최소 4mm 두께 표준', (4)감정인 4mm 기준 미달 산정→타당, (5)노무비도 시공물량 증가→작업시간 증가→포함 정당",
     "location_category": "공용부분/전유부분", "location_sub": "지하PIT/부대시설/주차장/옥상/욕실", "defect_type": "부실시공",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "시멘트액체방수 4mm 기준 미달(공정누락 및 두께부족)", "secondary_causes": ["노무비 포함 산정 적정(시공물량 증감→노무비 변동)"], "liability_limit_applied": True, "liability_ratio": 0.85}},
    {"defect_id": "층간균열_충전식공법_인정", "work_type_major": "구조",
     "work_type_detail": "공용3-2-3: 각 동 APT 외벽 층간 균열(0.3mm 미만). 피고: 콘크리트 특성상 불가피+갱폼 타설로 단차 시공+표면처리공법 충분. 법원: P056과 동일 기조—(1)구조체 중요 하자, (2)Cold Joint→충전식 적합, (3)표면처리=표면만 처리→근본 보수 아님, (4)2016년 건설감정실무 기준→충전식 인정",
     "location_category": "공용부분", "location_sub": "각 동 외벽", "defect_type": "부실시공",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "0.3mm 미만 층간균열→충전식 균열보수공법 적용(표면처리 배척)", "secondary_causes": ["2016년 건설감정실무: 층간균열→폭 무관 충전식 적용", "표면처리=재발생 위험→근본보수 불가"], "liability_limit_applied": True, "liability_ratio": 0.85}},
    {"defect_id": "양수기함_보온재_미시공_인정", "work_type_major": "설비",
     "work_type_detail": "공용1-14: EV홀 양수기함 내 보온재 충진 누락. 피고: 발열선 시공됨→감정인도 하자 제외 수정. 법원: (1)건축물설비기준규칙§18③ 별표3의2: 보호함 배관출입구 단열재 밀폐·보온재 채울 것 규정, (2)비난방구역 설치→동파 위험, (3)발열선≠난방공간, (4)충주시 건축조례에 발열선 설치 지시 규정 없음→감정인 수정의견 배척→하자 인정",
     "location_category": "공용부분", "location_sub": "EV홀 양수기함", "defect_type": "부실시공",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "양수기함 보온재 미시공(건축물설비기준규칙 위반)", "secondary_causes": ["발열선 시공만으로 보온재 시공의무 면제 불가", "충주시 조례에 발열선 설치 규정 부존재→감정인 수정의견 재배척"], "liability_limit_applied": True, "liability_ratio": 0.85}},
    {"defect_id": "시공사_직접청구_기각", "work_type_major": "기타",
     "work_type_detail": "시공사(소송수계인 미진건설)에 대한 직접청구+채권자대위: (1)집합건물법§9③: 분양자에 회생/파산/해산/무자력 사유 있어야 시공사 직접 책임→미진건설(분양자) 무자력 미인정→기각, (2)채권자대위(민법§404): 보전필요성(무자력) 미증명→소 각하",
     "location_category": "법리", "location_sub": "시공사 책임", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "분양자 무자력 미인정→시공사 직접 책임 불성립", "secondary_causes": ["채권자대위: 보전필요성(무자력) 미증명→소 각하"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 427497480, "coverage_period": "2017.11.14~2019.11.13", "judgment_amount": 133858474, "status": "하자157M×85%=133M<보증금427M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1139993279, "coverage_period": "2017.11.14~2020.11.13", "judgment_amount": 74794191, "status": "하자87M×85%=74M<보증금1,139M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 712495799, "coverage_period": "2017.11.14~2022.11.13", "judgment_amount": 92220087, "status": "하자108M×85%=92M<보증금712M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 569996639, "coverage_period": "2017.11.14~2027.11.13", "judgment_amount": 394009714, "status": "하자463M×85%=394M<보증금569M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "미진건설(분양자)", "area_type": "채권양도 608세대(77.367%)",
     "warranty_year": "전체(제척기간 도과분 제외)", "repair_cost_subtotal": 2292770736, "repair_cost_adjusted": 1682004828,
     "joint_liability_amount": None, "final_liability_amount": 1429704103,
     "notes": "공용1,837M+전유455M=합계2,292M. 채권양도세대 공용1,384M+전유297M=1,682M×85%=1,429,704,103원(11차수별 정리). 시공사(소송수계인): 분양자 무자력 미인정→직접책임 불성립+채권자대위 소각하"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(주택법 기준)",
     "warranty_year": "2~10년차", "repair_cost_subtotal": 817508784, "repair_cost_adjusted": None,
     "joint_liability_amount": 458730298, "final_liability_amount": 694882466,
     "notes": "보증합계694M(2년133M+3년74M+5년92M+10년394M). 공동458M(미진건설과)+단독236M. 분양자 제척기간 도과분과 무관(대법원 2010다65436). 소송비용: 원고10%(보증), 25%(미진건설)"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1(채권양도세대 목록), 별지2(공용부분 하자 목록별 하자보수비 집계표), 별지3(전유부분 하자 목록별 하자보수비 집계표), 별지4(각 차수별 채권양도세대 전유부분 하자보수비 집계표)",
    "extraction_confidence": "medium-high",
    "extraction_notes": "본문 50페이지(별지 포함). OCR 품질 중간(바코드 노이즈·한자 깨짐 다수 포함되나 핵심 수치 정확 추출). 특이사항: (1)미진건설 분양자+시공사 동일 계열→흡수합병 후 소송수계, (2)분양자 무자력 미인정→시공사 직접 책임 불성립(집합건물법§9③), (3)채권자대위 보전필요성 미증명→소 각하, (4)피고보조참가인 3사(거명건설/원석조경/시대건설=하수급인), (5)11차수 채권양도(2019~2022), (6)부적법 양도 45세대+양도 보완 154세대→유효 608세대(77.367%), (7)책임제한 85%, (8)보증사=주택도시보증공사, (9)하자담보책임기간 내 하자발생 추정 인정(간접사실 증명), (10)청구 1,930M→인용 1,429M(인용률 약74.1%)"
  }
}

outpath = os.path.join('structured_v2', 'P057_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p057, f, ensure_ascii=False, indent=2)
print(f'P057 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
