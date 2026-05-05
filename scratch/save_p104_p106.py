import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P104 - 휘경SK뷰아파트
d104 = {
  "project": {
    "project_id": "P104", "case_no": "2022가합568667", "case_name": "손해배상(기)",
    "project_name": "휘경SK뷰아파트", "location": "서울 동대문구 휘경로 60(휘경동)",
    "total_units": 900, "total_buildings": 8, "use_approval_date": "2019-06-18",
    "lawsuit_date": "2022-05-31", "judgment_date": "2025-05-21",
    "court_name": "서울중앙지방법원", "court_division": "제24민사부"
  },
  "parties": [
    {"party_name": "휘경SK뷰아파트 입주자대표회의", "party_role": "원고",
     "representative": "유준호(회장)", "law_firm": "법무법인 해강(담당변호사 남대건)",
     "liability_ratio": None, "area_assignment_ratio": 0.920703},
    {"party_name": "에스케이에코플랜트 주식회사", "party_role": "피고_시공사(§9③)",
     "representative": "김형근(대표이사)", "law_firm": "법무법인 민주(담당변호사 허반석)",
     "liability_ratio": 0.85, "area_assignment_ratio": None,
     "notes": "분양자=휘경2재정비촉진구역 주택재개발정비사업조합(해산추정)→§9③ 시공사 직접책임"},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "박영빈(이사장)", "law_firm": "법무법인 민주(담당변호사 허반석)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 753161109, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 2008429618, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 1255268511, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 1004214809, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "SK에코플랜트(시공사, 조합해산→§9③)",
     "area_type": "채권양도833.5세대(92.0703%)",
     "final_liability_amount": 1727643510,
     "notes": "1차1,717M+2차10M. 민법 연5%→판결선고일(2025.5.21) 후 연12%"},
    {"responsible_party": "건설공제조합(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 893121600,
     "notes": "공동804M+단독88M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "extraction_confidence": "medium",
    "extraction_notes": "53페이지(본문24p+별지30p). 본문 텍스트 5페이지만 추출(별지=하자목록). 보조참가인: 대림통상+현대엘리베이터(하도급). 85% 책임제한(주문금액 역산). 사용검사2019.6.18→감정까지 약5년."
  }
}

