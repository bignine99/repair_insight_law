import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

p068 = {
  "project": {
    "project_id": "P068", "case_no": "2020가합504003", "case_name": "하자보수금 등",
    "project_name": "베로니스", "location": "서울 은평구 연서로17길 9(갈현동)",
    "total_units": 56, "total_buildings": 1, "use_approval_date": "2017-01-19",
    "lawsuit_date": "2020-01-17", "judgment_date": "2023-08-30",
    "court_name": "서울중앙지방법원", "court_division": "제45민사부"
  },
  "parties": [
    {"party_name": "베로니스 관리단", "party_role": "원고",
     "representative": "봉두표(관리인)", "law_firm": "법무법인 태성(담당변호사 박영은)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.8444},
    {"party_name": "장준혁, 김영환, 최명오, 박소원", "party_role": "피고_분양자",
     "representative": None, "law_firm": "법무법인(유한) 동인(담당변호사 김혜린)",
     "construction_scope": "분양자. 코리아신탁 관리형토지신탁→신탁사업종료합의(2017.2.21)→분양자 권리의무 포괄승계. 집합건물법§9①+민법§667",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "미모아건설 주식회사", "party_role": "피고_시공사(자백간주)",
     "representative": "정병조(대표이사)", "law_firm": None,
     "construction_scope": "시공사. 자백간주(민소법§150③①: 답변서 미제출+기일 불출석). 집합건물법§9①③+민법§667. 분양자와 공동책임",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "서울보증보험 주식회사", "party_role": "피고_보증(소기각)",
     "representative": "김상택(대표이사)", "law_firm": "법무법인 자유라이프(담당변호사 김도연,박기혁)",
     "construction_scope": "하자보수보증(2/3/5/10년). 보험계약자=코리아신탁→계약자변경절차 미이행→보증사고 미발생→소 기각",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "관리단_당사자표시정정", "work_type_major": "법리",
     "work_type_detail": "관리단 vs 입주자대표회의. 원고 고유번호증 '입주자대표회의'→'관리단' 정정(2023.4.20). 집합건물법§23①: 관리단=구분소유관계 성립 시 당연 설립. 존립형식/명칭 불구 관리단 역할 수행 가능(2013다4985). 서면합의 결의 유효(2003다4969). 당사자표시정정 허용(98다19950)",
     "location_category": "법리", "location_sub": "당사자적격",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "관리단=당연설립→당사자표시정정 허용", "secondary_causes": ["서면합의 결의(§41)","명칭 불구 관리단 역할"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "선시공후분양_하자기준", "work_type_major": "법리",
     "work_type_detail": "사용승인 후 분양(403호,601호,1103호,1302호). 피고: 실물확인 후 계약→사용승인도면 기준 불가. 법원: (1)집합건물법§9=법정책임(분양계약 아님), (2)사용검사전 하자=일반인 육안 확인 불가, (3)실물확인 특약≠하자 인식·수인, (4)완공건물 도면=사용승인도면(2012다18762)",
     "location_category": "법리", "location_sub": "선시공후분양",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "법정책임→사용승인도면 기준 유지+실물확인≠하자수인", "secondary_causes": ["2012다18762","2012다29601 구분"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "허가도면_기계전기_하자기준", "work_type_major": "기계/전기",
     "work_type_detail": "기계설비·전기설비 사용승인도면 없음→허가도면 기준 하자 판단. 법원: (1)건축법시행규칙§16①②: 사용승인 시 설계변경 반영 도서 제출, (2)허가도면→사용승인도면 변경/삭제 주장→적법 설계변경 증명 필요(2019다278228), (3)피고 설계변경 증명 없음→허가도면=하자 판정 기준",
     "location_category": "공용/전유", "location_sub": "기계·전기설비",
     "defect_type": "변경시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "허가도면=하자판정기준(사용승인도면 미존재+설계변경 미증명)", "secondary_causes": ["2019다278228","건축법시행규칙§16"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "보증보험_보증사고_미발생", "work_type_major": "법리",
     "work_type_detail": "서울보증보험 소 기각. 보험계약자=코리아신탁→신탁사업종료합의로 분양자 포괄승계했으나, 보증약관§18①② 계약자 변경절차(피보험자 서면동의+보험회사 승낙) 미이행→보험계약자 지위 미승계→코리아신탁에 하자보수 청구 미이행→보증사고 미발생→청구 기각",
     "location_category": "법리", "location_sub": "보증사고",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "보험계약자 변경절차 미이행→보증사고 미발생", "secondary_causes": ["보통약관§1+§18","2002다55199"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "서울보증보험", "bond_amount": 17135740, "coverage_period": "2017.01.31~2019.01.30", "judgment_amount": 0, "status": "소기각(보증사고 미발생)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "서울보증보험", "bond_amount": 45695290, "coverage_period": "2017.01.31~2020.01.30", "judgment_amount": 0, "status": "소기각"},
    {"bond_type": "하자보수보증(5년)", "issuer": "서울보증보험", "bond_amount": 28559560, "coverage_period": "2017.01.31~2022.01.30", "judgment_amount": 0, "status": "소기각"},
    {"bond_type": "하자보수보증(10년)", "issuer": "서울보증보험", "bond_amount": 22847650, "coverage_period": "2017.01.31~2027.01.30", "judgment_amount": 0, "status": "소기각"}
  ],
  "liability_aggregation": [
    {"responsible_party": "분양자4인+미모아건설(공동)", "area_type": "채권양도 48세대(84.44%)",
     "warranty_year": "전체",
     "repair_cost_subtotal": 411787090, "repair_cost_adjusted": 354576382,
     "joint_liability_amount": None, "final_liability_amount": 283661104,
     "notes": "공용274M+전유137M=411M→양도비율84.44%→공용231M+전유123M=354M×80%=283,661,104원. 미모아건설 단독=301,854,652원(377,318,316×80%). 1차47세대277M@2019.1.11+2차1세대5.8M@2022.9.28. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "서울보증보험(소기각)", "area_type": "보증사고 미발생",
     "warranty_year": "2~10년차",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": None, "final_liability_amount": 0,
     "notes": "보험계약자=코리아신탁→계약자변경절차 미이행→보증사고 미발생→전액 기각. 보증금액 합계114,238,240원 전부 미인용"}
  ],
  "metadata": {
    "total_defect_items_found": 4, "has_appendix_table": True,
    "appendix_pages": "별지1(채권양도세대 목록), 별지2(하자 목록별 하자보수비 집계표), 별지3(채권양도세대 전유부분) - 7페이지",
    "extraction_confidence": "medium",
    "extraction_notes": "43/43페이지(OCR 품질 중간, 바코드 노이즈 다수). 소규모 아파트+오피스텔 복합(1동 56세대). 주요 판시: (1)관리단 당사자표시정정 허용(§23①), (2)선시공후분양→사용승인도면 기준 유지, (3)허가도면→사용승인도면 없으면 하자판정 기준, (4)서울보증보험 소 기각(보험계약자 변경절차 미이행→보증사고 미발생), (5)자백간주(미모아건설), (6)코리아신탁 관리형토지신탁→신탁사업 종료합의, (7)책임제한 80%"
  }
}

p069 = {
  "project": {
    "project_id": "P069", "case_no": "2020가합504874", "case_name": "하자보수금 등",
    "project_name": "모종캐슬어울림3단지", "location": "아산시 모종남로22번길 11(모종동)",
    "total_units": 516, "total_buildings": 6, "use_approval_date": "2017-02-06",
    "lawsuit_date": "2020-01-16", "judgment_date": "2022-09-22",
    "court_name": "서울중앙지방법원", "court_division": "제47민사부"
  },
  "parties": [
    {"party_name": "모종캐슬어울림3단지 입주자대표회의", "party_role": "원고",
     "representative": "김승래(회장)", "law_firm": "법무법인 청맥(담당변호사 박영규)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.971217},
    {"party_name": "군인공제회", "party_role": "피고_분양자",
     "representative": "김도호(이사장)", "law_firm": "법무법인(유한) 정률(담당변호사 강수재,강형석,송종호)",
     "construction_scope": "분양자(사업주체). 집합건물법§9①+민법§667. 민법 연5%(비상인)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 정률(담당변호사 강수재,강형석,송종호)",
     "construction_scope": "하자보수보증(2/3/5/10년). 책임제한80%. 제척기간 독립(보증채권≠손배채권)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "롯데건설 주식회사", "party_role": "피고들 보조참가인(시공사)",
     "representative": "하석주(대표이사)", "law_firm": "법무법인(유한) 정률",
     "construction_scope": "시공사(보조참가인). 직접 피고 아님",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주식회사 종합건축사사무소고우건축", "party_role": "피고1 보조참가인(설계사)",
     "representative": "양승관(사내이사)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "construction_scope": "설계사(보조참가인). 직접 피고 아님. 대피공간 바닥면적 중심선치수 주장→인용",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "대피공간_바닥면적_중심선치수", "work_type_major": "건축/설계",
     "work_type_detail": "대피공간 바닥면적 2㎡ 미달 주장. 감정인: 안목치수(내부)→전 평형 2㎡ 미달→하향식 피난구 설치 비용. 법원: (1)건축법§84+시행령§119①③: 벽 중심선 기준 산정, (2)주택법 안목치수 규정=설계 원칙(≠하자판정 기준), (3)법제처 2019.5.14 해석=§119①③나목 적용배제(벽 중심선 유지), (4)중심선치수→2㎡ 이상→하자 아님",
     "location_category": "전유부분", "location_sub": "대피공간",
     "defect_type": "설계", "warranty_year": "변경시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "중심선치수 기준→2㎡ 이상→하자 아님", "secondary_causes": ["건축법§84+시행령§119①③","법제처 해석(사업승인 이후)"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "타일부착강도_시험방법_적정", "work_type_major": "건축",
     "work_type_detail": "공용231, 전유116,117. 피고: (1)표준시방서=공사 중 품질검사 기준(≠4년 후), (2)바닥타일 기준 없음, (3)무작위 시험체 부적절(두들김 검사 필요), (4)KS L 1592 평균값 적용, (5)EV홀=사용과실. 법원: (1)시일 경과→부착강도 약화 과학적 근거 없음, (2)벽/바닥 구분 없이 검사규정, (3)무작위 선정=공정성 확보, (4)들뜸 타일 제외+평활 부위 선정, (5)KS L 1592=시공 후 하자판정 기준 아님, (6)컷팅 중 탈락→부착강도 현저 부족 의제, (7)600㎡당 1장 미달→표본수량 제한 불가피→3,600㎡ 한정 배척",
     "location_category": "공용/전유", "location_sub": "EV홀/계단실/욕실",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "감정인 시험방법 적정+컷팅 탈락=부착강도 부족 의제", "secondary_causes": ["무작위 선정=공정성","시일 경과 근거 없음"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "대피공간_도어체크_미시공_하자제외", "work_type_major": "소방/안전",
     "work_type_detail": "[전유95] 대피공간 방화문 도어체크 미설치. P067과 반대 결론. 법원: (1)준공도면 '부속철물 일체'≠도어체크 포함(설계사 확인), (2)피난방화구조규칙§14②①: 닫힌 상태 유지→대피공간=닫힌 상태 통상적, (3)국토부 2018 이전 지침: 대피공간=최종목적지→도어체크 불필요, (4)2018.1.23 이후 건축허가분부터 적용→이 사건 아파트 적용 외→하자 제외",
     "location_category": "전유부분", "location_sub": "대피공간 방화문",
     "defect_type": "미시공", "warranty_year": "변경시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "국토부 2018 이전 지침+설계사 확인→도어체크 하자 제외", "secondary_causes": ["대피공간=최종목적지","2018.1.23 이후 건축허가분부터"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "선보수비용_하자보수비_제외", "work_type_major": "건축",
     "work_type_detail": "[공용226] 타일보수+안전매트(9,960,500원), [전유111] 누수방수+도배(14,262,000원). 법원: (1)감정인=원고 제출 자료만 집계(실질 판단 미이행), (2)실제 시공 여부·적정범위 확인 불가, (3)하자담보책임기간 도과 후 발생 추정→하자보수비 제외",
     "location_category": "공용/전유", "location_sub": "타일/누수",
     "defect_type": "기타", "warranty_year": "2년차", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "감정인 실질 판단 미이행+책임기간 도과→제외", "secondary_causes": ["원고 자료만 집계","증빙 부족"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "액체방수_공사시방서_두께기준", "work_type_major": "방수",
     "work_type_detail": "[공용232,234,114,115] 액체방수 두께 부족. 공사시방서 기준: 벽체6mm, 바닥10mm, 1종 바닥20mm. 피고: 2013 표준시방서 4mm 적용+노무비 제외. 법원: (1)공사시방서 명기 두께=우선 적용, (2)1999/2006 두께 삭제=현실적 이유(성능 무관계 아님), (3)2013 4mm=부착강도 측정용 최소(≠적정 시공), (4)노무비 포함(운반·배합·비빔·바름 증가), (5)전체 노무비 고려(바름 공정 한정 배척)",
     "location_category": "공용부분", "location_sub": "지하주차장/옥상/욕실",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "공사시방서 두께 기준 우선+노무비 포함", "secondary_causes": ["2013 4mm=측정용 최소","1999 삭제=현실적 이유"], "liability_limit_applied": True, "liability_ratio": 0.80}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 328117554, "coverage_period": "2017.02.06~2019.02.05", "judgment_amount": 242740403, "status": "하자303M×80%=242M<보증금328M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 874980144, "coverage_period": "2017.02.06~2020.02.05", "judgment_amount": 148438692, "status": "하자185M×80%=148M<보증금874M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 546862589, "coverage_period": "2017.02.06~2022.02.05", "judgment_amount": 147968814, "status": "하자184M×80%=147M<보증금546M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 437490071, "coverage_period": "2017.02.06~2027.02.05", "judgment_amount": 115805340, "status": "하자144M×80%=115M<보증금437M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "군인공제회(분양자)", "area_type": "채권양도 501세대(97.1217%)",
     "warranty_year": "전체",
     "repair_cost_subtotal": 2367425825, "repair_cost_adjusted": 2299957742,
     "joint_liability_amount": None, "final_liability_amount": 1839966193,
     "notes": "공용1,732M+전유635M=2,367M→양도비율97.12%→공용1,682M+전유617M=2,299M×80%=1,839,966,193원. @2020.2.1. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2/3/5/10년)",
     "warranty_year": "2~10년차",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 636781469, "final_liability_amount": 654953249,
     "notes": "합계654M(2년242M+3년148M+5년147M+10년115M). 공동636M(군인공제회와)+단독18M. 500M@2020.2.1+136M@2021.7.23. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1~5(공용/전유 하자항목별, 세대별, 미양도세대, 세대목록) - 11페이지",
    "extraction_confidence": "high",
    "extraction_notes": "32/43페이지(별지 11페이지 제외). 주요 판시: (1)대피공간 바닥면적=중심선치수→하자 아님(P067과 다른 결론), (2)타일 부착강도 시험방법 적정(무작위+컷팅탈락=부족의제), (3)대피공간 도어체크 미시공→하자 제외(P067과 반대 결론: 국토부 2018 이전 지침), (4)선보수비용 제외(감정인 실질 판단 미이행), (5)액체방수 공사시방서 두께 기준+노무비 포함, (6)무늬코트 상도 미도색 하자 인정(수성펜 시험), (7)조경 고사목=시공상 하자(책임제한 고려), (8)균열보수 재료비 감액(시중 물가 2개사 비교), (9)에폭시라이닝 3mm=하자(표준시방서), (10)태양광집열판→기존 위치 재설치 비용만 인정, (11)뿜칠 마감재=암면(퍼라이트계 아님), (12)도어스토퍼 미설치=하자(기능상 예상가능), (13)욕실 세면대 코킹 미시공=하자, (14)뒤채움 부족+부착강도 부족=별개 하자(중복 아님), (15)책임제한 80%"
  }
}

for name, data in [("P068", p068), ("P069", p069)]:
    path = os.path.join(BASE, f"{name}_judgment.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{name} saved -> {path}")
print("\nP068-P069 saved successfully!")
