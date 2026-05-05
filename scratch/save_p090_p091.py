import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P090
data90 = {
  "project": {
    "project_id": "P090", "case_no": "2021가합529818", "case_name": "손해배상(기)",
    "project_name": "해운대자이2차아파트", "location": "부산 해운대구 해운대로469번길 110(우동)",
    "total_units": 813, "total_buildings": 8, "use_approval_date": "2018-01-31",
    "lawsuit_date": "2021-05-26", "judgment_date": "2023-09-21",
    "court_name": "서울중앙지방법원", "court_division": "제47민사부"
  },
  "parties": [
    {"party_name": "해운대자이2차아파트 입주자대표회의", "party_role": "원고",
     "representative": "김진명(대표자)", "law_firm": "법무법인 황해(담당변호사 조준상,황규현,박민주)",
     "liability_ratio": None, "area_assignment_ratio": 0.9956},
    {"party_name": "우동6구역주택재개발정비사업조합", "party_role": "피고_분양자(조합, 해산→청산종결→무자력/§9③)",
     "representative": "홍성숙(대표청산인)", "law_firm": None,
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "지에스건설 주식회사", "party_role": "피고_시공사(§9③ 조합해산→직접책임)",
     "representative": "임병용,허창수(대표이사)", "law_firm": "법무법인 거산(담당변호사 김태현)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 거산",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "조합해산_시공사직접책임", "work_type_major": "법리",
     "work_type_detail": "우동6구역조합=2019.3.16해산, 2020.1.8청산종결→§9③ 해산사유→GS건설 직접 책임",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm기준", "work_type_major": "방수",
     "work_type_detail": "[공용3-4,3-7,전유1-40-2] 2013표준시방서=4mm. 벽6mm 배척. 특기시방서 미인정. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(4mm기준)"},
    {"defect_id": "도막방수_3mm기준_저가재료적용", "work_type_major": "방수",
     "work_type_detail": "[공용3-2,3-3,3-6,3-8,전유1-40-1,3-5] 표준시방서=3mm/3회바름. 제조사시방서(2mm/2회)배척. 대법원(저렴보수가능시)→감정인 보완단가 적용→감액",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "PARTIAL(감액)"},
    {"defect_id": "타일_뒤채움_100%", "work_type_major": "건축/타일",
     "work_type_detail": "[전유1-1] 표준시방서=빈틈없이. 80%=최소기준. 뒤채움부족→들뜸/탈락 초래→100%기준 인정",
     "location_category": "전유부분", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-106,1-108] 0.3mm미만 포함. 방수키 시공→BUT 외기유입/결로/단열저하 미차단. 표면처리=근본보수 불가→충전식 인정. 건설감정실무(2016)기준",
     "location_category": "공용부분", "location_sub": "외벽", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "대피공간_도어체크_미시공_배제", "work_type_major": "건축/방화",
     "work_type_detail": "[전유1-3] 설계도면 미지시. 국토부 유권해석(2018.1.23이후)=사업승인 이전 적용 불가. 대피공간=최종목적지→재실자 직접폐쇄→하자 배제",
     "location_category": "전유부분", "location_sub": "방화문", "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "상가_하자_별도판단_기각", "work_type_major": "법리",
     "work_type_detail": "상가15세대 중 5세대 양수→BUT 감정서=아파트만 대상. 상가 하자 입증 부족→청구기각",
     "location_category": "법리", "location_sub": "상가", "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "제척기간_2_3년차_도과", "work_type_major": "법리",
     "work_type_detail": "2~5차 양도세대 일부: 사용검사2018.1.31→2,3년차 제척기간 도과. 공용32.8M+전유36.0M=68.8M 소멸",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~3년차", "judgment_result": "PARTIAL(도과)"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 722824651, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1927532401, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1204707751, "judgment_amount": None, "status": "80%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 963766201, "judgment_amount": None, "status": "80%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "우동6구역조합(분양자, 해산→청산종결)",
     "area_type": "채권양도809.5세대(99.56%)",
     "final_liability_amount": 2906364405,
     "notes": "조합 단독(해산전 하자보수비용 기준). 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "GS건설(시공사, §9③ 조합해산→직접책임, 공동)",
     "area_type": "채권양도809.5세대(99.56%)",
     "final_liability_amount": 2587029141,
     "notes": "하자보수비3,233M×80%=2,587M. 조합과 공동. 5차양도 제척기간 도과 공제. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 931891170,
     "notes": "공동873M+단독58.5M=931M. 80%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~5",
    "extraction_confidence": "high",
    "extraction_notes": "83페이지 추출. 서울중앙지방법원. 재개발조합(해산/청산종결)+GS건설(시공)+주택도시보증공사. 상가15세대 별도판단(기각). 주요 판시: (1)80%책임제한, (2)조합해산→§9③ GS건설직접, (3)액체방수4mm, (4)도막방수3mm(저가재료적용), (5)타일100%, (6)층간균열 충전식, (7)대피공간 도어체크 배제(2018.1.23이전 사업승인)"
  }
}
with open(os.path.join(BASE, "P090_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data90, f, ensure_ascii=False, indent=2)
print("P090 saved")

# P091
data91 = {
  "project": {
    "project_id": "P091", "case_no": "2021가합541771", "case_name": "하자보수금 등 청구의 소",
    "project_name": "롯데캐슬더퍼스트 1차아파트", "location": "원주시 지정면 가곡로 50(가곡리)",
    "total_units": 1243, "total_buildings": 10, "use_approval_date": "2018-06-26",
    "lawsuit_date": "2021-07-01", "judgment_date": "2024-12-11",
    "court_name": "서울중앙지방법원", "court_division": "민사부"
  },
  "parties": [
    {"party_name": "롯데캐슬더퍼스트1차 입주자대표회의", "party_role": "원고",
     "representative": "최윤태(회장)", "law_firm": "법무법인 산하(담당변호사 이동현,장성학,홍경원)",
     "liability_ratio": None, "area_assignment_ratio": 0.9945},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_분양자+시공사(겸업)",
     "representative": "하석주(대표이사)", "law_firm": "법무법인(유한) 정률(담당변호사 강형석,송종호,이승원,전윤선)",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인(유한) 정률",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "분양자겸시공사_단독책임", "work_type_major": "법리",
     "work_type_detail": "롯데건설=분양자+시공사 겸업→별도 §9③ 판단 불요. 분양자 지위로 직접 책임",
     "location_category": "법리", "location_sub": "책임구조", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "보조참가인_6인", "work_type_major": "법리",
     "work_type_detail": "대한전선/코콤/드림월드/박준석/현대엘리베이터/골프존=보조참가인. 전기/통신/승강기/스크린골프 등 개별 하자항목 관련",
     "location_category": "법리", "location_sub": "보조참가", "warranty_year": "전체", "judgment_result": "참가"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 842502435, "judgment_amount": None, "status": "적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 2246673160, "judgment_amount": None, "status": "적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1404170724, "judgment_amount": None, "status": "적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1123336580, "judgment_amount": None, "status": "적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "롯데건설(분양자+시공사, 겸업)",
     "area_type": "채권양도1236세대(99.45%)",
     "final_liability_amount": 2444022769,
     "notes": "4차 양도(1,112→102→20→2세대). 청구금액6,020M→인용2,444M(40.6%). 민법 연5%→판결선고일(2024.12.11) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 907373668,
     "notes": "공동903M+단독3.4M=907M. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 2, "has_appendix_table": True,
    "appendix_pages": "별지2~3(57페이지)",
    "extraction_confidence": "medium",
    "extraction_notes": "63페이지(본문7+별지57) 추출. OCR품질 낮음(글자 분리). 서울중앙지방법원. 롯데건설(분양자+시공사 겸업)+주택도시보증공사. 보조참가인6인(대한전선/코콤/드림월드/박준석/현대엘리베이터/골프존). 본문 7페이지만 추출→개별 하자항목 상세 미확인(별지에 포함). 인용금액=2,444,022,769원"
  }
}
with open(os.path.join(BASE, "P091_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data91, f, ensure_ascii=False, indent=2)
print("P091 saved")
