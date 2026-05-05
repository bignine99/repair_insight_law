import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# ── P064: 가락마을 11단지 (세종) ──
p064 = {
  "project": {
    "project_id": "P064", "case_no": "2020가합106682", "case_name": "하자보수금 등 청구",
    "project_name": "가락마을11단지", "location": "세종특별자치시 마음로 152(고운동)",
    "total_units": 607, "total_buildings": 9, "use_approval_date": "2016-02-17",
    "lawsuit_date": "2020-08-05", "judgment_date": "2023-10-11",
    "court_name": "대전지방법원", "court_division": "제11민사부"
  },
  "parties": [
    {"party_name": "가락마을 11단지 입주자대표회의", "party_role": "원고",
     "representative": "윤기섭(회장)", "law_firm": "법무법인 태성(담당변호사 박영은, 김민정)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9682},
    {"party_name": "주식회사 다원개발", "party_role": "피고_분양자(시행사)",
     "representative": "이일재(대표이사)", "law_firm": "법무법인 예헌(담당변호사 조성규)",
     "construction_scope": "분양자. 집합건물법§9①+민법§667 하자담보책임. 자산 802억, 자본 585억, 법인세 납부 중→무자력 부정. 개정 집합건물법 적용(2013.6.19 시행 후 분양)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "중흥토건 주식회사", "party_role": "피고_시공사(소각하)",
     "representative": "장세면(대표이사)", "law_firm": "법무법인 예헌(담당변호사 조성규)",
     "construction_scope": "시공사. 개정 집합건물법§9③: 다원개발 무자력 미인정(자산802억)→시공사 직접 책임 부정→소 각하",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 예헌(담당변호사 조성규)",
     "construction_scope": "하자보수보증(1/2/3/4/5/10년). 보증금합계 2,946,544,520원. 책임제한 80%. 보증채권자: 행정중심복합도시건설청장→원고. 주택법 기준 연차구분(개정 집합건물법 시행 전 보증계약). 제척기간 독립(2010다65436)",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층간균열_충전식_저가보수재", "work_type_major": "구조",
     "work_type_detail": "[공용1-1] 각동 외벽 균열. 최초감정: 충전식 275M. 최종감정: 표면처리 87M. 법원: (1)층간균열=구조체 균열→중요 하자, (2)장기 방치→철근부식·내구력 감소, (3)방수키 시공=누수만 방지(외기유입·결로·단열 미차단), (4)코어 채취 사진→일체화 부족, (5)건설감정실무(2016): 층간균열→충전식. 다만 저가 보수재 단가 적용(소 제기 시점 물가지): 258,212,895원",
     "location_category": "공용부분", "location_sub": "외벽/옥상/옥탑/계단실/지하주차장",
     "defect_type": "부실시공", "warranty_year": "10년차", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "충전식 공법 유지+저가 보수재 단가 적용(258M)", "secondary_causes": ["최종감정(표면처리) 배척","건설감정실무(2016) 충전식 원칙"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "준공내역서_설계도서_인정", "work_type_major": "방수",
     "work_type_detail": "[변경시공44] 지하주차장 지붕 페트로이중복합방수 두께 부족+[변경시공9] 액체방수 부족+[사용검사후17] 휀룸실 휀장비 기초패드 누락. 법원: (1)주택 설계도서 작성기준§10②+시설안전법§9→준공내역서=설계도서(수량산출서), (2)준공도면 보충 기준→하자 인정, (3)다만 하자보수비 상한=준공내역서 직접비·간접비 기준(변경시공44: 57,021,320원)",
     "location_category": "공용부분", "location_sub": "지하주차장/필로티/EV PIT",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "준공내역서=설계도서→준공도면 보충→하자 인정", "secondary_causes": ["시설안전법§9+시행령§6 별표2","하자보수비 상한=준공내역서 기준"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "무늬코트_일부미시공", "work_type_major": "건축",
     "work_type_detail": "[공용10-1] 계단실/EV홀 무늬코트 상도 코팅 일부 미시공(11,995,049원). 원고: 전부 미시공. 법원: 벽산페인트 총 25말 납품 확인→29말 부족→일부 미시공 인정(전부 미시공 배척). 감정인 판단 합리적",
     "location_category": "공용부분", "location_sub": "계단실/EV홀",
     "defect_type": "미시공", "warranty_year": "변경시공", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "납품 25말 확인→29말 부족분 일부 미시공(전부 미시공 배척)", "secondary_causes": ["벽산페인트 납품확인서"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "미조사세대_사용검사전_하자_인정", "work_type_major": "기타",
     "work_type_detail": "감정인 미조사 124세대의 전유부분 사용검사 전 하자(각 1,952,729원). 감정인: 미조사→하자 없음. 법원: (1)동일 설계·시공→유형적 하자→표본 조사 기반 전 세대 인정 가능(판례), (2)사용검사 전 하자=직접 조사 불요(균열·누수 불요), (3)483세대 조사→전부 동일 금액(1,952,729원)→124세대도 동일 적용",
     "location_category": "전유부분", "location_sub": "전 세대",
     "defect_type": "기타", "warranty_year": "사용검사 전", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "미조사세대=표본 조사 기반 전 세대 하자 인정(유형적 하자)", "secondary_causes": ["483세대 동일 금액→124세대 확장"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "개정집합건물법_시공사소각하", "work_type_major": "기타",
     "work_type_detail": "중흥토건(시공사) 소 각하. 개정 집합건물법 적용(2013.7.25 분양계약→시행 후). 분양자 다원개발: 자산 802억, 자본 585억, 법인세 납부 중→무자력 부정→§9③ 요건 미충족",
     "location_category": "법리", "location_sub": "시공사 책임",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "다원개발 무자력 부정(자산802억)→시공사 직접 책임 불가", "secondary_causes": ["개정 집합건물법§9③ 요건 미충족"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 294654452, "coverage_period": "2016.02.17~2017.02.16", "judgment_amount": 192356300, "status": "하자240M×80%=192M<보증금294M"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 736636130, "coverage_period": "2016.02.17~2018.02.16", "judgment_amount": 163640966, "status": "하자204M×80%=163M<보증금736M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 589308904, "coverage_period": "2016.02.17~2019.02.16", "judgment_amount": 266710, "status": "하자0.33M×80%=0.26M<보증금589M"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 441981678, "coverage_period": "2016.02.17~2020.02.16", "judgment_amount": 43189816, "status": "하자53M×80%=43M<보증금441M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 441981678, "coverage_period": "2016.02.17~2021.02.16", "judgment_amount": 39832806, "status": "하자49M×80%=39M<보증금441M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 441981678, "coverage_period": "2016.02.17~2026.02.16", "judgment_amount": 281345558, "status": "하자351M×80%=281M<보증금441M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "다원개발(분양자)", "area_type": "채권양도 587세대(96.82%)",
     "warranty_year": "전체(2,3년차 제척기간 도과분 제외)",
     "repair_cost_subtotal": 2783577202, "repair_cost_adjusted": 2267163970,
     "joint_liability_amount": None, "final_liability_amount": 1813731176,
     "notes": "공용1,419M+전유1,364M=2,783M→양도비율96.82%→공용1,374M+전유1,321M-제척기간도과(공용296M+전유132M)=2,267M×80%=1,813,731,176원. 1차(280세대/46.81%): 876,983,332원, 2차(307세대/50.00%): 936,747,844원. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(주택법 기준 1~10년)",
     "warranty_year": "1~10년차",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 354874886, "final_liability_amount": 720632156,
     "notes": "합계720M(1년192M+2년163M+3년0.26M+4년43M+5년39M+10년281M). 공동354M(다원개발과)+단독365M. 제척기간 독립(2010다65436). 주택법 기준 연차구분(보증계약 기준). 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1(채권양도세대 정리표), 별지2-1(총괄표/집합건물법), 별지2-2(총괄표/주택법), 별지3-1~5-1(공용/전유 집계표) - 44페이지 별지",
    "extraction_confidence": "high",
    "extraction_notes": "42/86페이지 추출(별지 44페이지). 주요 판시: (1)층간균열 충전식+저가 보수재 단가(258M), (2)준공내역서=설계도서(P058과 동일 법리), (3)미조사세대 사용검사 전 하자 인정(유형적 하자→표본 조사 기반 확장), (4)무늬코트 일부 미시공(납품확인서→25말/54말), (5)마이너찬넬 미시공 하자 제외(설계도면 지시 없음+부가적 설비), (6)AD/PD/EPS 초벌마감 미실시 하자 제외(설계지시 없음+기능 지장 없음), (7)자동문 유리두께 하자 제외(5mm/8mm 해석), (8)BUS DUCT 진동방지기구 하자 제외, (9)개정 집합건물법 적용(분양일 기준), (10)중흥토건 소 각하(무자력 부정: 802억), (11)책임제한 80%, (12)607세대 9동(세종시), (13)대전지방법원"
  }
}

# ── P065: 첫마을1단지 (세종) ──
p065 = {
  "project": {
    "project_id": "P065", "case_no": "2020가합108770", "case_name": "손해배상(기)",
    "project_name": "첫마을1단지퍼스트프라임", "location": "세종특별자치시 노을3로 14(한솔동)",
    "total_units": 895, "total_buildings": 11, "use_approval_date": "2011-11-30",
    "lawsuit_date": "2020-09-28", "judgment_date": "2023-08-24",
    "court_name": "대전지방법원", "court_division": "제12민사부"
  },
  "parties": [
    {"party_name": "첫마을1단지아파트입주자대표회의", "party_role": "원고",
     "representative": "구종덕(회장)", "law_firm": "법무법인 중추(담당변호사 소준)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.944506},
    {"party_name": "한국토지주택공사", "party_role": "피고_분양자(LH)",
     "representative": "이한준(사장)", "law_firm": "법무법인 공유(담당변호사 이창록)",
     "construction_scope": "사업주체/분양자. 구 집합건물법§9①+민법§667~671 하자담보책임. 설계+분양 주체. 스프링클러 배관 설계상 하자(M형 동관 공식 취약→사용검사 전 하자). 사용검사 전 하자+10년차 하자만 청구(1~5년차 기 보수/합의)",
     "liability_ratio": 0.50, "area_assignment_ratio": None},
    {"party_name": "금호건설 주식회사", "party_role": "피고보조참가인(시공사)",
     "representative": "서재환(대표이사)", "law_firm": "법무법인 한샘(담당변호사 김한수, 옥종호)",
     "construction_scope": "시공사(보조참가인). LH로부터 도급받아 시공. 소송비용 중 보조참가 부분 30% 원고, 70% 금호건설 부담",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "스프링클러_배관_설계상하자", "work_type_major": "소방",
     "work_type_detail": "스프링클러 배관 누수(3,300,040,831원). M형 동관(구리)→공식 부식→누수. 피고: 3년차 소화설비 하자→제척기간 도과. 법원: (1)M형 동관=공식 취약 재질→설계상 하자(사용검사 전 하자), (2)호칭지름 25A뿐 아니라 전체 배관 교체 필요(부식 진행 중/안전장치), (3)스프링클러=공용부분(전유부분 내 설치분 포함: 공동주택관리법+하자판정기준§6의2②), (4)표본 조사 기반 전체 산정 허용, (5)보수비: 세대내 2,349M+공용부 950M=3,300M(원고 주장 3,534M 중 초과분 배척)",
     "location_category": "공용부분(전유부분 포함)", "location_sub": "전동 스프링클러 배관",
     "defect_type": "설계상 하자", "warranty_year": "사용검사 전", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "M형 동관=공식 취약→설계상 하자(사용검사 전)", "secondary_causes": ["KAIST 연구보고서(2017)","공식=산소농도차전지→배관 부식","전체 배관 교체(안전)"], "liability_limit_applied": True, "liability_ratio": 0.50}},
    {"defect_id": "방화문_세트별불합격률", "work_type_major": "소방/안전",
     "work_type_detail": "공용부/현관문/대피공간 방화문 성능 불량. 피고: 개별 불합격률 기준+재시공비 5,054,470원 공제+고철 이익 공제. 법원: (1)세트별 불합격률 적용(KS F 2268-1: 2개 시험체→1세트 의제→어느 하나 부적합→전체 부적합), (2)재시공비 미공제(원고가 감정비로 지급), (3)고철 이익 공제 인정",
     "location_category": "공용/전유", "location_sub": "계단실/현관문/대피공간",
     "defect_type": "부실시공", "warranty_year": "사용검사 전", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "세트별 불합격률 적용(KS F 2268-1)+고철 이익 공제", "secondary_causes": ["재시공비 미공제(원고 지급)"], "liability_limit_applied": True, "liability_ratio": 0.50}},
    {"defect_id": "타일뒤채움_100%_노무비포함", "work_type_major": "건축",
     "work_type_detail": "부대복리시설/세대 욕실 벽체 타일 뒤채움 부족(실제 48.27%/53.49%). 피고: 80% 기준+재료비 차액만. 법원: (1)시방서+표준시방서→빈틈없이 뒤채움 지시→100% 기준, (2)대한건축학회 지침 80%=최소 오차 발생률(목표 아님), (3)노무비 포함(모르타르 운반·배합·비빔·평활도 작업량 증가)",
     "location_category": "공용/전유", "location_sub": "부대복리시설/세대 욕실",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "뒤채움률 100% 기준+노무비 포함(시공비 차액)", "secondary_causes": ["80%=최소 오차율(목표 아님)","실제 48~53%→명백한 하자"], "liability_limit_applied": True, "liability_ratio": 0.50}},
    {"defect_id": "계단실방화문_유효너비_하자제외", "work_type_major": "건축",
     "work_type_detail": "계단실 방화문 유효너비 미달(문짝-문틀 870mm vs 기준 900mm). 법원: (1)건축물방화구조규칙→유효너비=문틀 안쪽 간(안목치수), (2)감정인: 최초→문틀간 920mm(하자 제외)→보완→문짝-문틀 870mm(하자 인정)=동일 규정 근거 상반 결론, (3)문짝-문틀 간격=유효너비 해석 부합 않음, (4)30mm 미달→대피 현실적 지장 없음→하자 제외",
     "location_category": "공용부분", "location_sub": "계단실 방화문",
     "defect_type": "미시공", "warranty_year": "사용검사 전", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "유효너비=안목치수(문틀 안쪽)→920mm≥900mm→하자 아님", "secondary_causes": ["감정인 상반 결론→합리적 근거 부족","30mm 미달→현실적 지장 없음"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {"responsible_party": "한국토지주택공사(LH/분양자)", "area_type": "채권양도 844세대(94.4506%)",
     "warranty_year": "사용검사 전+10년차(1~5년차 기 보수/합의)",
     "repair_cost_subtotal": 7203692789, "repair_cost_adjusted": 6802931091,
     "joint_liability_amount": None, "final_liability_amount": 3401465545,
     "notes": "공용4,907M+전유2,296M=7,203M→양도비율94.4506%→공용4,635M+전유2,167M=6,802M×50%=3,401,465,545원. 1차(675세대/76.00%): 2,733,728,186원 중 900M 선행+나머지 1,833M, 2~5차: 667,737,359원. 스프링클러 전체 교체 3,300M 포함. 소송비용: 원고 30%, 피고 70%. 민법 연5%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 4, "has_appendix_table": True,
    "appendix_pages": "별지1(하자보수비 목록표), 별지2(채권양도세대별 하자보수비), 별지3(총괄표) - 7페이지 별지",
    "extraction_confidence": "high",
    "extraction_notes": "28/35페이지 추출(별지 7페이지). 주요 판시: (1)LH 단독 피고(금호건설=보조참가인), (2)스프링클러 M형 동관=설계상 하자(사용검사 전)→전체 배관 교체 3,300M, (3)방화문 세트별 불합격률(KS F 2268-1)+고철 공제, (4)타일 뒤채움 100% 기준(80%=최소 오차율), (5)계단실 방화문 유효너비 하자 제외(안목치수 해석), (6)보통인부 고소할증 적용(건설감정실무), (7)노무비 포함 시공비 차액, (8)책임제한 50%(높은 감액률: 사용검사 후 약 9.5년 경과+스프링클러 설계 하자 고려), (9)895세대 11동(세종시 첫마을1단지), (10)대전지방법원"
  }
}

for name, data in [("P064", p064), ("P065", p065)]:
    path = os.path.join(BASE, f"{name}_judgment.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{name} saved -> {path}")
print("\nP064-P065 saved successfully!")
