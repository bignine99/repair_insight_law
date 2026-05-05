import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

p070 = {
  "project": {
    "project_id": "P070", "case_no": "2020가합508289", "case_name": "하자보수금 등 청구",
    "project_name": "힐스테이트은파아파트", "location": "군산시 옥산면 월명로 45(당북리)",
    "total_units": 449, "total_buildings": None, "use_approval_date": "2015-09-01",
    "lawsuit_date": "2020-02-11", "judgment_date": "2023-01-26",
    "court_name": "서울중앙지방법원", "court_division": "제47민사부"
  },
  "parties": [
    {"party_name": "힐스테이트은파아파트 입주자대표회의", "party_role": "원고",
     "representative": "두건민(회장)", "law_firm": "법무법인 태성(담당변호사 박영은,이나연,하혜용)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.85746},
    {"party_name": "현대엔지니어링 주식회사", "party_role": "피고_시공사(집합건물법§9①③ 직접책임)",
     "representative": "홍현성(대표이사)", "law_firm": "법무법인(유한) 한결(담당변호사 박건률)",
     "construction_scope": "시공사. 조합으로부터 양수한 채권 무효(총회결의 하자)→주위적 청구 기각. 예비적 청구 인용: 조합 해산(2020.4)→집합건물법§9①③ 시공사 직접책임. 민법 연5%",
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 한결(담당변호사 박건률)",
     "construction_scope": "하자보수보증(1~10년). 보증채권=독립→제척기간 도과 별도 적용. 책임제한75%",
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "군산2차현대엠코지역주택조합", "party_role": "사업주체(분양자, 해산)",
     "representative": None, "law_firm": None,
     "construction_scope": "사업주체(지역주택조합). 2020.4.19 해산결의→해산인가→집합건물법§9①③ 시공사 직접책임 발생 근거",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주식회사 승일실업", "party_role": "피고보조참가인(하도급사)",
     "representative": "이원영(대표이사)", "law_firm": None,
     "construction_scope": "발코니·옥상 난간대 공사 하도급사. 보조참가인",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "조합_채권양도_총회결의_하자", "work_type_major": "법리",
     "work_type_detail": "주위적 청구: 조합→원고 채권양도(2019.12.2). 조합=비법인사단→총유재산 처분=총회결의 필요(민법§276, 96다18656). 2020.4.19 해산총회에서 채권양도 추인 결의 여부→증거 부족→무효→주위적 청구 기각",
     "location_category": "법리", "location_sub": "채권양도 효력",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "총회결의 하자→채권양도 무효→주위적 청구 기각", "secondary_causes": ["비법인사단 총유(96다18656)","해산총회 추인 증거 부족"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "시공사_직접책임_집합건물법§9①③", "work_type_major": "법리",
     "work_type_detail": "예비적 청구: 조합 해산(2020.4)→집합건물법§9①③ '해산' 사유→시공사 직접 손해배상책임. 채권양도세대 385세대(85.746%) 3차수 채권양도+채권양도통지. 제척기간: 1차=2018.8.23(2년 경과 후), 2차=2020.9.1(5년 만료일=초일불산입→제척기간 내), 3차=2022.5.6(5년 경과 후)",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "조합 해산→시공사 직접책임(§9①③)", "secondary_causes": ["3차수 채권양도","초일불산입(§157)"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "준공내역서_설계도서_보충적_하자기준", "work_type_major": "건축/방수",
     "work_type_detail": "공용105,109,118,216,219,224,230. 준공내역서=수량산출서→설계도서 포함(주택설계도서작성기준§3①+§10②). 준공도면에 도막방수 두께·자재 미표기→준공내역서에 두께 기재(우레탄3mm 등)→보충적 하자판정 기준. 2006년 표준시방서 사용량≒2013년 두께 기준→감정 적정",
     "location_category": "공용부분", "location_sub": "도막방수/에폭시/미장",
     "defect_type": "변경시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "준공내역서=설계도서(수량산출서)→보충적 하자 판정", "secondary_causes": ["주택설계도서작성기준§10②","시설물안전법시행규칙§20"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "선보수비_제외", "work_type_major": "기타",
     "work_type_detail": "공용22,70,84,104. 선보수비 합계2,447,500원. 감정인: 원고 제출 자료만 집계→실질적 판단 미이행+하자범위·정도·원인 확인 불가→하자보수비 제외",
     "location_category": "공용부분", "location_sub": "EV홀/부대시설",
     "defect_type": "기타", "warranty_year": "2년차", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "감정인 실질 판단 미이행→증거 부족→제외", "secondary_causes": ["선보수 완료 후 하자 확인 불가"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "액체방수_두께부족", "work_type_major": "방수",
     "work_type_detail": "공용125,126,138,140,161,233, 전유71. 2006년 표준시방서 기준 바닥5층·벽4층→방수모르타르 6mm 누락. 1999 두께 삭제=현실적 이유(성능 무관계 아님). 2013 4mm=부착강도 측정용 최소(≠적정 시공). 모르타르 단독시공 노무비 적용 적정",
     "location_category": "공용/전유", "location_sub": "각동/옥상/욕실",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "2006 표준시방서 기준 적정+노무비 포함", "secondary_causes": ["1999 삭제=현실적 이유","2013 4mm=측정용 최소"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "무늬코트_상도_미시공", "work_type_major": "도장",
     "work_type_detail": "공용177. 준공도면 구체적 지시 없음→2006 표준시방서 보충 적용. 수성펜 시험: 상도 미도색 판정. 내부 벽면→외부 환경 비노출→풍화 소실 부정. 롤러칠 기준(표준품셈)→뿜칠공법 부적절",
     "location_category": "공용부분", "location_sub": "벽체/천정",
     "defect_type": "미시공", "warranty_year": "미시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "표준시방서 보충 적용+수성펜 시험 적정", "secondary_causes": ["내부 비노출→풍화 부정","롤러칠 기준"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "대피공간_표시_미시공", "work_type_major": "건축/안전",
     "work_type_detail": "전유78. 준공도면 미표기→발코니구조변경절차§3①: 갑종방화문 표지판 설치 의무. 시공사: 설계도면 검토→관련법령 기준 충족 의무→민법§669 단서(면제 불가)",
     "location_category": "전유부분", "location_sub": "대피공간",
     "defect_type": "미시공", "warranty_year": "미시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "법령상 의무→설계 미지시에도 시공사 책임(§669 단서)", "secondary_causes": ["발코니구조변경절차§3①"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "보증채권_제척기간_독립", "work_type_major": "법리",
     "work_type_detail": "피고 보증공사: 제척기간 도과로 소멸한 손배청구권→보증금도 소멸 주장. 법원: 구분소유자 손배청구권≠입대의 하자보수청구권≠보증금청구권→별개 권리(2010다65436). 제척기간 도과→손배청구권 소멸하더라도 보증금청구권 미소멸→보증금 전액 인용",
     "location_category": "법리", "location_sub": "보증금 독립",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "보증금청구권=독립(손배 제척기간 무관)", "secondary_causes": ["2010다65436","2012다107662"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 202555990, "coverage_period": "사용검사일~1년", "judgment_amount": 75939440, "status": "하자101M×75%=75M<보증금202M"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 506389975, "coverage_period": "사용검사일~2년", "judgment_amount": 153786894, "status": "하자205M×75%=153M<보증금506M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 405111979, "coverage_period": "사용검사일~3년", "judgment_amount": 1612380, "status": "하자2.1M×75%=1.6M<보증금405M"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 303833984, "coverage_period": "사용검사일~4년", "judgment_amount": 28134093, "status": "하자37M×75%=28M<보증금303M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 303833984, "coverage_period": "사용검사일~5년", "judgment_amount": 3988352, "status": "하자5.3M×75%=3.9M<보증금303M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 303833984, "coverage_period": "사용검사일~10년", "judgment_amount": 64074652, "status": "하자85M×75%=64M<보증금303M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "현대엔지니어링(시공사 직접책임)", "area_type": "채권양도 385세대(85.746%)",
     "warranty_year": "전체(제척기간 도과 공제 후)",
     "repair_cost_subtotal": 1882621456, "repair_cost_adjusted": 1443824409,
     "joint_liability_amount": None, "final_liability_amount": 1082868306,
     "notes": "공용1,227M+전유655M=1,882M→제척기간 도과 공제→공용974M+전유469M=1,443M×75%=1,082,868,306원. 1차358세대1,017M@2018.8.24+2차25세대65M@2020.9.2+3차2세대0.29M@2022.5.7. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(1~10년)",
     "warranty_year": "1~10년차",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 157703424, "final_liability_amount": 327535811,
     "notes": "합계327M(1년75M+2년153M+3년1.6M+4년28M+5년3.9M+10년64M). 공동157M(현대엔지니어링과)+단독169M. 보증금청구권=독립(제척기간 무관). 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~5(공용/전유 하자목록별, 전유부분 제척기간 도과표, 채권양도세대 전유부분, 전유부분 하자보수비) - 21페이지",
    "extraction_confidence": "high",
    "extraction_notes": "33/54페이지(별지 21페이지 포함). 지역주택조합 사례(군산). 주요 판시: (1)조합→원고 채권양도 무효(총회결의 하자)→주위적 청구 기각, (2)예비적 청구: 조합 해산→시공사 직접책임(§9①③), (3)준공내역서=설계도서(수량산출서)→보충적 하자 기준, (4)선보수비 제외, (5)액체방수 2006 표준시방서 기준+노무비 포함, (6)무늬코트 상도 수성펜 시험 적정, (7)조경 고사목=시공상 하자(3년차), (8)대피공간 표시 미시공→법령상 의무(§669 단서), (9)보증금청구권=독립(손배 제척기간 무관), (10)제2차 5년차 제척기간: 초일불산입→만료일=통지도달일→기간 내, (11)책임제한 75%"
  }
}

p071 = {
  "project": {
    "project_id": "P071", "case_no": "2020가합534226", "case_name": "손해배상(기)",
    "project_name": "공덕자이아파트", "location": "서울 마포구 마포대로24길 16(아현동)",
    "total_units": 963, "total_buildings": 16, "use_approval_date": "2015-04-24",
    "lawsuit_date": "2020-05-12", "judgment_date": "2023-09-13",
    "court_name": "서울중앙지방법원", "court_division": "제45민사부"
  },
  "parties": [
    {"party_name": "공덕자이아파트 입주자대표회의", "party_role": "원고",
     "representative": "박길순(회장)", "law_firm": "법무법인 황해(담당변호사 이나윤)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9294},
    {"party_name": "아현제4구역주택재개발정비사업조합", "party_role": "피고_분양자(조합)",
     "representative": "김진규(전문조합관리인)", "law_firm": None,
     "construction_scope": "분양자(사업주체). 재개발정비사업조합. 일부 조합원 아파트 공급의무 불이행→소유권보존등기 미마무. 구 집합건물법§9+민법§667~671. 시공사와 공동책임",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "지에스건설 주식회사", "party_role": "피고_시공사",
     "representative": "허창수,임병용(대표이사)", "law_firm": "법무법인(유한) 바른(담당변호사 강주헌)",
     "construction_scope": "시공사. 조합과 공동 손해배상책임. GS건설 시공사 중복청구 부분(2,387M) 소각하→유효 청구 범위 한정",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 바른(담당변호사 강주헌)",
     "construction_scope": "하자보수보증(1~10년). 보증채권자: 마포구청장→원고 변경. 책임제한85%",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "P071_본문미추출_별지40p", "work_type_major": "건축/설비",
     "work_type_detail": "판결문 46페이지 중 본문 7페이지(1~6,32)만 추출, 별지 40페이지(7~31,33~46) 미추출. 공용부분 하자보수비 3,402,858,831원+전유부분 3,885,193,193원+산안비 5,349,000원=총 7,293,401,024원 청구. 최종 인용: 조합+시공사 공동 3,374,075,965원",
     "location_category": "공용/전유", "location_sub": "전체",
     "defect_type": "종합", "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "본문 미추출로 개별 하자 분석 불가", "secondary_causes": ["별지 40페이지 미추출"], "liability_limit_applied": True, "liability_ratio": 0.85}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 623315054, "coverage_period": "2015.04.24~2016.04.23", "judgment_amount": None, "status": "보증금액 확인(인용 상세 미추출)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1558287635, "coverage_period": "2015.04.24~2017.04.23", "judgment_amount": None, "status": "보증금액 확인"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1246630108, "coverage_period": "2015.04.24~2018.04.23", "judgment_amount": None, "status": "보증금액 확인"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 934972581, "coverage_period": "2015.04.24~2019.04.23", "judgment_amount": None, "status": "보증금액 확인"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 934972581, "coverage_period": "2015.04.24~2020.04.23", "judgment_amount": None, "status": "보증금액 확인"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 934972581, "coverage_period": "2015.04.24~2025.04.23", "judgment_amount": None, "status": "보증금액 확인"}
  ],
  "liability_aggregation": [
    {"responsible_party": "조합+GS건설(공동)", "area_type": "채권양도(92.94%)",
     "warranty_year": "전체",
     "repair_cost_subtotal": 7293401024, "repair_cost_adjusted": 6778298353,
     "joint_liability_amount": None, "final_liability_amount": 3374075965,
     "notes": "주문: 조합+GS건설 공동 3,374,075,965원. 그중 3,080,538,909원@2020.5.12+293,537,056원@2023.5.27/31. 민법 연5%→판결선고일 후 연12%. GS건설 중복청구(2,387M) 소각하. 책임제한85% 적용"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자",
     "warranty_year": "1~10년차",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 1171881568, "final_liability_amount": 1255310954,
     "notes": "공동1,171,881,568원(조합+GS건설과)+단독83,429,386원. 합계1,255,310,954원. @2020.5.12. 상법 연6%→판결선고일 후 연12%. 보증금총액6,233,150,540원"}
  ],
  "metadata": {
    "total_defect_items_found": 1, "has_appendix_table": True,
    "appendix_pages": "별지 40페이지(미추출: 7~31,33~46페이지). 본문 7페이지만 추출",
    "extraction_confidence": "low",
    "extraction_notes": "7/46페이지만 추출(별지 40p 미추출). 재개발정비사업조합 사례(서울 마포 공덕). 963세대 16동 대형 단지. 구 집합건물법(2012.12.18 개정 전) 적용. 주요 판시: (1)GS건설 중복청구 2,387M 소각하, (2)조합+시공사 공동책임, (3)보증공사 공동1,171M+단독83M, (4)책임제한85%, (5)보증총액6,233M. 하자 상세=별지 미추출으로 분석 불가→재OCR 필요"
  }
}

for name, data in [("P070", p070), ("P071", p071)]:
    path = os.path.join(BASE, f"{name}_judgment.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{name} saved -> {path}")
print("\nP070-P071 saved successfully!")