# P105 - 이편한세상서울대입구2차
d105 = {
  "project": {
    "project_id": "P105", "case_no": "2022가합568957", "case_name": "손해배상(기)",
    "project_name": "이편한세상서울대입구2차 아파트", "location": "서울 관악구 참숯1길 19(봉천동)",
    "total_units": 519, "total_buildings": 4, "use_approval_date": "2020-04-29",
    "lawsuit_date": "2022-03-25", "judgment_date": "2025-05-14",
    "court_name": "서울중앙지방법원", "court_division": "제45민사부"
  },
  "parties": [
    {"party_name": "이편한세상서울대입구2차 입주자대표회의", "party_role": "원고",
     "representative": "정태준(회장)", "law_firm": "법무법인 해강(담당변호사 성경화)",
     "liability_ratio": None, "area_assignment_ratio": 0.9386},
    {"party_name": "디엘건설 주식회사", "party_role": "피고_시공사(§9③, 조합해산)",
     "representative": "강윤호(대표이사)", "law_firm": "법무법인 광안(담당변호사 안은혜,조금규)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주식회사 대림", "party_role": "피고_시공사(§9③, 공동시공)",
     "representative": "배원복(대표이사)", "law_firm": "법무법인 광안",
     "liability_ratio": 0.85, "area_assignment_ratio": None,
     "notes": "분양자=봉천제12-2구역 재개발조합(2022.5.31 해산)→§9③ 시공사 공동 직접책임"},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인 광안",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층이음균열_충전식_유지", "work_type_major": "건축/구조",
     "work_type_detail": "건설감정실무(2016) 충전식. 표면처리=은폐에 불과→근본보수 아님. 노무비도 건설감정실무 기준 유지",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "균열보수_재료비_시중물가정보지_적용", "work_type_major": "건축/구조",
     "work_type_detail": "건설감정실무(2016) 일위대가 재료비→피고제시 시중물가정보지 저렴단가로 감액(2004다35625). 노무비는 감정인 기준 유지",
     "warranty_year": "전체", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "타일뒤채움_70%_기준(공사시방서)", "work_type_major": "건축/타일",
     "work_type_detail": "[공용194,전유69] 공사시방서 '70~80% 내외'→70% 기준. 표준시방서 '빈틈없이'보다 공사시방서 우선(설계도서 우선순위). 중대한 기능/안전상 시공기준 해당 증거 없음",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED(70%기준)"},
    {"defect_id": "대피공간_방화문_도어체크_하자인정", "work_type_major": "건축/방화",
     "work_type_detail": "[전유56] 구 피난방화구조규칙§14②①→갑종방화문 자동닫힘 구조. 국토부 2018이전 해석=의무아님→BUT 객관적 기능/안전상 하자. 3층이하도 대피공간 설치된 이상 도어체크 필요",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "착공도면_사업제안서_기준항목_하자제외", "work_type_major": "법리",
     "work_type_detail": "[공용217~219,전유78~79] 준공도면 기준→착공도면/사업참여제안서 기준 항목 하자 제외. 세제디스펜서+욕실바닥난방=분양계약 미편입(도급계약에서도 제외)",
     "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "석재_건식공법_꽂임촉_미시공_하자", "work_type_major": "건축/석재",
     "work_type_detail": "[공용175] 2006표준시방서 앵커긴결공법→연결철물(꽂임촉) 전제. 에폭시본드=외력(풍압/지진) 탈락위험. 공사시방서 미정시 표준시방서 표08010.2 적용",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm_기준", "work_type_major": "방수",
     "work_type_detail": "[전유64~65] 사업승인2009.10.29→2006표준시방서 두께미특정→2013표준시방서 4mm(부착강도 측정용). 준공내역서 '2차'=1999시방서 공정과 동일 단정불가→4mm 기준",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED(4mm기준)"},
    {"defect_id": "조경_추가식재비_공제", "work_type_major": "조경",
     "work_type_detail": "[공용48] 준공도면 설계수량=동일. 추가식재(소나무R20 1주, 청단풍R8 19주, 소나무R15 2주)=고사목 대체→8,747,799원 공제",
     "warranty_year": "3년차", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "실외기_철재박스_커버_하자제외", "work_type_major": "설비",
     "work_type_detail": "[전유48] 탈착식 커버→배관연결/해제 기능문제 없음→하자 제외",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "지하주차장_복합방수_감리승인제품_하자제외", "work_type_major": "방수",
     "work_type_detail": "[공용188] 듀오캡스(감리승인)→시방서 두께3mm→실측3.67mm→하자 제외",
     "warranty_year": "변경시공", "judgment_result": "REJECTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 473861768, "judgment_amount": 44083283, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1263631376, "judgment_amount": 74383982, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 789769610, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 631815688, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "디엘건설+대림(공동시공사, 조합해산→§9③)",
     "area_type": "채권양도490세대(93.86%)",
     "final_liability_amount": 1350350806,
     "notes": "1차1,217M+2차132M=1,350M. 공용1,252M+전유431M+산업안전보건관리비7M=1,691M×85%. 민법 연5%→판결선고일(2025.5.14) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 660848826,
     "notes": "공동620M+단독39M=660M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "extraction_confidence": "high",
    "extraction_notes": "34페이지(텍스트 양호). 서울중앙지법 제45민사부. 보조참가인: 미성이앤씨(발코니난간대 하도급). 주요 판시: (1)85%책임제한(3년2월), (2)조합2022.5.31해산→§9③, (3)층이음충전식+재료비감액, (4)타일뒤채움70%(공사시방서 우선), (5)대피공간 도어체크(3층이하 포함), (6)착공도면/사업제안서 기준→하자제외, (7)석재 꽂임촉 미시공=하자, (8)액체방수4mm, (9)산업안전보건관리비 계상"
  }
}

# P106 - 부평코오롱하늘채아파트
d106 = {
  "project": {
    "project_id": "P106", "case_no": "2023가합59955", "case_name": "하자보수금 등",
    "project_name": "부평코오롱하늘채 아파트", "location": "인천 부평구 동수천로 117(부개동)",
    "total_units": 922, "total_buildings": 7, "use_approval_date": "2020-12-15",
    "lawsuit_date": "2023-04-24", "judgment_date": "2025-02-12",
    "court_name": "서울중앙지방법원", "court_division": "제36민사부"
  },
  "parties": [
    {"party_name": "부평코오롱하늘채 아파트 입주자대표회의", "party_role": "원고",
     "representative": "심지혁(회장)", "law_firm": "변호사 이재훈",
     "liability_ratio": None, "area_assignment_ratio": 0.9539},
    {"party_name": "코오롱글로벌 주식회사", "party_role": "피고_시공사(§9③, 조합해산)",
     "representative": "김정일(대표이사)", "law_firm": "법무법인 민주(담당변호사 김형근)",
     "liability_ratio": 0.85, "area_assignment_ratio": None,
     "notes": "분양자=부개인우구역 재개발조합(2022.6.25 해산총회→7.15 해산등기)→§9③ 시공사 직접책임"},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "박영빈(이사장)", "law_firm": "법무법인 민주(담당변호사 김형근)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "균열보수_재료비_감정실무단가_유지", "work_type_major": "건축/구조",
     "work_type_detail": "건설감정실무(2016) 단가 유지. 물가정보지 3사 비교→큰 차이 없음. 저렴 재료=성능/내구성 저하 위험",
     "warranty_year": "전체", "judgment_result": "ACCEPTED(감정인 단가 유지)"},
    {"defect_id": "층이음균열_충전식_유지", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1] 233,693,179원. 0.3mm미만도 충전식(건설감정실무2016). 방수키 시공→BUT 외기유입/결로/단열저하 차단불가",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm기준_하자제외", "work_type_major": "방수",
     "work_type_detail": "[공용109,117,전유59] 공사시방서 4mm→2015표준시방서도 4mm. 1994시방서 벽6/바닥10mm 근거없음. 평균두께 4mm 초과→하자 제외(374,263,111원 전액 제외)",
     "warranty_year": "변경시공", "judgment_result": "REJECTED(하자제외)"},
    {"defect_id": "타일뒤채움_100%_기준(표준시방서우선)", "work_type_major": "건축/타일",
     "work_type_detail": "[공용151,전유71] 공사시방서 50%→BUT '중대한 기능/안전상 시공기준'→표준시방서 우선. 2015표준시방서 '빈틈없이'→100% 기준. 2021시방서 80%=사용승인후 개정→미적용",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED(100%기준)"},
    {"defect_id": "도막방수_3mm_3회_바름기준", "work_type_major": "방수",
     "work_type_detail": "[공용93] 84,201,526원. 2015표준시방서 평균3mm+3회도포. 감리승인 카탈로그=일반설명서≠특기시방서. '중대한 안전상 기준'→표준시방서 우선",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "복합방수_프라이머_제외_시공비차액", "work_type_major": "방수",
     "work_type_detail": "[공용131] 210,683,836원. MAS복합방수 두께3mm지시→실측 바닥2.04/벽2.92mm. 프라이머=접착력→두께 무관→일위대가 제외. 카탈로그≠특기시방서",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_부착강도_에폭시주입_보수", "work_type_major": "건축/타일",
     "work_type_detail": "[공용119,전유58] 바닥+벽체타일 부착강도 부족=하자. 시험기준=4주 이상(최소). 바닥타일도 시방서 검사 적용. 보수방법=에폭시주입(철거재시공 과다). 균열/들뜸 중복수량+욕실거울장 뒷면적 공제",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "시멘트모르타르_18mm_기준", "work_type_major": "건축/미장",
     "work_type_detail": "초벌7+재벌7+정벌4=18mm. 공사시방서도 3회바름 지시. 2회바름=예외적 허용≠일반 시공. ±10% 허용오차=불가피 오차 최소기준≠축소허용",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "아울렛박스_커버_미시공_하자", "work_type_major": "전기",
     "work_type_detail": "[전유67-2] 170,920,795원. 콘크리트박스도 덮개 필요(아웃렛박스류 규정→콘크리트박스 제외 불가). 배선노출→누전/화재/습기/곤충 위험",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "월패드_예비전원_미시공_하자", "work_type_major": "전기/통신",
     "work_type_detail": "[전유66] 22,071,758원. 홈네트워크 설비 설치=임의→BUT 설치 선택한 이상 고시기준(§11①예비전원) 적합 필요. 월패드(CVnet CSH-5100)=지능형 홈네트워크 해당",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "제척기간_도과_일부세대", "work_type_major": "법리",
     "work_type_detail": "4차(31세대)→2년차 도과. 5차(3세대)+6차(2세대)→2,3년차 도과. 입주자대표회의 하자보수청구≠구분소유자 하자담보추급권 행사(2009다34405)",
     "warranty_year": "2~3년차", "judgment_result": "ACCEPTED(제척도과)"},
    {"defect_id": "조경_추가식재비_공제", "work_type_major": "조경",
     "work_type_detail": "[공용88,169] 하자보수확인서=면책 아님. BUT 재식재1,274주 비용 123,727,136원 공제. 공용88→0원, 공용169→25,788,104원",
     "warranty_year": "3년차", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "창호_충진재_모르타르_기준", "work_type_major": "건축/창호",
     "work_type_detail": "[공용103,전유65] 2015표준시방서 알루미늄창호→'모르타르 충전' 원칙. 우레탄폼=단열/차음/내충격성 동일담보 불가. LH핸드북≠설계도서",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 718345925, "judgment_amount": 157690385, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 1915589134, "judgment_amount": 56080590, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 1197243209, "judgment_amount": 72664768, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 957794567, "judgment_amount": 326015913, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "코오롱글로벌(시공사, 조합해산→§9③)",
     "area_type": "채권양도874.5세대(95.39%)",
     "final_liability_amount": 2028451075,
     "notes": "6차 분할양도. 1차1,862M+2차77M+3차10M+4차68M+5차4M+6차3M. 제척기간도과(4~6차 일부세대 2,3년차). 민법 연5%→판결선고일(2025.2.12) 후 연12%"},
    {"responsible_party": "건설공제조합(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 612451656,
     "notes": "공동581M+단독30M=612M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "extraction_confidence": "high",
    "extraction_notes": "79페이지(OCR 보통, QR워터마크). 서울중앙지법 제36민사부. 주요 판시: (1)85%책임제한(2년11월), (2)조합2022.6.25해산→§9③, (3)균열재료비 감정실무단가 유지(P105와 대비), (4)액체방수4mm→하자전액제외(P105와 동일기준), (5)타일뒤채움100%(표준시방서 우선, P105 70%와 대비), (6)도막방수3mm/3회, (7)타일부착강도=바닥포함 하자, (8)모르타르18mm, (9)아울렛박스 커버+월패드 예비전원=하자, (10)제척기간도과(4~6차), (11)창호 모르타르충전 원칙"
  }
}

for pid, data in [("P104", d104), ("P105", d105), ("P106", d106)]:
    with open(os.path.join(BASE, f"{pid}_judgment.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{pid} saved")
