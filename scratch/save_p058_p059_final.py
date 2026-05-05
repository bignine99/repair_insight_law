import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

# =============================================
# P058: 위례그린파크푸르지오
# =============================================
p058 = {
  "project": {
    "project_id": "P058", "case_no": "2019가합552389", "case_name": "하자보수금 등 청구의 소",
    "project_name": "위례그린파크푸르지오아파트",
    "location": "하남시 위례순환로 270(학암동)", "total_units": 972, "total_buildings": 16,
    "use_approval_date": "2016-01-28", "lawsuit_date": "2018-01-25",
    "judgment_date": "2022-06-09", "court_name": "서울중앙지방법원", "court_division": "민사부(부번호 미확인)"
  },
  "parties": [
    {"party_name": "위례그린파크푸르지오 입주자대표회의", "party_role": "원고",
     "representative": "서기식(회장)", "law_firm": "법무법인 로원(담당변호사 최영동) / 소송복대리인 법무법인 박앤정(담당변호사 채양석)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.954812},
    {"party_name": "주식회사 원산업", "party_role": "피고_분양자(시행사)",
     "representative": "노화연(대표이사)", "law_firm": "없음(별도 대리인 미기재)",
     "construction_scope": "이 사건 아파트의 분양자. 2013.10경 분양계약 체결. 하자보수에 갈음하는 손해배상책임",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주식회사 대우건설", "party_role": "피고_시공사(채권자대위 소각하)",
     "representative": "백정완(대표이사)", "law_firm": "법무법인 이지(담당변호사 손성진)",
     "construction_scope": "시공사. 원고가 원산업을 대위하여 대우건설에 채권자대위청구→소 각하(원산업 무자력 미인정으로 추정). 분양자=원산업, 시공사=대우건설이므로 집합건물법§9③ 적용 대상이나 원산업 무자력 미증명",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "서울보증보험 주식회사", "party_role": "피고_보증",
     "representative": "김상택(대표이사)", "law_firm": "법무법인 이지(담당변호사 손성진)",
     "construction_scope": "하자보증보험(1/2/3/4/5/10년). 대우건설 하자보수의무 보증. 보증금합계 4,826,555,320원. 피보험자: 하남시→원고(입주자대표회의) 자동승계",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "P058_OCR_본문7페이지만추출", "work_type_major": "전체",
     "work_type_detail": "본 파일은 총 53페이지 중 본문 7페이지(1~6, 38)만 추출됨. 별지 47페이지(7~53)는 별도 추출 필요. 주문/결론/기초사실/채권양도 부분만 확보. 개별 하자 쟁점, 책임제한 비율, 하자보수비 상세 내역은 미추출 구간(7~37페이지)에 포함되어 있어 현재 데이터에서 확인 불가",
     "location_category": "전체", "location_sub": "OCR 미추출", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "PARTIAL_DATA",
     "cause_profile": {"primary_cause": "본문 7~37페이지 미추출→개별 하자 분석·책임제한 비율 확인 불가", "secondary_causes": ["주문에서 인용 금액만 확인 가능: 원산업 1,677,897,914원 / 보증 공동773M+단독174M"], "liability_limit_applied": True, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보증보험(1년)", "issuer": "서울보증보험", "bond_amount": 482655530, "coverage_period": "2016.1.30~2017.1.29", "judgment_amount": None, "status": "상세 미추출"},
    {"bond_type": "하자보증보험(2년)", "issuer": "서울보증보험", "bond_amount": 1206638830, "coverage_period": "2016.1.30~2018.1.29", "judgment_amount": None, "status": "상세 미추출"},
    {"bond_type": "하자보증보험(3년)", "issuer": "서울보증보험", "bond_amount": 965311060, "coverage_period": "2016.1.30~2019.1.29", "judgment_amount": None, "status": "상세 미추출"},
    {"bond_type": "하자보증보험(4년)", "issuer": "서울보증보험", "bond_amount": 723983300, "coverage_period": "2016.1.30~2020.1.29", "judgment_amount": None, "status": "상세 미추출"},
    {"bond_type": "하자보증보험(5년)", "issuer": "서울보증보험", "bond_amount": 723983300, "coverage_period": "2016.1.30~2021.1.29", "judgment_amount": None, "status": "상세 미추출"},
    {"bond_type": "하자보증보험(10년)", "issuer": "서울보증보험", "bond_amount": 723983300, "coverage_period": "2016.1.30~2026.1.29", "judgment_amount": None, "status": "상세 미추출"}
  ],
  "liability_aggregation": [
    {"responsible_party": "원산업(분양자)", "area_type": "채권양도 928세대(95.4812%)",
     "warranty_year": "전체", "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": None, "final_liability_amount": 1677897914,
     "notes": "원산업 단독 1,677,897,914원(1차 1,481M+2차 196M). 대우건설(시공사)→채권자대위 소각하. 소송비용: 원고40%(원산업), 전부(대우건설), 25%(보증). 2차 채권양도 3세대 중복→실제 266세대(928세대 합계)"},
    {"responsible_party": "서울보증보험(보증)", "area_type": "사용검사 후 하자(주택법 기준)",
     "warranty_year": "1~10년차", "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 773150462, "final_liability_amount": 947375749,
     "notes": "공동 773,150,462원(원산업과) + 단독 174,225,287원 = 합계 947,375,749원"}
  ],
  "metadata": {
    "total_defect_items_found": 1, "has_appendix_table": True,
    "appendix_pages": "별지(7~53페이지, 47페이지 분량: 하자 집계표 등)",
    "extraction_confidence": "low",
    "extraction_notes": "본문 53페이지 중 7페이지만 추출(1~6, 38페이지). 핵심 본문(하자 분석·책임제한·보증 상세)이 포함된 7~37페이지 미추출. 주문·기초사실·결론만 확보. 특이사항: (1)3자 구조(원산업/대우건설/서울보증보험), (2)보증사=서울보증보험(주택도시보증공사 아님), (3)대우건설 채권자대위→소 각하, (4)972세대 16개동, (5)2차 채권양도 중 3세대 중복→수정 266세대, (6)채권양도비율 95.4812%(928세대/972세대), (7)청구 2,770M→인용 1,677M(인용률 약60.6%)"
  }
}

outpath58 = os.path.join('structured_v2', 'P058_judgment.json')
with open(outpath58, 'w', encoding='utf-8') as f:
    json.dump(p058, f, ensure_ascii=False, indent=2)
print(f'P058 Saved: {outpath58} ({os.path.getsize(outpath58)} bytes)')

# =============================================
# P059: 당산브라운스톤
# =============================================
p059 = {
  "project": {
    "project_id": "P059", "case_no": "2019가합574662", "case_name": "하자보수금 등 청구",
    "project_name": "당산브라운스톤아파트",
    "location": "서울 영등포구 영신로55길 8(당산동4가)", "total_units": 162, "total_buildings": 3,
    "use_approval_date": "2015-11-24", "lawsuit_date": "2019-10-30",
    "judgment_date": "2023-07-21", "court_name": "서울중앙지방법원", "court_division": "제27민사부"
  },
  "parties": [
    {"party_name": "당산브라운스톤 입주자대표회의", "party_role": "원고",
     "representative": "김상철(회장)", "law_firm": "법무법인 태성(담당변호사 성경화, 박영은)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9701},
    {"party_name": "당산동제2지역주택조합", "party_role": "분양자(해산/비당사자)",
     "representative": None, "law_firm": None,
     "construction_scope": "사업주체/분양자. 2022.4.11 영등포구청장에 의해 해산 인가→변론종결일 현재 해산 상태. 집합건물법§9③ '해산' 사유 해당→시공사(이수건설) 직접 책임 성립. 부가가치세 공제 불가(해산으로 명의 도급계약 불가)",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "이수건설 주식회사", "party_role": "피고_시공사(직접 책임)",
     "representative": "제민호(대표이사)", "law_firm": "법무법인 김장리(담당변호사 신영식)",
     "construction_scope": "시공사. 분양자(조합) 해산→집합건물법§9③에 따른 직접 손해배상책임. 주위적 청구(직접 책임) 인용→예비적 청구(채권자대위) 판단 불요",
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 김장리(담당변호사 신영식)",
     "construction_scope": "하자보수보증(1/2/3/4/5/10년). 보증금합계 897,859,680원. 책임제한 75%. 보증채권자: 영등포구청장→원고(입주자대표회의) 자동승계. 보증기간 기산: 사용검사예정일(2015.11.20) 아닌 실제 사용검사일(2015.11.24) 기준",
     "liability_ratio": 0.75, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층간균열_충전식_DH700_인정", "work_type_major": "구조",
     "work_type_detail": "공용1-1,1-2,1-4,1-5,1-7,1-9,1-10/전유1-01: 외벽 층 이음균열. 피고: 방수키 시공+0.3mm 미만→표면처리+에폭시 Kg당 6,930원. 법원: (1)Cold Joint→충전식 적합(P056/P057과 동일 기조), (2)방수키 시공 증거 없음+시공되어도 외기유입 차단 불가, (3)실제 누수 발견, (4)다만 DH-700 제품(Kg당 15,000원, 물가정보지 단가)으로 산정 인정→일부 감액",
     "location_category": "공용부분/전유부분", "location_sub": "각동 외벽/옥상/계단실/지하PIT/주차장", "defect_type": "부실시공",
     "warranty_year": "5년차/10년차", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "0.3mm 미만 층이음균열→충전식 공법 적용(표면처리 배척)+DH-700 자재(Kg당 15,000원) 적용", "secondary_causes": ["방수키 시공 증거 없음", "실제 누수 발견→구조체 하자 확인", "피고 주장 6,930원=인터넷 가격→물가정보지 15,000원이 적정"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "액체방수_8mm기준_인정", "work_type_major": "방수",
     "work_type_detail": "공용10-13,10-14,10-43,10-57,10-64/전유9-6,9-7,9-8: 시멘트 액체방수 두께 부족. 피고: 성능기준으로 판단+4mm 기준+재료비 차액만. 법원: (1)준공도면 '액체방수 2차' 기재→4mm×2회=8mm 기준 적정, (2)표준시방서 성능기준 변경=측정 어려움 때문(두께 무관 아님), (3)시공물량 증→노무비 증→포함 정당. 특히 보호몰탈 미시공도 인정(상세도면 우선 원칙)",
     "location_category": "공용부분/전유부분", "location_sub": "지하주차장/부속실/계단실/욕실", "defect_type": "부실시공",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "액체방수 2차 시공 전제→8mm 기준 미달(평균 2.62~5.3mm)", "secondary_causes": ["보호몰탈 미시공=상세도면(A52-1) 우선→하자 인정(102,276,259원)", "노무비 포함 산정 적정"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "퇴직공제부금_포함_인정", "work_type_major": "기타",
     "work_type_detail": "피고: 건설산업기본법§87→의무가입 아닌 공사→퇴직공제부금 제외. 법원: (1)가입 의무 규정≠비가입 공사의 도급금 제외 의미 아님, (2)퇴직공제부금=건설근로자 복지→원가구성 항목(조달청 기준), (3)제외 시 퇴직공제 가입업체 참여 구조적 제한→불합리, (4)사용검사 전후 무관 포함 정당",
     "location_category": "법리", "location_sub": "비용산정", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "퇴직공제부금=일반적으로 적정한 공사비용→손해배상액 포함(사용검사 전후 무관)", "secondary_causes": ["건설산업기본법§87→의무가입 규정일 뿐 비가입시 도급금 제외 의미 아님", "조달청 원가계산 제비율 적용기준에 퇴직공제부금 포함"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "부가가치세_공제불가", "work_type_major": "기타",
     "work_type_detail": "피고: VAT 10% 공제 주장. 법원: (1)조합=사업자이나 해산 상태→명의 도급계약 불가, (2)입주자대표회의=최종소비자 지위→VAT 공제/환급 불가능, (3)원고 귀책사유 없음→공제 부정(대법원 2021다210195)",
     "location_category": "법리", "location_sub": "세금공제", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "분양자(조합) 해산→VAT 공제/환급 사실상 불가능+원고 귀책 없음→공제 부정", "secondary_causes": ["입주자대표회의=최종소비자→부가가치세 매입세액 공제 대상 아님", "대법원 2021다210195: 공제/환급 불가능+귀책 없으면 공제 부정"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "양도선행세대_장래채권_유효", "work_type_major": "기타",
     "work_type_detail": "피고: 5세대 채권양도 당시 등기명의≠채권양도인→무효. 법원: (1)101동1303호/1603호/103동503호: 약정서 날짜 '2019.09'는 오기→실제 소유권 취득 후 작성 추정, (2)102동1201호/103동303호: 매매계약 체결→구분소유권 취득 예정→장래 채권 양도 유효(대법원 95다7932). 채권양도통지는 소유권 취득 후 도달→적법",
     "location_category": "법리", "location_sub": "채권양도", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "장래 채권 양도 인정: 기본적 채권관계 확정+가까운 장래 발생 상당 기대→유효", "secondary_causes": ["채권양도약정서 일자 오기 인정(실제 소유권 취득 후 작성)", "채권양도통지=소유권 취득 후 도달→적법"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "제척기간_도과_2_3년차", "work_type_major": "기타",
     "work_type_detail": "사용검사일 2015.11.24→3년 경과 후(2019.10.30/2020.11.18) 채권양도통지 도달. 원고: 일부 세대 실제 입주일 기준→제척기간 미도과. 법원: 우리자산신탁이 2015.12.31 신탁 이유 소유권이전→구분소유자=신탁회사→인도일=신탁회사 소유권 취득일→3년 도과 확정. 공용부분 2,3년차+전유부분 2,3년차 제척기간 도과(표5)",
     "location_category": "법리", "location_sub": "제척기간", "defect_type": "기타",
     "warranty_year": "2~3년차", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "2,3년차 하자 제척기간 도과(공용+전유): 입주자대표회의 하자보수 요청≠구분소유자 권리행사", "secondary_causes": ["신탁회사=구분소유자→인도일=2015.12.31경→3년 도과", "대법원 2010다28840 전원합의체: 소 변경 시점에 권리행사"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 89785968, "coverage_period": "2015.11.24~2016.11.24", "judgment_amount": 16095179, "status": "하자21M×75%=16M<보증금89M"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 224464920, "coverage_period": "2015.11.24~2017.11.24", "judgment_amount": 28702997, "status": "하자38M×75%=28M<보증금224M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 179571936, "coverage_period": "2015.11.24~2018.11.24", "judgment_amount": 360689, "status": "하자0.48M×75%=0.36M<보증금179M"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 134678952, "coverage_period": "2015.11.24~2019.11.24", "judgment_amount": 75096668, "status": "하자100M×75%=75M<보증금134M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 134678952, "coverage_period": "2015.11.24~2020.11.24", "judgment_amount": 2883124, "status": "하자3.8M×75%=2.8M<보증금134M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 134678952, "coverage_period": "2015.11.24~2025.11.24", "judgment_amount": 134678952, "status": "하자189M×75%=141M>보증금134M→보증금 상한 적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "이수건설(시공사/직접 책임)", "area_type": "채권양도 157세대(97.01%)",
     "warranty_year": "전체(제척기간 도과분 제외)", "repair_cost_subtotal": 787849338, "repair_cost_adjusted": 706750512,
     "joint_liability_amount": None, "final_liability_amount": 530062884,
     "notes": "공용609M+전유178M=합계787M→채권양도세대 공용567M+전유138M=706M×75%=530,062,884원(1차 448M+2차 81M). 분양자(조합) 해산→시공사 직접 책임(§9③). VAT 공제 부정(조합 해산+입대위=최종소비자)"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(주택법 기준)",
     "warranty_year": "1~10년차", "repair_cost_subtotal": 353272277, "repair_cost_adjusted": None,
     "joint_liability_amount": 214083572, "final_liability_amount": 257817608,
     "notes": "합계257M(1년16M+2년28M+3년0.36M+4년75M+5년2.8M+10년134M). 공동214M(이수건설과)+단독43M. 10년차 보증금 상한 적용(141M>134M→134M). 소송비용: 원고15%(보증), 20%(이수건설). 보증사 제척기간 독립(대법원 2010다65436)"}
  ],
  "metadata": {
    "total_defect_items_found": 6, "has_appendix_table": True,
    "appendix_pages": "별지 목록1(공용부분 하자 목록별 하자보수비 집계표), 별지 목록2(전유부분 하자 목록별 하자보수비 집계표), 별지 목록3(차수별 채권양도세대 전유부분 하자보수비 집계표), 별지 목록4(보증기간별 공용부분), 별지 목록5(보증기간별 전유부분)",
    "extraction_confidence": "high",
    "extraction_notes": "본문 43페이지+별지 29페이지. OCR 품질 양호(깨짐 거의 없음). 특이사항: (1)주택조합=분양자(해산)→시공사(이수건설) 직접 책임(§9③ '해산'), (2)VAT 공제 부정=조합 해산+입대위 최종소비자(대법원 2021다210195), (3)장래 채권 양도 유효(대법원 95다7932), (4)퇴직공제부금 포함 인정, (5)고소부위 위험할증률 보통인부에도 적용, (6)복합방수 하자 제외(2006년 시방서 기준 미달 아님), (7)타일 뒷채움/부착강도 중복수량 공제, (8)제척기간 도과 2,3년차(입대위 하자보수 요청≠구분소유자 권리행사, 전합 2010다28840), (9)신탁회사=구분소유자(인도일=신탁이전일), (10)책임제한 75%, (11)162세대 3동 소규모 단지, (12)청구 630M→인용 530M(인용률 약84.1%)"
  }
}

outpath59 = os.path.join('structured_v2', 'P059_judgment.json')
with open(outpath59, 'w', encoding='utf-8') as f:
    json.dump(p059, f, ensure_ascii=False, indent=2)
print(f'P059 Saved: {outpath59} ({os.path.getsize(outpath59)} bytes)')
