import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

p066 = {
  "project": {
    "project_id": "P066", "case_no": "2020가합111377", "case_name": "손해배상(기)",
    "project_name": "양우내안애퍼스트힐아파트", "location": "충남 서산시 안견로 457(읍내동)",
    "total_units": 943, "total_buildings": 15, "use_approval_date": "2018-09-21",
    "lawsuit_date": "2020-08-12", "judgment_date": "2023-08-24",
    "court_name": "서울남부지방법원", "court_division": "제15민사부"
  },
  "parties": [
    {"party_name": "양우내안애퍼스트힐아파트 입주자대표회의", "party_role": "원고",
     "representative": "한상규(회장)", "law_firm": "법무법인 중추(담당변호사 소준)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.919393},
    {"party_name": "광문개발 주식회사", "party_role": "피고_분양자(시행사)",
     "representative": "고광정(사내이사)", "law_firm": "법무법인 공유(담당변호사 이창록)",
     "construction_scope": "분양자. 집합건물법§9①+민법§667. 무자력 부정→양우건설 소 기각",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "양우건설 주식회사", "party_role": "피고_시공사(소기각)",
     "representative": "고삼상,고문철(대표이사)", "law_firm": "법무법인 공유(담당변호사 이창록)",
     "construction_scope": "시공사. 집합건물법§9③: 광문개발 무자력 미인정→시공사 책임 부정→소 기각",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 공유(담당변호사 이창록)",
     "construction_scope": "하자보수보증(2/3/5/10년). 책임제한85%. 제척기간 독립(2009다23160)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "준공내역서_설계도서_인정", "work_type_major": "건축",
     "work_type_detail": "준공내역서=최종설계도서(준공도서). 시설물안전법§9+시행령§6 별표2. 준공도면 보충 해석 기준. 관련 항목: 저층부 외벽 몰딩, 지붕난간높이, 방수기구함 외함, 양수기함 외함, 1층E/V홀 벽체마감, 걸레받이, 천장뿜칠두께, 주차구획 라인마킹, 지하PIT벽체 보호몰탈, 전기실 출입문 콘크리트 인방, 센서등, 스프링클러 헤드, 욕실 벽체 타일면 몰탈두께 24mm 등. 합계 444,554,449원",
     "location_category": "공용/전유", "location_sub": "전체",
     "defect_type": "미시공/변경시공", "warranty_year": "혼합", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "준공내역서=설계도서→준공도면 보충 해석", "secondary_causes": ["주택 설계도서 작성기준§10","시설물안전법§9"], "liability_limit_applied": True, "liability_ratio": 0.85}},
    {"defect_id": "계단실내부_표면처리공법", "work_type_major": "구조",
     "work_type_detail": "[공용25-1] 각동 E/V홀 및 계단실 벽체 균열·누수. 원고: 충전식(내부 포함). 법원: 외벽=충전식, 계단실 내부=표면처리공법(누수위험 낮음). 건설감정실무: 외벽 한정. 변경후 18,118,654원(변경전 33,214,643원, △15,095,989원)",
     "location_category": "공용부분", "location_sub": "계단실/E/V홀",
     "defect_type": "부실시공", "warranty_year": "10년차", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "외벽=충전식, 내부=표면처리(감정인 보완의견 수용)", "secondary_causes": ["건설감정실무: 외벽 한정"], "liability_limit_applied": True, "liability_ratio": 0.85}},
    {"defect_id": "벽타일뒤채움_100%_노무비포함", "work_type_major": "건축",
     "work_type_detail": "벽체 타일 뒤채움 부족시공(실제 평균 48~53%). 피고: 80%+재료비만. 법원: (1)표준시방서 '빈틈없이 붙인다'→100% 기준, (2)대한건축학회 건축기술지침 80%=최소 오차(목표 아님), (3)노무비 포함(운반·배합·비빔·평활도 작업량 증가). 117,471,663원",
     "location_category": "전유부분", "location_sub": "욕실 벽체",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "뒤채움 100% 기준+노무비 포함", "secondary_causes": ["80%=최소 오차율"], "liability_limit_applied": True, "liability_ratio": 0.85}},
    {"defect_id": "발코니_걸레받이_하자제외", "work_type_major": "건축",
     "work_type_detail": "[추가전유2] 세대 발코니 걸레받이 마감 미시공(34,845,618원). 피고: 설계도서 지시 없음. 법원: (1)사용승인도면에 걸레받이 마감 지시 없음, (2)감정인 근거=세대 민원뿐, (3)통상적 기능 미달 아님→하자 제외(0원 감액)",
     "location_category": "전유부분", "location_sub": "발코니",
     "defect_type": "미시공", "warranty_year": "변경시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "설계도서 지시 없음+통상 기능 미달 아님→하자 제외", "secondary_causes": ["민원=하자 근거 불충분"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "시공사_무자력_부정_소기각", "work_type_major": "기타",
     "work_type_detail": "양우건설(시공사) 소 기각. 집합건물법§9③: 광문개발 무자력 미인정→시공사 직접 책임 불가",
     "location_category": "법리", "location_sub": "시공사 책임",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "광문개발 무자력 부정→시공사 직접 책임 불가", "secondary_causes": ["집합건물법§9③"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 597932258, "coverage_period": "2018.09.21~2020.09.20", "judgment_amount": 170281336, "status": "하자200M×85%=170M<보증금597M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1594486020, "coverage_period": "2018.09.21~2021.09.20", "judgment_amount": 132873536, "status": "하자156M×85%=132M<보증금1,594M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 996553762, "coverage_period": "2018.09.21~2023.09.20", "judgment_amount": 109671634, "status": "하자129M×85%=109M<보증금996M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 797243010, "coverage_period": "2018.09.21~2028.09.20", "judgment_amount": 481818706, "status": "하자566M×85%=481M<보증금797M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "광문개발(분양자)", "area_type": "채권양도 867세대(91.9393%)",
     "warranty_year": "전체(9차 2년 제척기간 도과분 제외)",
     "repair_cost_subtotal": 3927943289, "repair_cost_adjusted": 3608711256,
     "joint_liability_amount": None, "final_liability_amount": 3067404567,
     "notes": "공용2,393M+전유1,529M+산안비5M=3,927M→양도비율91.94%→공용2,200M+전유1,408M=3,608M×85%=3,067,404,567원. 900M@2020.8.13+나머지2,167M@2022.5.18. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2/3/5/10년)",
     "warranty_year": "2~10년차",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 824583475, "final_liability_amount": 894645212,
     "notes": "합계894M(2년170M+3년132M+5년109M+10년481M). 공동824M(광문개발과)+단독70M. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 집계표), 별지2(전유부분 집계표), 별지3(세대별 전유부분), 별지4(미양도세대) - 24페이지",
    "extraction_confidence": "high",
    "extraction_notes": "47/71페이지 추출. 주요 판시: (1)준공내역서=설계도서(P064와 동일 법리), (2)계단실 내부 균열→표면처리(외벽≠내벽), (3)벽타일 뒤채움 100%+노무비 포함, (4)발코니 걸레받이 하자 제외, (5)양우건설 소 기각(무자력 부정), (6)PE필름 노무비 포함(2020 표준품셈), (7)결로·곰팡이 하자 인정(책임제한 요소), (8)칼라쉬트 강판 변경시공=하자, (9)액체방수 두께 기준(1994 표준시방서 벽6mm/바닥10mm), (10)바닥 마감재 두께 10mm=지정바닥재 두께, (11)책임제한 85%, (12)943세대 15동(서산시), (13)서울남부지방법원"
  }
}

