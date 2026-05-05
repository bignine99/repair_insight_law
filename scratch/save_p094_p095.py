import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P094
data94 = {
  "project": {
    "project_id": "P094", "case_no": "2021가합569908", "case_name": "하자보수에 갈음하는 손해배상금",
    "project_name": "이편한세상한강신도시2차아파트", "location": "김포시 김포한강8로 173-59(마산동)",
    "total_units": 807, "total_buildings": 8, "use_approval_date": "2018-05-03",
    "lawsuit_date": "2021-10-22", "judgment_date": "2025-05-28",
    "court_name": "서울중앙지방법원", "court_division": "제23민사부"
  },
  "parties": [
    {"party_name": "이편한세상한강신도시2차아파트 입주자대표회의", "party_role": "원고",
     "representative": "임종민(회장)", "law_firm": "법무법인 더 에이치 황해(담당변호사 이나윤,강수민)",
     "liability_ratio": None, "area_assignment_ratio": 0.9642},
    {"party_name": "김포도시관리공사", "party_role": "피고_시행자(분양자)",
     "representative": "김동석(사장)", "law_firm": "법무법인(유한) 에이펙스(담당변호사 이다희)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "최영묵", "law_firm": "법무법인(유한) 우면(담당변호사 김한수)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "디엘건설 주식회사", "party_role": "보조참가인_시공사",
     "representative": "박유신(대표이사)", "law_firm": "법무법인(유한) 우면",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "대림통상 주식회사", "party_role": "보조참가인_욕실장",
     "representative": "손병국(대표이사)", "law_firm": None, "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "해광이엔씨 주식회사", "party_role": "보조참가인_기계설비",
     "representative": "조인호(대표이사)", "law_firm": None, "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "현대엘리베이터 주식회사", "party_role": "보조참가인_승강기",
     "representative": "조재천(대표이사)", "law_firm": None, "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "퇴직공제부금비_포함", "work_type_major": "법리/비용",
     "work_type_detail": "감정인 제외→BUT 건설산업기본법§87=의무가입 외 공사도 퇴직공제부금 포함 가능. 조달청 원가계산 제비율=퇴직공제부금 포함. 민간공사현장에서도 원가산정 자료로 준용. 하자보수비에 포함 인정",
     "location_category": "법리", "location_sub": "비용산정", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경_수목_고사_대체식재_공제", "work_type_major": "조경",
     "work_type_detail": "[공용44] 최초 감정 302M→추가 감정(대체식재 103M)→200M 인정. 피고 추가식재=미관향상/대체→하자보수비 공제",
     "location_category": "공용부분", "location_sub": "조경", "warranty_year": "미시공", "judgment_result": "PARTIAL(감액)"},
    {"defect_id": "옥상_캐노피_도장_미시공_제외", "work_type_major": "건축/도장",
     "work_type_detail": "[공용60] 감정인=외벽으로 검토→BUT 설계자(희림종합건설)=별도 마감 미설계→감정인 하자 제외. 실내재료마감표=중층부 외벽만 해당",
     "location_category": "공용부분", "location_sub": "도장", "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "계단실_방화문_유효너비_제외", "work_type_major": "건축/방화",
     "work_type_detail": "[공용145] 유효너비 0.84m(0.9m 기준 미달)→BUT 직통계단=피난계단 아님(건축법 시행령§35). 설계자(희림종합건설)=직통계단. 0.06m 부족→기능상 지장 없음→제외",
     "location_category": "공용부분", "location_sub": "방화", "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "홈게이트웨이_미시공_제외", "work_type_major": "전기/통신",
     "work_type_detail": "[전유43] 월패드(현대통신 DWP-1004HT)=홈게이트웨이 기능 포함. KC인증 충족. KAS인증 필수 아님. 국토부/과기부 회신. 2016 개정으로 KS X 4501 의무 삭제",
     "location_category": "전유부분", "location_sub": "통신", "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "욕실_바닥_타일_두께_제외", "work_type_major": "건축/타일",
     "work_type_detail": "[전유58] 실측8mm(도면10mm)→BUT 설계자=타일+접착제 포함 10mm. KS L=제조자 결정. 감정인=변경시공 하자 아님→제외",
     "location_category": "전유부분", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "균열보수_저가재료_적용", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1항,전유1항] 표준품셈→건설감정실무(2016)=현장여건 고려. 저렴재료=소기목적달성가능(2004다35625). 공용1,287M, 전유5.2M으로 감액",
     "location_category": "공용/전유", "location_sub": "균열", "warranty_year": "10년차", "judgment_result": "PARTIAL(감액)"},
    {"defect_id": "무늬코트_상도_미시공_감액", "work_type_major": "건축/도장",
     "work_type_detail": "[공용70] 수성펜 시험→미시공 확인. 상도재=승인제품 BUT 실제 시공 증명 불능. 뿜칠 1회 기준→84M으로 감액. 성분분석 미신청→피고 불리하게",
     "location_category": "공용부분", "location_sub": "도장", "warranty_year": "미시공", "judgment_result": "PARTIAL(감액)"},
    {"defect_id": "소화전함_호스걸이_제외", "work_type_major": "소방",
     "work_type_detail": "[공용72] 구 기술기준=호스수납장치(2017.12.28 삭제). 소방청=공간을 의미, 호스걸이 필수 아님. 사용승인도면 미지시. 기능상 지장 없음→제외",
     "location_category": "공용부분", "location_sub": "소방", "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "PIT_이질접합부_마감_인정", "work_type_major": "건축/미장",
     "work_type_detail": "[공용81] 표준시방서(벽돌공사편)→블록공사에도 적용(이질접합→균열방지). 코킹 미시공→기능상 지장",
     "location_category": "공용부분", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 707601532, "judgment_amount": 169317281, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 1464407178, "judgment_amount": 199393221, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 358643756, "judgment_amount": 358643756, "status": "85%적용(보증금액한도)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 921038491, "judgment_amount": 248216685, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "김포도시관리공사(시행자/분양자)",
     "area_type": "채권양도778세대(96.42%)",
     "final_liability_amount": 2908841482,
     "notes": "공용2,533M+전유888M=3,422M×85%=2,908M. 4차양도(채권양도통지 포함). 민법 연5%→판결선고일(2025.5.28) 후 연12%"},
    {"responsible_party": "건설공제조합(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 975570943,
     "notes": "공동975M. 85%적용(5년차=보증금액한도 적용). 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 10, "has_appendix_table": True,
    "appendix_pages": "별지1~2",
    "extraction_confidence": "high",
    "extraction_notes": "74페이지 추출. 서울중앙지방법원 제23민사부. 김포도시관리공사(시행자)+건설공제조합(보증)+보조참가인4(DL건설/대림통상/해광이엔씨/현대엘리베이터). 주요 판시: (1)85%책임제한, (2)퇴직공제부금비 포함(건설산업기본법§87), (3)조경 대체식재 공제, (4)옥상캐노피→설계자 의도 확인→제외, (5)계단실 방화문→직통계단→제외, (6)홈게이트웨이→KC인증 충족→제외, (7)타일두께→설계자 의도→제외, (8)균열 저가재료감액, (9)소화전함 호스걸이→제외"
  }
}
with open(os.path.join(BASE, "P094_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data94, f, ensure_ascii=False, indent=2)
print("P094 saved")

# P095
data95 = {
  "project": {
    "project_id": "P095", "case_no": "2021가합572935", "case_name": "손해배상(기)",
    "project_name": "연제롯데캐슬앤데시앙아파트", "location": "부산 연제구 월드컵대로 55(연산동)",
    "total_units": 1168, "total_buildings": 8, "use_approval_date": "2018-10-12",
    "lawsuit_date": "2021-07-27", "judgment_date": "2024-10-23",
    "court_name": "서울중앙지방법원", "court_division": "제45민사부"
  },
  "parties": [
    {"party_name": "연제롯데캐슬앤데시앙 입주자대표회의", "party_role": "원고",
     "representative": "이종환(회장)", "law_firm": "법무법인 해강(담당변호사 남대건)",
     "liability_ratio": None, "area_assignment_ratio": 0.9785},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_시공사(101~104동, 대표사)",
     "representative": "박현철(대표이사)", "law_firm": "법무법인 민주(담당변호사 허반석)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주식회사 태영건설", "party_role": "피고_시공사(105~108동)",
     "representative": "이재규(대표이사)", "law_firm": "법무법인 퍼스트(담당변호사 양동혁)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증(롯데+태영 각각)",
     "representative": "권형택(사장)", "law_firm": "법무법인 민주/퍼스트",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "연산제4구역주택재건축정비사업조합", "party_role": "비당사자_분양자(해산, 2019.4.11)",
     "representative": None, "law_firm": None, "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "조합해산_시공사_연대_직접책임", "work_type_major": "법리",
     "work_type_detail": "연산4조합=2019.4.11해산→§9③→롯데건설+태영건설 연대 직접책임. 공동시공(101~104롯데, 105~108태영)",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm기준", "work_type_major": "방수",
     "work_type_detail": "[공용158,전유44] 2013표준시방서=4mm. 준공도면='액체방수1종'→1999시방서 기준→감정인15mm변경→BUT 설계자(신성이엔지)='4mm 염두하고 설계'. 15mm시공시 면적축소 문제. KS F 4925(5mm)=시험체 규격→하자판단 부적절. 노무품30%제한 배척",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(4mm기준)"},
    {"defect_id": "욕실벽체_시멘트몰탈_제외", "work_type_major": "건축/미장",
     "work_type_detail": "[전유47,공용107] '액체방수 위 시멘트몰탈'=붙임몰탈(떠붙임). 설계자=별도 미장바름 아님. 형별성능관계내역=단열계산용→시공상세도 아님. 설계기준30mm(+공차5mm)→현재 시공 충족→하자 제외",
     "location_category": "공용/전유", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "조적부_시멘트몰탈_15mm기준", "work_type_major": "건축/미장",
     "work_type_detail": "[전유54] 표준시방서=15mm(기타). 형별성능관계내역=20mm→BUT 단열계산용 도면→시공상세도 아님(확정판결 서울고등법원 2022나2004098 참조). 설계자='시공상세도로 오인하면 안됨'. 롯데 17.09mm(정상)/태영 14.14mm(하자)",
     "location_category": "전유부분", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "PARTIAL(태영만 하자)"},
    {"defect_id": "보조참가인_6인", "work_type_major": "법리",
     "work_type_detail": "롯데참가: 대한전선(동파방지열선)/드림월드(조경시설물)/제너텍(AL창호)/대동녹지건설(조경식재)/네스에프엔씨(온돌마루판). 롯데+태영참가: 코콤(홈네트워크)",
     "location_category": "법리", "location_sub": "보조참가", "warranty_year": "전체", "judgment_result": "참가"},
    {"defect_id": "시공사별_보증_분리", "work_type_major": "법리",
     "work_type_detail": "롯데건설 보증(3,807M)+태영건설 보증(2,755M)=별도 보증계약. 보증공사는 각 시공사별로 공동지급",
     "location_category": "법리", "location_sub": "보증구조", "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증_롯데(2년)", "issuer": "주택도시보증공사", "bond_amount": 571078112, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증_롯데(3년)", "issuer": "주택도시보증공사", "bond_amount": 1522874967, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증_롯데(5년)", "issuer": "주택도시보증공사", "bond_amount": 951796855, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증_롯데(10년)", "issuer": "주택도시보증공사", "bond_amount": 761437484, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증_태영(2년)", "issuer": "주택도시보증공사", "bond_amount": 413386521, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증_태영(3년)", "issuer": "주택도시보증공사", "bond_amount": 1102364058, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증_태영(5년)", "issuer": "주택도시보증공사", "bond_amount": 688977537, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증_태영(10년)", "issuer": "주택도시보증공사", "bond_amount": 551182029, "judgment_amount": None, "status": "80%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "롯데건설+태영건설(시공사, 연대)",
     "area_type": "채권양도1142세대(97.85%)",
     "final_liability_amount": 1669054190,
     "notes": "전체 하자보수비2,380M→채권양도+제척기간→2,086M×80%=1,669M. 청구금액4,983M→인용1,669M(33.5%). 조합해산→§9③→연대. 민법 연5%→판결선고일(2024.10.23) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 롯데분)",
     "area_type": "롯데 시공부분(101~104동)",
     "final_liability_amount": 373070218,
     "notes": "공동356M+단독16.6M=373M. 80%적용. 상법 연6%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 태영분)",
     "area_type": "태영 시공부분(105~108동)",
     "final_liability_amount": 282854295,
     "notes": "공동266M+단독16.6M=282M. 80%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 6, "has_appendix_table": True,
    "appendix_pages": "별지1~5",
    "extraction_confidence": "high",
    "extraction_notes": "99페이지 추출. 서울중앙지방법원 제45민사부. 조합해산→롯데건설+태영건설 연대(공동시공)+주택도시보증공사(각 시공사별 별도보증). 보조참가인6인. 주요 판시: (1)80%책임제한, (2)조합해산→§9③→공동시공사 연대, (3)액체방수4mm(설계자 의도=4mm 염두), (4)욕실벽체 시멘트몰탈=붙임몰탈→하자제외, (5)조적부 몰탈 15mm기준(형별성능관계내역≠시공상세도), (6)시공사별 보증 분리(롯데3,807M/태영2,755M)"
  }
}
with open(os.path.join(BASE, "P095_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data95, f, ensure_ascii=False, indent=2)
print("P095 saved")
