import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P084", "case_no": "2021가합33848", "case_name": "하자보수금 등 청구",
    "project_name": "디엠씨센트럴아이파크아파트", "location": "서울 서대문구 증가로 150(남가좌동)",
    "total_units": 1061, "total_buildings": 13, "use_approval_date": "2018-12-31",
    "lawsuit_date": "2021-04-19", "judgment_date": "2024-11-21",
    "court_name": "서울서부지방법원", "court_division": "제14민사부"
  },
  "parties": [
    {"party_name": "디엠씨센트럴아이파크아파트 입주자대표회의", "party_role": "원고",
     "representative": "차준호(회장)", "law_firm": "법무법인 태성(담당변호사 남덕호)",
     "liability_ratio": None, "area_assignment_ratio": 0.9397},
    {"party_name": "남가좌동제1구역주택재건축정비사업조합", "party_role": "피고_분양자(재건축조합, 대표청산인)",
     "representative": "정호(대표청산인)", "law_firm": "법무법인 화담(담당변호사 이대규)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "에이치디씨현대산업개발 주식회사", "party_role": "피고_시공사(§9③ 조합+시공사 공동책임)",
     "representative": "최익훈,정익희,김회언(공동대표)", "law_firm": "법무법인 공유(담당변호사 이창록)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 공유(담당변호사 이창록)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "액체방수_4mm기준_인정", "work_type_major": "방수",
     "work_type_detail": "[공용85,164~168,전유55,56,67] 2006시방서=두께기준 없음. 2013시방서=4mm최소→이를 적용. 감정인 10/6mm 기준 배척→4mm 기준으로 감액. 노무비 포함은 인정",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "PARTIAL"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1] 건설감정실무=충전식. 보통인부 고소할증 인정. 피고 제시 저렴재료 배척(동등성능 미증명)",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "선보수비_하자제외", "work_type_major": "법리",
     "work_type_detail": "[공용24,42,53] 감정인 현장조사 전 보수 완료→시공상 원인/담보기간내 발생/적정비용 미확인. 선보수비 전액 하자 제외",
     "location_category": "공용부분", "location_sub": "선보수",
     "warranty_year": "해당없음", "judgment_result": "REJECTED"},
    {"defect_id": "외벽석재_꽂임촉_미시공", "work_type_major": "건축/석재",
     "work_type_detail": "[공용77] 2006표준시방서=꽂임촉 직접 지시 없으나, 앵커긴결공법 연결철물 규정 존재. 에폭시본드만으로 장기 안전성 미확보→하자 인정",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경수_고사_인정", "work_type_major": "조경",
     "work_type_detail": "[공용43] 부실식재→고사=시공상 과실. 유지관리 소홀로 단기고사 불가. 기시공 보수비(67M) 미공제(소 제기 전 보수분)",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "3년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "채권양도포기_확약서_무효", "work_type_major": "법리",
     "work_type_detail": "103동101호: 1차양도통지 후 확약서→양도철회 효력 없음(민법§452②). 101동402호/103동201호: 확약서=양도금지특약→양수인(원고) 선의→대항불가(민법§449②, 전합2016다24284)",
     "location_category": "법리", "location_sub": "채권양도",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "부가가치세_미공제", "work_type_major": "법리",
     "work_type_detail": "재건축조합=관리처분인가→매입세액공제 불가(조특법§104의7③). 원고(입대위)=비영리사단→사업자 아님. 부가세 공제/환급 불가능→손해배상에서 미공제",
     "location_category": "법리", "location_sub": "부가가치세",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 902087100, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 2405565600, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1503478500, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1202782800, "judgment_amount": None, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "조합(분양자)+HDC현대산업개발(시공사, 공동)",
     "area_type": "채권양도998세대(93.97%)",
     "final_liability_amount": 3234509681,
     "notes": "공용+전유=3,805M×85%=3,234,509,681원. §9③→조합+시공사 공동. 3차 분할. 2/3차 양도세대 2,3년차 제척기간 도과분 제외. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 1996095408,
     "notes": "공동1,774M+단독221M=총1,996M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 7, "has_appendix_table": True,
    "appendix_pages": "별지1~3",
    "extraction_confidence": "high",
    "extraction_notes": "61페이지 추출. 서울서부지방법원. 재건축조합(대표청산인)+HDC현대산업개발(분할승계)+주택도시보증공사. 주요 판시: (1)액체방수 4mm기준(10/6mm 배척→P082/P083과 다른 판단), (2)층간균열 충전식, (3)선보수비 전액 제외, (4)외벽석재 꽂임촉, (5)조경수 고사, (6)채권양도포기 확약서=양도금지특약(전합 판례 적용), (7)부가세 미공제(재건축조합 특수)"
  }
}
path = os.path.join(BASE, "P084_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P084 saved -> {path}")