p067 = {
  "project": {
    "project_id": "P067", "case_no": "2020가합503659", "case_name": "손해배상(기)",
    "project_name": "월배1차아이파크", "location": "대구 달서구 조암남로 182(유천동)",
    "total_units": 1296, "total_buildings": 13, "use_approval_date": "2015-01-28",
    "lawsuit_date": "2020-01-16", "judgment_date": "2022-06-23",
    "court_name": "서울중앙지방법원", "court_division": "제28민사부"
  },
  "parties": [
    {"party_name": "월배1차 아이파크 입주자대표회의", "party_role": "원고",
     "representative": "김기정(회장)", "law_firm": "법무법인(유한) 영진(담당변호사 강주성)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9607},
    {"party_name": "에이치디씨현대산업개발 주식회사", "party_role": "피고_분양자",
     "representative": "권순호,정경구,하원기(대표이사)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철)",
     "construction_scope": "분양자. 구 집합건물법§9①+민법§667,671. 2012.9 분양→구법 적용(부칙§3). 민법§671①단서 10년 제척기간. 상법 연6%(분양자=상인)",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철)",
     "construction_scope": "하자보수보증(1/2/3/5/10년). 4년차 보증서 미발급→4년차 청구 기각. 책임제한70%. 보증채권자: 달서구청장→원고",
     "liability_ratio": 0.70, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "준공내역서_설계도서_인정_에폭시_무늬코트", "work_type_major": "건축",
     "work_type_detail": "[공용5] EV기계실 바닥 에폭시 두께 부족(5,683,580원), [공용85] 지하주차장 바닥 에폭시 두께 부족(245,597,255원), [공용추가15] 계단실 벽체 무늬코트 변경시공(309,894,563원). 준공내역서=수량산출서=준공도서. 에폭시 0.3mm 기준(2007 표준품셈). 건축공사시방서: 계단실 무늬코트도료 1회 스프레이 도장 지시=특별시방서",
     "location_category": "공용부분", "location_sub": "EV기계실/지하주차장/계단실",
     "defect_type": "변경시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "준공내역서=준공도서+에폭시0.3mm(표준품셈)+건축공사시방서(특별시방서)", "secondary_causes": ["설계도서 작성기준§10 해석순서"], "liability_limit_applied": True, "liability_ratio": 0.70}},
    {"defect_id": "액체방수_두께_1994표준시방서", "work_type_major": "방수",
     "work_type_detail": "17개 항목 액체방수 두께 부족. 법원: (1)준공도면 두께 미지정≠지시 없음→표준시방서 보충 해석 가능, (2)1994 표준시방서 벽체6mm/바닥10mm(2006 두께 삭제=현실적 이유, 성능 무관계 아님), (3)2013 표준시방서 4mm=부착강도 확인용 최소(≠적정 시공), (4)건축공사시방서 공정=1994/1999 표준시방서와 동일→1994 기준 적용 타당, (5)노무비 포함(재료증가→운반·배합·비빔 노무증가)",
     "location_category": "공용/전유", "location_sub": "계단실/EV PIT/지하주차장/욕실/발코니",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "1994 표준시방서 벽6mm/바닥10mm 기준 적용", "secondary_causes": ["2006 두께 삭제=현실적 이유","노무비 포함"], "liability_limit_applied": True, "liability_ratio": 0.70}},
    {"defect_id": "타일부착강도_부족시공", "work_type_major": "건축",
     "work_type_detail": "[공용47] 계단실/EV홀 타일 부착강도 부족(552,728,047원), [전유추가1] 욕실/발코니/대피공간 타일 부착강도 부족(788,025,502원). 기준: 0.39N/mm²(표준시방서). 불합격 샘플 0.063~0.373→기준 대비 현저 미달. 법원: (1)합의된 표본수량→시험 결과 유효, (2)시일 경과만으로 부착강도 저하 근거 없음, (3)사용검사 1년 내 다수 들뜸·탈락 발생→시공시부터 하자, (4)시일 경과 가능성→책임제한 고려",
     "location_category": "공용/전유", "location_sub": "계단실/EV홀/욕실/발코니",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "0.39N/mm² 기준 현저 미달+시공시부터 하자 인정", "secondary_causes": ["합의 표본수량 유효","1년 내 다수 탈락 발생"], "liability_limit_applied": True, "liability_ratio": 0.70}},
    {"defect_id": "도어클로져_미시공", "work_type_major": "소방/안전",
     "work_type_detail": "[전유80] 세대 대피공간 방화문 도어클로져 미시공(148,095,216원). 피고: 유권해석상 의무 아님. 법원: (1)피난방화구조규칙§14②①: 갑종방화문 '항시 닫힌 상태 유지'→도어클로져 필수, (2)준공도면 보강판 지시, (3)법제처 2018.1.22 법령해석(변경 아닌 확인), (4)국토부 유권해석=참고자료(구속력 없음), (5)연기 차단 기능→대피공간 안전",
     "location_category": "전유부분", "location_sub": "대피공간 방화문",
     "defect_type": "미시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "피난방화구조규칙§14→도어클로져 필수+준공도면 보강판 지시", "secondary_causes": ["법제처 법령해석(2018)","유권해석=비구속"], "liability_limit_applied": True, "liability_ratio": 0.70}},
    {"defect_id": "구집합건물법_10년제척기간", "work_type_major": "법리",
     "work_type_detail": "2012.9 분양→구 집합건물법 적용(부칙§3). 민법§671①단서: 석조·금속 등→10년 제척기간. 1~4년차 제척기간 도과 주장 배척. 다만 [공용추가41] 옥상 코킹 불량(1년차, 4,803,579원)→추가감정 시점 기준 하자발생 미증명→제외",
     "location_category": "법리", "location_sub": "제척기간",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "구 집합건물법→10년 제척기간→1~4년차 도과 주장 배척", "secondary_causes": ["공용추가41 1년차→하자발생 미증명→제외"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 1282162834, "coverage_period": "2015.01.29~2016.01.28", "judgment_amount": 126503504, "status": "하자180M×70%=126M<보증금1,282M"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1282162834, "coverage_period": "2015.01.29~2017.01.28", "judgment_amount": 428850158, "status": "하자612M×70%=428M<보증금1,282M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1923244252, "coverage_period": "2015.01.29~2018.01.28", "judgment_amount": 11841388, "status": "하자16M×70%=11M<보증금1,923M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 961622125, "coverage_period": "2015.01.29~2020.01.28", "judgment_amount": 545479862, "status": "하자779M×70%=545M<보증금961M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 961622125, "coverage_period": "2015.01.29~2025.01.28", "judgment_amount": 393664196, "status": "하자562M×70%=393M<보증금961M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "HDC현대산업개발(분양자)", "area_type": "채권양도 1244.5세대(96.07%)",
     "warranty_year": "전체(구 집합건물법 10년 제척기간)",
     "repair_cost_subtotal": 8774469915, "repair_cost_adjusted": 8437142048,
     "joint_liability_amount": None, "final_liability_amount": 5905999433,
     "notes": "공용6,128M+전유2,646M=8,774M→양도비율96.07%→공용5,886M+전유2,550M=8,437M×70%=5,905,999,433원. 1차1,069세대(82.90%): 5,095M, 2차52.5세대: 246M, 3차87세대: 403M, 4차36세대: 160M. 2,000M@2020.1.30+나머지3,905M@2022.3.23. 상법 연6%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(1/2/3/5/10년, 4년 제외)",
     "warranty_year": "1~10년차(4년 제외)",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 1452865115, "final_liability_amount": 1506339109,
     "notes": "합계1,506M(1년126M+2년428M+3년11M+5년545M+10년393M). 공동1,452M(현대산업개발과)+단독53M. 4년차 보증서 미발급→4년차 청구 기각. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 집계표), 별지2(전유부분 집계표), 별지3(채권양도세대 전유부분) - 18페이지",
    "extraction_confidence": "high",
    "extraction_notes": "52/52페이지 추출(별지 포함). 주요 판시: (1)준공내역서=설계도서(에폭시 0.3mm+무늬코트), (2)액체방수 1994 표준시방서 벽6mm/바닥10mm 적용, (3)타일 부착강도 0.39N/mm² 부족→하자(합의 표본수량), (4)도어클로져 미시공=하자(피난방화구조규칙§14), (5)구 집합건물법 적용(2012.9 분양→부칙§3), (6)민법§671①단서 10년 제척기간, (7)삼방틀 폭 300mm 미시공(설계사 확인), (8)옥상 출입구 계단 미시공(단차 40cm), (9)벽타일 뒤채움 100%+노무비 포함, (10)욕실 타일 중복산정 부정, (11)책임제한 70%, (12)1296세대 13동(대구 달서구), (13)서울중앙지방법원"
  }
}

for name, data in [("P066", p066), ("P067", p067)]:
    path = os.path.join(BASE, f"{name}_judgment.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{name} saved -> {path}")
print("\nP066-P067 saved successfully!")
