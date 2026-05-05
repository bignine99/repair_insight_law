import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P096
data96 = {
  "project": {
    "project_id": "P096", "case_no": "2022가합646", "case_name": "하자보수금 등 청구",
    "project_name": "만성중흥에스클래스 더 퍼스트 아파트", "location": "전주시 덕진구 만성로 150(만성동)",
    "total_units": 615, "total_buildings": 9, "use_approval_date": "2018-07-31",
    "lawsuit_date": "2022-03-04", "judgment_date": "2024-05-22",
    "court_name": "전주지방법원", "court_division": "제12민사부"
  },
  "parties": [
    {"party_name": "만성중흥에스클래스 더 퍼스트 아파트 입주자대표회의", "party_role": "원고",
     "representative": "강동규(회장)", "law_firm": "법무법인 태성(담당변호사 김민정,남덕호)",
     "liability_ratio": None, "area_assignment_ratio": 0.9933},
    {"party_name": "중흥에스클래스 주식회사", "party_role": "피고_분양자",
     "representative": "홍성운(대표이사)", "law_firm": "법무법인 선백(담당변호사 오상엽)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "중흥토건 주식회사", "party_role": "피고_시공사(§9③ 기각=무자력 아님)",
     "representative": "이경호(대표이사)", "law_firm": "법무법인 선백",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "유병태(사장)", "law_firm": "법무법인 선백",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "중흥토건_무자력_부정", "work_type_major": "법리",
     "work_type_detail": "중흥에스클래스 2021.12.31 당기순이익186억/순자산5,552억→무자력 아님→§9③ 적용 불가→중흥토건 청구 기각",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "준공내역서_하자판단기준", "work_type_major": "법리",
     "work_type_detail": "준공내역서=설계도서(수량산출서)에 해당. 시설물안전법 시행령§6 별표2. 준공도면/시방서와 배치시→준공도면 우선. BUT 준공도면 누락사항→보충기준 가능. [공용1-107/1-151/1-165/1-179/1-192/전유1-30] 인정",
     "location_category": "법리", "location_sub": "설계도서 우선순위", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "방화문_내화성능_부적합", "work_type_major": "건축/방화",
     "work_type_detail": "[공용3-13] 공용 계단실 방화문 2세트 중 2세트 부적합(KS F 2268-1). 양면 모두 시험. 4년6월 경과→성능 급격 변화 없음→최초 불량. 전체 방화문 철거+재시공",
     "location_category": "공용부분", "location_sub": "방화문", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "빗물받이_연결관_축소", "work_type_major": "토목/우수",
     "work_type_detail": "[공용1-116] 조경도면(L-002)=D100→BUT 토목도면(C-07/C-30)=D200. 구체적 시공지시 도면 우선. 시공비 차액 인정",
     "location_category": "공용부분", "location_sub": "우수", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "어린이놀이터_고무칩_두께부족", "work_type_major": "조경",
     "work_type_detail": "[공용1-117] 포장계획도=T30(고무매트)→BUT 상세도=고무칩(T75). 재료/시공방법 다름. 총괄수량표=T75→T75 기준",
     "location_category": "공용부분", "location_sub": "놀이시설", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_부착강도_바닥_적용", "work_type_major": "건축/타일",
     "work_type_detail": "[공용1-152/전유1-34] 바닥타일에도 부착강도 기준 적용(벽체 전용 아님). 4주이상=완전고정 전 시험 불가 취지. 4년8월 경과→부착강도 전반적 저하 근거 없음. 0N재시험→부적합. 개별타일 기준(평균값 아님)",
     "location_category": "공용/전유", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "장애인주차_바닥재질_미끄럼방지", "work_type_major": "건축/바닥",
     "work_type_detail": "[공용1-178] 감정인=하자 아님→BUT 법원=장애인편의증진법 시행규칙 별표1→미끄러지지 않는 재질 의무. 지하주차장=비/눈 차량 출입→미끄러움 발생 가능→하자 인정(8,601,695원)",
     "location_category": "공용부분", "location_sub": "바닥", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "대피공간_방화문_도어체크_미시공", "work_type_major": "건축/방화",
     "work_type_detail": "[전유1-4] 준공도면='부속철물 일체'→표준시방서=도어클로저 포함. 갑종방화문=항상 닫힌 상태 유지 의무(피난방화구조기준§14②). 59,950,200원 인정",
     "location_category": "전유부분", "location_sub": "방화", "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_65%기준_배척", "work_type_major": "건축/타일",
     "work_type_detail": "[전유1-13/공용1-76] 준공도면=65%→BUT 표준시방서='빈틈없이'=100%. 건설감정실무=중대 기능/성능/안전 기준→표준시방서 우선(건설기술진흥법 시행규칙§40). 건축기술지침=80%이상+공극보충. 부착강도 충족해도 뒤채움 고유 하자 존재→감정결과 인정",
     "location_category": "공용/전유", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "3차양도_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "3차양도(2세대, 2022.3.4도달)→사용검사2018.7.31부터 2,3년차 제척기간 도과. 공용561K+전유574K=1,136K 소멸. 입주자대표회의 하자보수요청≠구분소유자 권리행사",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~3년차", "judgment_result": "PARTIAL(도과)"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 619680733, "judgment_amount": 117901224, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1652481957, "judgment_amount": 153710257, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1032801225, "judgment_amount": 158001904, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 826240978, "judgment_amount": 317719211, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "중흥에스클래스(분양자, 단독)",
     "area_type": "채권양도611세대(99.33%)",
     "final_liability_amount": 2557764710,
     "notes": "공용1,848M+전유1,160M=3,009M×85%=2,557M. 3차양도 2,3년차 제척기간 도과 1.1M 공제. 중흥토건(시공사)→분양자 무자력 아님→기각. 상법 연6%→판결선고일(2024.5.22) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 747332596,
     "notes": "공동746M+단독0.96M=747M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 10, "has_appendix_table": True,
    "appendix_pages": "별지1~6(49페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "83페이지(본문34+별지49) 추출. 전주지방법원 제12민사부. 중흥에스클래스(분양자)+중흥토건(시공사, §9③기각)+주택도시보증공사. 주요 판시: (1)85%책임제한, (2)중흥토건 무자력 부정(순자산5,552억), (3)준공내역서=설계도서 보충기준, (4)방화문 내화시험 부적합→전체 교체, (5)바닥타일 부착강도 기준 적용, (6)장애인주차장 미끄럼방지→법률의무, (7)대피공간 도어체크 미시공, (8)타일 뒤채움 65%→표준시방서 100%"
  }
}
with open(os.path.join(BASE, "P096_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data96, f, ensure_ascii=False, indent=2)
print("P096 saved")

# P097
data97 = {
  "project": {
    "project_id": "P097", "case_no": "2022가합510835", "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "포레나 동래아파트", "location": "부산 동래구 온천천로339번길 51(낙민동)",
    "total_units": 732, "total_buildings": 4, "use_approval_date": "2019-02-26",
    "lawsuit_date": "2022-02-16", "judgment_date": "2024-01-24",
    "court_name": "서울중앙지방법원", "court_division": "제36민사부"
  },
  "parties": [
    {"party_name": "포레나 동래아파트 입주자대표회의", "party_role": "원고",
     "representative": "장왕중", "law_firm": "변호사 이명재,최연희,윤선희",
     "liability_ratio": None, "area_assignment_ratio": 0.9713},
    {"party_name": "교보자산신탁 주식회사", "party_role": "피고_분양자(신탁종료→면책적 승계→책임 소멸)",
     "representative": "조혁종(대표이사)", "law_firm": "변호사 송명호,김종원",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "에이치세븐디앤씨 주식회사", "party_role": "피고_분양자(신탁종료→지위 승계, 무자력)",
     "representative": "김태훈(사내이사)", "law_firm": "변호사 송명호,김종원",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주식회사 에쓰디", "party_role": "피고_분양자(신탁종료→지위 승계, 무자력)",
     "representative": "김향숙(사내이사)", "law_firm": "변호사 송명호,김종원",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주식회사 한화건설의 소송수계인 주식회사 한화", "party_role": "피고_시공사(§9③ 무자력→공동책임)",
     "representative": "금춘수 외(대표이사)", "law_firm": "변호사 송명호,김종원",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "동광건설 주식회사", "party_role": "피고_시공사(§9③ 무자력→공동책임)",
     "representative": "황철재(대표이사)", "law_firm": "변호사 송명호,김종원",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "변호사 송명호,김종원",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "신탁종료_분양자지위_면책적승계", "work_type_major": "법리",
     "work_type_detail": "교보자산신탁=수탁자(분양계약§9③→신탁종료시 면책적 포괄승계). 에이치세븐디앤씨+에쓰디=위탁자→분양자 지위 승계. 교보자산신탁 청구 기각",
     "location_category": "법리", "location_sub": "분양자 지위", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "위탁자_무자력_시공사§9③", "work_type_major": "법리",
     "work_type_detail": "에이치세븐디앤씨: 당기순이익 3년연속 적자, 현금283M. 에쓰디: 당기순이익 3년연속 적자, 현금13M. 손해배상액12억→무자력 인정→한화+동광건설 §9③ 공동책임",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "고소할증_보통인부_적용", "work_type_major": "건축/균열",
     "work_type_detail": "[공용01.01~03,03.01,05.01] 서울중앙 건설감정실무 기준 95.5% 할증. 로프작업=작업여건 불량→작업능률 저하. 보통인부도 고소할증 적용 타당",
     "location_category": "공용부분", "location_sub": "외벽균열", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식_0.3mm미만포함", "work_type_major": "건축/구조",
     "work_type_detail": "[공용01.01] 0.3mm미만 미세균열→표면처리=표면만 은폐→균열진행/재발위험. 방수키 시공해도 누수외 외기유입/결로/단열저하 미차단. 충전식 공법 유지",
     "location_category": "공용부분", "location_sub": "외벽", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm기준", "work_type_major": "방수",
     "work_type_detail": "[전유11.01~03] 2013표준시방서=4mm. 1994시방서 벽6mm/바닥10mm 배척. 두께=성능 완전 무관 아님→최소 두께 필요. 11.01(바닥)=4mm이상→0원, 11.02(벽체)=4mm미만→51.7M, 11.03(발코니)=4mm이상→0원. 노무품30% 제한 배척",
     "location_category": "전유부분", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(4mm기준)"},
    {"defect_id": "욕실벽_타일_뒤채움_18mm_100%", "work_type_major": "건축/타일",
     "work_type_detail": "[전유11.04] 표준시방서='빈틈없이 눌러붙인다'=100%. 떠붙임 12~24mm→평균18mm 적용. 2021시방서 80%=사업승인일(2015)이후→소급불가. 뒤채움 부족=파손/탈락 내재원인",
     "location_category": "전유부분", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "홈게이트웨이_KC인증_충족", "work_type_major": "전기/통신",
     "work_type_detail": "[전유11.10] IP변환 차단 기능=홈게이트웨이 필수 아님. KC인증=산업통상자원부 인증→기기인증 충족. 2023.5.23 산업부 안내=KC인증시 기술기준§25①준수→하자 제외",
     "location_category": "전유부분", "location_sub": "통신", "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "조적벽체_몰탈_18mm기준", "work_type_major": "건축/미장",
     "work_type_detail": "[전유11.05/공용11.01~02] 표준시방서=초벌7+재벌7+정벌4=18mm. 재벌 생략='요철없고 마무리20mm이하'=입증 없음. ±10%오차=최소 품질기준(수분양자 관계에서 축소 허용 아님). 236M 인정",
     "location_category": "공용/전유", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "옥상_복합쉬트방수_제외", "work_type_major": "방수",
     "work_type_detail": "[공용11.06] 비경화성 아스팔트계 도막방수재→우레탄 기준 적용 불가. 제조사 별도 두께 기준 없음. 평균2.62mm→3mm와 큰 차이 아님→허용 오차→제외",
     "location_category": "공용부분", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "에폭시라이닝_2mm_준공내역서", "work_type_major": "건축/바닥",
     "work_type_detail": "[공용11.11] 준공도면=두께 미지시→BUT 준공내역서=2mm→보충기준. 구 시설물안전법→준공내역서=설계도서. 재료비 차액 아닌 시공비 차액 인정(45M)",
     "location_category": "공용부분", "location_sub": "바닥도장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "채권양도_구분소유자_변경", "work_type_major": "법리",
     "work_type_detail": "62세대 소유자 변경→BUT 양도 당시 양도인이 유보 없이 양도→채권양도 유효(2009다9539). 102동 2004호=비구분소유자→무효→4차 재양도",
     "location_category": "법리", "location_sub": "채권양도", "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 595490267, "judgment_amount": 125078184, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1587974046, "judgment_amount": 186694914, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 992483779, "judgment_amount": 5196905, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 793987023, "judgment_amount": 201332659, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "에이치세븐디앤씨+에쓰디(분양자, 신탁종료→지위 승계)+한화+동광건설(시공사, §9③ 무자력→공동)",
     "area_type": "채권양도711세대(97.13%)",
     "final_liability_amount": 1227395058,
     "notes": "공용443M+전유1,000M=1,443M×85%=1,227M. 교보자산신탁→면책적 승계→기각. 위탁자(에이치세븐/에쓰디) 무자력→한화+동광건설 §9③ 공동. 민법 연5%→판결선고일(2024.1.24) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 518302662,
     "notes": "공동502M+단독15.9M=518M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 11, "has_appendix_table": True,
    "appendix_pages": "별지1~5(12페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "58페이지(본문46+별지12) 추출. 서울중앙지방법원 제36민사부. 교보자산신탁(면책적승계→기각)+에이치세븐디앤씨+에쓰디(위탁자→분양자승계, 무자력)+한화+동광건설(시공사, §9③)+주택도시보증공사. 주요 판시: (1)85%책임제한, (2)신탁종료→면책적 포괄승계→교보자산신탁 기각, (3)위탁자 무자력→시공사 §9③ 공동책임, (4)고소할증 보통인부 적용, (5)층간균열 충전식, (6)액체방수4mm(바닥/발코니=4mm이상→제외, 벽체만 인정), (7)타일뒤채움 100%/18mm, (8)홈게이트웨이 KC인증→제외, (9)조적벽체 18mm, (10)에폭시라이닝 준공내역서 기준"
  }
}
with open(os.path.join(BASE, "P097_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data97, f, ensure_ascii=False, indent=2)
print("P097 saved")
