import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P088
data88 = {
  "project": {
    "project_id": "P088", "case_no": "2021가합526253", "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "오산센트럴푸르지오", "location": "오산시 현충로 107-30(오산동)",
    "total_units": 920, "total_buildings": 10, "use_approval_date": "2018-10-22",
    "lawsuit_date": "2021-06-08", "judgment_date": "2023-10-25",
    "court_name": "서울중앙지방법원", "court_division": "제36민사부"
  },
  "parties": [
    {"party_name": "오산센트럴푸르지오 입주자대표회의", "party_role": "원고",
     "representative": "김지현(회장)", "law_firm": "변호사 김남식,이명재,이호영,최연희",
     "liability_ratio": None, "area_assignment_ratio": 0.9923},
    {"party_name": "군인공제회", "party_role": "피고_분양자(단독)",
     "representative": "김유근(이사장)", "law_firm": "법무법인 화인(담당변호사 이형규,황석현)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주식회사 대우건설", "party_role": "피고_시공사(§9③ 불인정→분양자 유자력→청구기각)",
     "representative": "백정완(대표이사)", "law_firm": "법무법인 화인",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 화인",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "액체방수_4mm기준", "work_type_major": "방수",
     "work_type_detail": "[공용11-7,9,10,전유11-2,3] 2013표준시방서=4mm. 1994시방서 10/6mm 배척. 준공도면/시방서에 두께지시 없음→4mm 적용. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(4mm기준)"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-01~02] 0.3mm미만 포함. 방수키 시공 주장→BUT 누수외 외기유입/결로/단열저하 미차단→충전식 인정",
     "location_category": "공용부분", "location_sub": "외벽", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_100%", "work_type_major": "건축/타일",
     "work_type_detail": "[전유11-04] 표준시방서=100%. 공사시방서=70%(설계상하자 여지). 80%=최소기준. 분양자=설계하자 책임→100%기준 48,965,948원",
     "location_category": "전유부분", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경수_고사_인정_추가식재_공제", "work_type_major": "조경",
     "work_type_detail": "[공용8-09] 고사=시공상하자(단기고사불가). [공용10-11] 추가식재비43M 공제→88,457,856원으로 제한",
     "location_category": "공용부분", "location_sub": "조경", "warranty_year": "3년차", "judgment_result": "PARTIAL(일부공제)"},
    {"defect_id": "준공내역서_설계도서", "work_type_major": "법리",
     "work_type_detail": "[공용11-24] 지하주차장 뿜칠 10mm. 시설물안전법§17→준공내역서=수량산출서=설계도서. 준공도면 보충 기준",
     "location_category": "공용부분", "location_sub": "단열", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "선보수비_제외", "work_type_major": "법리",
     "work_type_detail": "8,062,700원: 감정인 미검토(하자여부/담보기간내 발생/적정비용). 지출증빙 미확인→전액 제외",
     "location_category": "공용부분", "location_sub": "선보수", "warranty_year": "해당없음", "judgment_result": "REJECTED"},
    {"defect_id": "퇴직공제부금비_반영", "work_type_major": "법리",
     "work_type_detail": "건설산업기본법§87=의무가입 대상 아니라도 퇴직공제부금은 객관적 공사비 구성요소. 퇴직공제 가입업체 참여 확대 정책취지→하자보수비 포함",
     "location_category": "법리", "location_sub": "공사비 구성", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "시공사_직접책임_불인정", "work_type_major": "법리",
     "work_type_detail": "군인공제회 유자력→대우건설 §9③ 불인정→청구기각",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "REJECTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 613923331, "judgment_amount": 347235913, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1637128884, "judgment_amount": 339366441, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1023205553, "judgment_amount": 53214933, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 818564442, "judgment_amount": 663634031, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "군인공제회(분양자, 단독)",
     "area_type": "채권양도913세대(99.23%)",
     "final_liability_amount": 2305205556,
     "notes": "공용1,762M+전유949M=2,712M×85%=2,305M. 시공사(대우건설) §9③ 불인정→분양자 유자력. 3차 양도 47.5세대 2년차 제척기간 도과. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 1403451318,
     "notes": "공동1,376M+단독26.6M=1,403M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~4(24페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "62페이지(본문38+별지24) 추출. 서울중앙지방법원. 군인공제회(분양)+대우건설(시공,유자력→기각)+주택도시보증공사. 주요 판시: (1)85%책임제한, (2)액체방수 4mm, (3)층간균열 충전식, (4)타일100%(공사시방서70%=설계하자), (5)조경수 추가식재비 공제, (6)준공내역서=설계도서, (7)선보수비 제외, (8)퇴직공제부금비 반영"
  }
}
with open(os.path.join(BASE, "P088_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data88, f, ensure_ascii=False, indent=2)
print("P088 saved")

# P089
data89 = {
  "project": {
    "project_id": "P089", "case_no": "2021가합528341", "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "힐스테이트 거제", "location": "거제시 상동3길 15(상동동)",
    "total_units": 1041, "total_buildings": 11, "use_approval_date": "2018-04-27",
    "lawsuit_date": "2021-06-10", "judgment_date": "2023-05-12",
    "court_name": "서울중앙지방법원", "court_division": "제27민사부"
  },
  "parties": [
    {"party_name": "힐스테이트거제 입주자대표회의", "party_role": "원고",
     "representative": "추인호(회장)", "law_firm": "변호사 김남식,이명재,이호영",
     "liability_ratio": None, "area_assignment_ratio": 0.969086},
    {"party_name": "주식회사 하나자산신탁", "party_role": "피고_분양자(수탁자, 신탁종료→면책승계→청구기각)",
     "representative": "이창희(대표이사)", "law_firm": "법무법인 이로(담당변호사 신선아)",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주식회사 에스제이파트너스", "party_role": "피고_시행사(위탁자, 분양자지위 면책승계, 무자력)",
     "representative": "김영용(사내이사)", "law_firm": "법무법인(유한) 클라스(담당변호사 이원석)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "현대건설 주식회사", "party_role": "피고_시공사(§9③ 무자력인정→직접책임)",
     "representative": "윤영준(대표이사)", "law_firm": "법무법인 케이씨엘(담당변호사 박성철)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 케이씨엘",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "신탁종료_면책적승계", "work_type_major": "법리",
     "work_type_detail": "하나자산신탁→에스제이파트너스 면책적 포괄승계(신탁계약 종료). 청구기각",
     "location_category": "법리", "location_sub": "분양자 지위", "warranty_year": "전체", "judgment_result": "REJECTED(하나자산신탁)"},
    {"defect_id": "시행사_무자력_인정", "work_type_major": "법리",
     "work_type_detail": "에스제이파트너스 무자력→§9③→현대건설 직접책임. 부진정연대",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm기준", "work_type_major": "방수",
     "work_type_detail": "[공용212,전유71~73] 2015표준시방서=4mm. 전유71(바닥6.16mm)→4mm충족→하자제외. 전유72(벽3.03mm)/73(바닥3.25mm)→4mm미달→하자. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(4mm기준)"},
    {"defect_id": "타일_뒤채움_100%", "work_type_major": "건축/타일",
     "work_type_detail": "[공용206,전유74] 표준시방서=빈틈없이. 건축기술지침80%=최소기준. 실제 들뜸/탈락 발생. 100%시공 가능→100%기준. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "준공내역서_설계도서_액체방수", "work_type_major": "법리",
     "work_type_detail": "[공용209~211] 준공내역서=설계도서(시설물안전법). 준공도면에 없어도 준공내역서에 기재→하자 기준. 시방서 우선순위(공사시방서>표준시방서>수량산출서)에서 수량산출서에 해당",
     "location_category": "공용부분", "location_sub": "방수", "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조적벽체_18mm_3회바름", "work_type_major": "건축/미장",
     "work_type_detail": "[공용203,전유77] 공사시방서=바름 15mm이상(천장/차양 제외). 표준시방서=3회바름18mm. 재벌생략 지시 없음→18mm기준. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "창호_우레탄폼_사춤_하자", "work_type_major": "건축/창호",
     "work_type_detail": "[공용163,전유66] 공사시방서=모르타르 등 사춤. 표준시방서=모르타르 고정. 우레탄폼→내충격성 약화/내구성 저하/누수발생. 상향시공 아님→하자 인정",
     "location_category": "공용/전유", "location_sub": "창호", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "2차양도_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "2차 채권양도(7세대, 2021.6.10도달)→사용승인2018.4.27부터 3년초과→2,3년차 제척기간 도과. 공용2,645,314원+전유1,523,906원 소멸",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~3년차", "judgment_result": "PARTIAL(도과)"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 704604810, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1878946161, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1174341351, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 939473080, "judgment_amount": None, "status": "80%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "에스제이파트너스+현대건설(시행사+시공사, 공동→부진정연대)",
     "area_type": "채권양도1010세대(96.9086%)",
     "final_liability_amount": 2562259349,
     "notes": "공용1,465M+전유1,736M=3,202M×80%=2,562M. 하나자산신탁→면책승계→기각. 에스제이 무자력→§9③→현대건설 직접. 2차양도 2,3년차 제척기간 도과 공제. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 1143191491,
     "notes": "공동1,112M+단독30.5M=1,143M. 80%적용. 보증사고=담보기간내 발생 추정(사용승인1개월후 하자보수 요청). 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지 목록 1~3",
    "extraction_confidence": "high",
    "extraction_notes": "72페이지 추출. 서울중앙지방법원. 관리형토지신탁(하나자산신탁→에스제이파트너스 면책승계)+현대건설(시공)+주택도시보증공사. 주요 판시: (1)80%책임제한(3년9월경과), (2)신탁종료 면책승계, (3)시행사 무자력→§9③, (4)액체방수4mm(전유71 하자제외), (5)타일100%, (6)준공내역서=설계도서, (7)조적벽체18mm, (8)창호 우레탄폼 하자, (9)2차양도 2,3년차 제척기간 도과"
  }
}
with open(os.path.join(BASE, "P089_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data89, f, ensure_ascii=False, indent=2)
print("P089 saved")
