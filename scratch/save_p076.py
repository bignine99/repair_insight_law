import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P076", "case_no": "2020가합576329", "case_name": "하자보수금 등 청구의 소",
    "project_name": "롯데캐슬더퍼스트(안산)", "location": "안산시 단원구 원초로 61(초지동)",
    "total_units": 469, "total_buildings": 4, "use_approval_date": "2018-05-30",
    "lawsuit_date": "2020-08-27", "judgment_date": "2023-08-16",
    "court_name": "서울중앙지방법원", "court_division": "제24민사부"
  },
  "parties": [
    {"party_name": "롯데캐슬더퍼스트아파트 입주자대표회의", "party_role": "원고",
     "representative": "임광섭(회장)", "law_firm": "법무법인 로원(담당변호사 최영동), 법무법인 박앤정(담당변호사 채양석)",
     "liability_ratio": None, "area_assignment_ratio": 0.997750},
    {"party_name": "군자주공5단지주택재건축정비사업조합", "party_role": "피고_분양자(해산→청산중, 무자력)",
     "representative": "정영배(대표청산인)", "law_firm": "변호사 박동진",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_시공사(§9③)",
     "representative": "하석주(대표이사)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "액체방수_4mm기준", "work_type_major": "방수",
     "work_type_detail": "2006년 표준시방서 두께기준 삭제→2013년 4mm 기준. 원고 주장 공사시방서(벽6/바닥10) 적용 증거 부족→4mm 기준 적용. 노무비 포함 적정",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_부착강도_철거재시공", "work_type_major": "건축/타일",
     "work_type_detail": "바닥타일도 표준시방서 적용(벽/바닥 미구분). 에폭시 주입 시연→[공용추가17-1] 부적격(재시공), [공용추가17-2] 적격(에폭시). 시일경과 강도감소 근거 없음",
     "location_category": "공용/전유", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용223,226] 0.3mm 미만도 충전식 보수. 표면처리 부적정(누수/외기침투 가능성). 보통인부 고소할증 적용 적정(팀작업 원칙)",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_100%기준", "work_type_major": "건축/타일",
     "work_type_detail": "[전유11] 떠붙이기→100%=표준시방서 기준. 대한건축학회 80%=최소기준→하자보수비 산정에 불적용. 뒤채움 부족→파손/탈락 위험",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "배수관_소제구_미시공", "work_type_major": "설비",
     "work_type_detail": "[공용30] 기구트랩=용이분리 구조→소제구 설치 예외→하자 제외",
     "location_category": "공용부분", "location_sub": "배관",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "아트월_탈락_손해가산", "work_type_major": "건축/마감",
     "work_type_detail": "[전유29] 101동 1503호 아트월 탈락→컴퓨터,TV,TV장 파손 3,342,000원 가산 인정",
     "location_category": "전유부분", "location_sub": "아트월",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조합_해산→시공사_직접책임", "work_type_major": "법리",
     "work_type_detail": "조합 2019.6.11 해산(2019.7.1 등기)→청산중. 자본995M<손해배상채무→무자력. §9③→롯데건설 직접책임",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 445084710, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1186892561, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 741807850, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 593446280, "judgment_amount": None, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "조합(분양자)+롯데건설(시공사, 공동)", "area_type": "채권양도468세대(99.78%)",
     "final_liability_amount": 1359361372,
     "notes": "공용775M+전유818M+산안비5.3M=1,599M×85%=1,359,361,372원. 1,000M@2020.9.12+359M@2023.3.15. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 352571452,
     "notes": "공동351M(조합+롯데건설과)+단독0.6M. 합계352M. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 7, "has_appendix_table": True,
    "extraction_confidence": "high",
    "extraction_notes": "34+12페이지(별지) 추출. 재건축정비사업조합(안산 군자주공5단지). 보조참가인: 코콤(홈네트워크),드림월드(조경놀이),대한전선(동파열선). 주요 판시: (1)액체방수 4mm 기준(2013 표준시방서), (2)바닥타일도 부착강도 기준 적용, (3)에폭시 주입 시연→항목별 적정 보수방법 판정, (4)타일 뒤채움100%=표준시방서 기준, (5)층간균열 충전식+보통인부 고소할증, (6)조합 해산→무자력→§9③ 시공사 직접책임, (7)책임제한85%"
  }
}
path = os.path.join(BASE, "P076_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P076 saved -> {path}")
