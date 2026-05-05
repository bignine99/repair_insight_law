import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P098
data98 = {
  "project": {
    "project_id": "P098", "case_no": "2022가합511807", "case_name": "손해배상(기)",
    "project_name": "쌍용역코오롱하늘채 아파트", "location": "천안시 서북구 월봉로 15(쌍용동)",
    "total_units": 454, "total_buildings": 4, "use_approval_date": "2018-05-04",
    "lawsuit_date": "2022-02-18", "judgment_date": "2024-01-24",
    "court_name": "서울중앙지방법원", "court_division": "제45민사부"
  },
  "parties": [
    {"party_name": "쌍용역코오롱하늘채 아파트 입주자대표회의", "party_role": "원고",
     "representative": "박주종(회장)", "law_firm": "법무법인 중추(담당변호사 소준)",
     "liability_ratio": None, "area_assignment_ratio": 0.980341},
    {"party_name": "류동선", "party_role": "피고_분양자",
     "representative": None, "law_firm": "변호사 홍지만",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "코오롱글로벌 주식회사", "party_role": "피고_시공사(§9③ 기각=무자력 아님)",
     "representative": "윤창운(대표이사)", "law_firm": "변호사 홍지만",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "박영빈(이사장)", "law_firm": "변호사 홍지만",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "시공사_무자력_부정", "work_type_major": "법리",
     "work_type_detail": "피고 분양자(류동선)에 무자력 등 §9③ 사유 미입증→코오롱글로벌(시공사) 청구 기각",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "액체방수_4mm기준_준공내역서배척", "work_type_major": "방수",
     "work_type_detail": "원고=준공내역서 '1종'→1999표준시방서(벽12mm/바닥20mm) 주장→BUT 설계도면/공사시방서에 지시없음→2015표준시방서 4mm 적용. 설계도서 우선순위(주택설계도서작성기준§10②). 1994/1999시방서≠2015시방서 재료량 상이",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "ACCEPTED(4mm기준)"},
    {"defect_id": "단열성능관계내역_두께기준", "work_type_major": "건축/미장",
     "work_type_detail": "[전유37,40,43,44] 단열성능관계내역=사용승인도면→두께기준으로 하자 판단 가능. 열전도율×열전도저항→두께 역산 타당. 전유37=온돌마루 본드포함10mm→7.5mm+본드=10mm→정상→제외. 전유40=22mm→BUT 설계자 의도 액체방수4mm포함→18mm로 감액",
     "location_category": "전유부분", "location_sub": "미장/온돌", "warranty_year": "변경시공", "judgment_result": "PARTIAL(일부감액)"},
    {"defect_id": "층간이음부_충전식_유지", "work_type_major": "건축/구조",
     "work_type_detail": "0.3mm미만 균열→표면처리=표면만 은폐→근본보수 아님. Cold Joint→온도차 신축팽창→재발 가능성. 건설감정실무(2016)=0.3mm 불문 충전식 적용",
     "location_category": "공용부분", "location_sub": "외벽균열", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "고소할증_보통인부_적용", "work_type_major": "건축/균열",
     "work_type_detail": "건설감정실무=보통인부/기능공 구분 없이 일률 위험할증. 보통인부=기능공 보조→작업능률 저하 수반",
     "location_category": "공용부분", "location_sub": "외벽", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "준공내역서_하자기준_보충", "work_type_major": "법리",
     "work_type_detail": "[공용72,81,85] 준공내역서=수량산출서. 준공도면 누락사항→보충기준. 계단실난간H1200/융착식라인마킹/오픈트렌치 방수모르타르20mm/L형강 아연도금 등",
     "location_category": "공용부분", "location_sub": "설계도서", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경_추가식재비_공제", "work_type_major": "조경",
     "work_type_detail": "[공용32] 추가식재 15주=4,170,705원→전체조경/쾌적환경 고려→공제 인정",
     "location_category": "공용부분", "location_sub": "조경", "warranty_year": "미시공", "judgment_result": "PARTIAL(감액)"},
    {"defect_id": "가요전선관_20cm_미시공", "work_type_major": "전기",
     "work_type_detail": "[전유38] 전기시방서=이중천장 매입형→가요전선관+콘넥타 시공 지시. 20cm 가량 미시공→하자 인정. 내선규정 30cm이하 예외=해당 안됨(욕실 제외 실내 천장)",
     "location_category": "전유부분", "location_sub": "전기", "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "부가가치세_공제_부정", "work_type_major": "법리",
     "work_type_detail": "구분소유자=사업자 아님→부가가치세 매입세액 공제/환급 불가→손해배상액에서 공제 불가(2004다39511, 2014다219279)",
     "location_category": "법리", "location_sub": "부가가치세", "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "2_3년차_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "사용검사2018.5.4→소제기2022.2.18→2,3년차 모두 제척기간 도과. 공용119M+전유84M=204M 소멸",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~3년차", "judgment_result": "PARTIAL(도과)"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 462760893, "judgment_amount": 100134238, "status": "80%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 1234029049, "judgment_amount": 64178354, "status": "80%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 771268156, "judgment_amount": 39890575, "status": "80%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 617014524, "judgment_amount": 167457006, "status": "80%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "류동선(분양자, 단독)",
     "area_type": "채권양도445세대(98.03%)",
     "final_liability_amount": 535923744,
     "notes": "공용351M+전유318M=669M×80%=535M. 코오롱글로벌(시공사)→분양자 무자력 미입증→기각. 민법 연5%→판결선고일(2024.1.24) 후 연12%"},
    {"responsible_party": "건설공제조합(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 371660173,
     "notes": "공동203M+단독168M=371M. 80%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 10, "has_appendix_table": True,
    "appendix_pages": "별지1~3",
    "extraction_confidence": "medium",
    "extraction_notes": "60페이지(OCR, 텍스트 일부 깨짐). 서울중앙지방법원 제45민사부. 류동선(분양자/개인)+코오롱글로벌(시공사,기각)+건설공제조합. 주요 판시: (1)80%책임제한, (2)시공사 무자력 미입증→기각, (3)액체방수4mm(2015표준시방서), (4)단열성능관계내역→두께기준, (5)준공내역서 보충기준, (6)부가가치세 공제 불가, (7)2,3년차 제척기간 전체 도과"
  }
}
with open(os.path.join(BASE, "P098_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data98, f, ensure_ascii=False, indent=2)
print("P098 saved")

# P099
data99 = {
  "project": {
    "project_id": "P099", "case_no": "2022가합515106", "case_name": "하자보수금 등 청구",
    "project_name": "새뜸마을4단지 아파트", "location": "세종특별자치시 새롬북로 13(새롬동)",
    "total_units": 1267, "total_buildings": 19, "use_approval_date": "2017-04-10",
    "lawsuit_date": "2022-03-21", "judgment_date": "2024-09-26",
    "court_name": "서울중앙지방법원", "court_division": "제47민사부"
  },
  "parties": [
    {"party_name": "새뜸마을4단지 입주자대표회의", "party_role": "원고",
     "representative": "손정민(회장)", "law_firm": "법무법인 태성(담당변호사 남덕호)",
     "liability_ratio": None, "area_assignment_ratio": 0.9608},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_공동분양자/시공사",
     "representative": "박현철(대표이사)", "law_firm": "법무법인 민주(담당변호사 김형근)",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "신동아건설 주식회사", "party_role": "피고_공동분양자/시공사",
     "representative": "김용선,우수영(대표이사)", "law_firm": "법무법인 화인(담당변호사 정유리,민혁준)",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인 민주/화인",
     "liability_ratio": 0.70, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "공동분양자_시공사_겸업", "work_type_major": "법리",
     "work_type_detail": "롯데건설+신동아건설=공동분양자 겸 시공사→별도 §9③ 판단 불요→직접 공동 손해배상책임",
     "location_category": "법리", "location_sub": "분양자/시공사 겸업", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "방화문_내화성능_부적합", "work_type_major": "건축/방화",
     "work_type_detail": "롯데: 현관2세트중1세트 불합격+계단실1세트중1세트. 신동아: 현관2세트중1세트+계단실1세트중1세트. 양면(미는면+당기는면) 세트기준. 사용6년3월→내화성능 급격감소 불가→최초 불량. 대량발주 단가→세대별 산정 원칙→감액불가(책임제한에서 고려)",
     "location_category": "공용/전유", "location_sub": "방화문", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_노무량_30%감액", "work_type_major": "방수",
     "work_type_detail": "[공용210~295,전유68~70] 감정인=노무량 m²당 70%감액→원고=부족두께비례 증액 주장→BUT 바탕정리 등 두께무관 공정 존재→두께비례 부정. 감정인 30% 적정→유지",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "어린이놀이터_고무칩_준공내역서", "work_type_major": "조경",
     "work_type_detail": "[공용237] 준공도면 누락→준공내역서=T75→보충기준 인정→신동아건설 하자 인정",
     "location_category": "공용부분", "location_sub": "놀이시설", "warranty_year": "변경시공", "judgment_result": "ACCEPTED(신동아만)"},
    {"defect_id": "걸레받이_수지미장_준공도면_우선", "work_type_major": "건축/미장",
     "work_type_detail": "[공용289] 준공도면=조적면 미장/골조면 견출→준공내역서=수지미장. 도면과 상충→도면 우선→하자 제외",
     "location_category": "공용부분", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "2_3년차_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "사용검사2017.4.10. 1차양도730세대(2022.3.21)+2차485.5세대(2022.4.6)+3차2세대(2022.5.26)+4차0.5세대(2024.5.28). 전체 2,3년차 제척기간 도과. 공용172M+전유368M=540M 소멸",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~3년차", "judgment_result": "PARTIAL(도과)"},
    {"defect_id": "보조참가인_5인", "work_type_major": "법리",
     "work_type_detail": "롯데참가: 박준석(조경)/티케이엘리베이터(승강기)/대한전선(동파방지열선). 신동아참가: 우드피아(도배)/네스에프엔씨(온돌마루)",
     "location_category": "법리", "location_sub": "보조참가", "warranty_year": "전체", "judgment_result": "참가"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1427464776, "judgment_amount": None, "status": "70%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 3806572732, "judgment_amount": None, "status": "70%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 2379107956, "judgment_amount": None, "status": "70%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1903286366, "judgment_amount": None, "status": "70%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "롯데건설+신동아건설(공동분양자/시공사, 공동)",
     "area_type": "채권양도1218세대(96.08%)",
     "final_liability_amount": 3374769885,
     "notes": "공용2,991M+전유1,829M=4,821M×70%=3,374M. 공동분양+시공 겸업→직접 공동책임. 청구6,636M→인용3,374M(50.8%). 민법 연5%→판결선고일(2024.9.26) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 1430367041,
     "notes": "공동1,001M+단독428M=1,430M. 70%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 7, "has_appendix_table": True,
    "appendix_pages": "별지1~3(78페이지)",
    "extraction_confidence": "medium",
    "extraction_notes": "138페이지(본문60+별지78, OCR 텍스트 일부 깨짐). 서울중앙지방법원 제47민사부. 롯데건설+신동아건설(공동분양/시공)+주택도시보증공사+보조참가인5인. 주요 판시: (1)70%책임제한(약5년8월 경과), (2)공동분양자/시공사 겸업→직접책임, (3)방화문 내화성능 부적합→양면 세트기준, (4)액체방수 노무량30% 감액 유지, (5)어린이놀이터 고무칩 T75(준공내역서), (6)2,3년차 전체 제척기간 도과"
  }
}
with open(os.path.join(BASE, "P099_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data99, f, ensure_ascii=False, indent=2)
print("P099 saved")
