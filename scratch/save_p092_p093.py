import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P092
data92 = {
  "project": {
    "project_id": "P092", "case_no": "2021가합545575", "case_name": "하자보수에 갈음하는 손해배상 등",
    "project_name": "서울역한라비발디아파트", "location": "서울 중구 만리재로 177(만리동2가)",
    "total_units": 199, "total_buildings": 4, "use_approval_date": "2018-09-05",
    "lawsuit_date": "2021-07-02", "judgment_date": "2023-07-06",
    "court_name": "서울중앙지방법원", "court_division": "제47민사부"
  },
  "parties": [
    {"party_name": "서울역한라비발디아파트 입주자대표회의", "party_role": "원고",
     "representative": "이형민(회장)", "law_firm": "법무법인 동승(담당변호사 이승호)",
     "liability_ratio": None, "area_assignment_ratio": 0.9715},
    {"party_name": "만리제1주택재개발정비사업조합", "party_role": "피고_분양자(조합, 해산→§9③)",
     "representative": "배종일(청산인)", "law_firm": "변호사 이상훈,조재민",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "에이치엘디앤아이한라 주식회사", "party_role": "피고_시공사(§9③ 조합해산→직접책임)",
     "representative": "이석민(대표이사)", "law_firm": "법무법인 민주(담당변호사 김형근)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인 민주",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "조합해산_시공사직접책임", "work_type_major": "법리",
     "work_type_detail": "만리제1조합=2019.10.18해산→§9③→HL디앤아이한라 직접 책임",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm기준", "work_type_major": "방수",
     "work_type_detail": "[공용11-10,11-21-1,11-22,11-51-1/2,전유10-7/8/9] 2013표준시방서=4mm. 벽6mm/바닥10mm 배척. 4mm미만→하자, 이상→제외. 공용11-22(4.31mm)→제외, 전유10-7(6.37mm)→제외, 전유10-9(4.15mm)→제외",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(4mm기준)"},
    {"defect_id": "도막방수_3mm기준", "work_type_major": "방수",
     "work_type_detail": "[공용11-2-1/2,11-15] 표준시방서=3mm. 실내재료마감표 미지시→BUT 전문건설업체 표준시방서 준수 의무. 프라이머 시공비 제외→감액",
     "location_category": "공용부분", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(프라이머비 제외)"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-1-7,1-2-5,1-4-1] 0.3mm미만 포함. 표면처리=근본보수 불가. 건설감정실무(2016)기준",
     "location_category": "공용부분", "location_sub": "외벽", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "균열보수_저가재료_노무품_적용", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-1~11,전유1-1,3-2] 저렴재료=대법원(2004다35625)→소기목적 달성가능시 저렴방법. 건설감정실무=물가정보지 2사 비교→낮은단가. 감정보완→별지금액 인정. 제1주장 인용(감액)",
     "location_category": "공용/전유", "location_sub": "균열", "warranty_year": "10년차", "judgment_result": "PARTIAL(감액)"},
    {"defect_id": "무늬코트_상도_누락", "work_type_major": "건축/도장",
     "work_type_detail": "[공용 추가1] 빛반사/발수/잉크흡수 시험→미시공 확인. 납품=시공증거 부족. 롤러칠=표준품셈 원칙. 뿜칠=날림먼지/보양비/입주민 불편→롤러칠 인정",
     "location_category": "공용부분", "location_sub": "도장", "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "에폭시라이닝_2mm기준", "work_type_major": "건축/바닥",
     "work_type_detail": "[공용11-29] 실내재료마감표=에폭시. 감정인→에폭시라이닝(표준시방서2mm). 제조사1mm 배척. 에폭시코팅 주장 배척",
     "location_category": "공용부분", "location_sub": "바닥도장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "PIT벽체_몰탈_18mm기준", "work_type_major": "건축/미장",
     "work_type_detail": "[공용11-23] 실내재료마감표 미지시→BUT 주단면도 시멘트몰탈 지시. 표준시방서=18mm(7+7+4). 실측3.32mm→하자. 피고4mm 주장 배척",
     "location_category": "공용부분", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 206450276, "judgment_amount": 27389659, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 550534068, "judgment_amount": 36619591, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 344083792, "judgment_amount": 51698162, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 275267034, "judgment_amount": 117088131, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "만리제1조합+HL디앤아이한라(분양자+시공사, 공동)",
     "area_type": "채권양도194세대(97.15%)",
     "final_liability_amount": 610012336,
     "notes": "공용607M+전유109M=717M×85%=610M. 2차양도 2년차 제척기간 도과. 조합해산→§9③→HL직접. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 232795543,
     "notes": "공동199M+단독32.9M=232M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~4",
    "extraction_confidence": "high",
    "extraction_notes": "42페이지 추출. 서울중앙지방법원 제47민사부. 재개발조합(해산)+HL디앤아이한라(시공)+주택도시보증공사. 주요 판시: (1)85%책임제한, (2)조합해산→§9③, (3)액체방수4mm(일부항목제외), (4)도막방수3mm(프라이머비제외), (5)층간균열충전식, (6)저가재료적용, (7)무늬코트롤러칠, (8)에폭시라이닝2mm, (9)PIT몰탈18mm"
  }
}
with open(os.path.join(BASE, "P092_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data92, f, ensure_ascii=False, indent=2)
print("P092 saved")

# P093
data93 = {
  "project": {
    "project_id": "P093", "case_no": "2021가합562495", "case_name": "하자보수보증금 등 청구의 소",
    "project_name": "롯데캐슬더퍼스트 2차아파트", "location": "원주시 지정면 가곡로 70",
    "total_units": 1116, "total_buildings": 10, "use_approval_date": "2018-08-27",
    "lawsuit_date": "2021-09-15", "judgment_date": "2025-08-12",
    "court_name": "서울중앙지방법원", "court_division": "제18민사부"
  },
  "parties": [
    {"party_name": "롯데캐슬더퍼스트2차아파트 입주자대표회의", "party_role": "원고",
     "representative": "이재성(회장)", "law_firm": "법무법인 산하(담당변호사 윤정원,정연채,홍경원)",
     "liability_ratio": None, "area_assignment_ratio": 0.9824},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_분양자+시공사(겸업)",
     "representative": "박현철(대표이사)", "law_firm": "법무법인 민주(담당변호사 김형근)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인 민주",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "분양자겸시공사_단독책임", "work_type_major": "법리",
     "work_type_detail": "롯데건설=시행자겸시공자. 분양자 지위로 직접 책임",
     "location_category": "법리", "location_sub": "책임구조", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "채권양도_다툼_해결", "work_type_major": "법리",
     "work_type_detail": "23세대 다툼→21세대(소유자변경/작성일 공란)+2세대(지분불일치). 구분소유자 양도후 제3자 양도시 채권제외(2009다9539)→전세대 인정",
     "location_category": "법리", "location_sub": "채권양도", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "보조참가인_5인", "work_type_major": "법리",
     "work_type_detail": "대한전선/박준석+드림월드/코콤/현대엘리베이터=보조참가인",
     "location_category": "법리", "location_sub": "보조참가", "warranty_year": "전체", "judgment_result": "참가"},
    {"defect_id": "4차양도_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "4차양도(182세대, 2023.4.7도달)→사용검사2018.8.27부터 2,3년차 제척기간 도과. 공용36M+전유106M=142M 소멸. 원고의 포괄적 하자보수 요청(2020.5.29)→공용부분만→세대별 권리행사 아님",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~3년차", "judgment_result": "PARTIAL(도과)"},
    {"defect_id": "고소부위_위험할증_보통인부", "work_type_major": "건축/균열",
     "work_type_detail": "[공용1] 보통인부도 고소할증 적용. 옥상에서 작업줄에 매달려 재료운반/공급→위험노출. 표준품셈=비계사용시 높이별 할증 규정",
     "location_category": "공용부분", "location_sub": "외벽균열", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "입주자대표회의_소제기_적법성", "work_type_major": "법리",
     "work_type_detail": "비법인사단→준총유→사원총회결의 필요. 2021.8.25 회의록=정원10명중7명출석, 전원찬성→적법",
     "location_category": "법리", "location_sub": "본안전항변", "warranty_year": "전체", "judgment_result": "REJECTED(항변기각)"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 764615132, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 2038973684, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1274358552, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1019486841, "judgment_amount": None, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "롯데건설(분양자+시공사, 겸업)",
     "area_type": "채권양도1094세대(98.24%)",
     "final_liability_amount": 3318521396,
     "notes": "공용2,086M+전유1,817M=3,904M×85%=3,318M. 4차양도 2,3년차 제척기간 도과 142M 공제. 청구금액3,823M→인용3,318M(86.8%). 민법 연5%→판결선고일(2025.8.12) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 1809286308,
     "notes": "공동1,785M+단독23.9M=1,809M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 6, "has_appendix_table": True,
    "appendix_pages": "별지1~2(11페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "57페이지(본문46+별지11) 추출. 서울중앙지방법원 제18민사부. 롯데건설(분양자+시공사 겸업)+주택도시보증공사. 보조참가인5인. 주요 판시: (1)85%책임제한(4년경과), (2)채권양도 23세대 다툼 해결(구분소유자 양도후 제3자양도→채권제외), (3)4차양도 2,3년차 제척기간 도과(공용하자보수요청=세대별 권리행사 아님), (4)보통인부 고소할증 적용, (5)입주자대표회의 소제기 적법(총정원과반수 찬성)"
  }
}
with open(os.path.join(BASE, "P093_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data93, f, ensure_ascii=False, indent=2)
print("P093 saved")
