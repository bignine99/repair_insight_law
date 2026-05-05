import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P079", "case_no": "2020가합597463", "case_name": "손해배상(기)",
    "project_name": "이편한세상 디오션시티", "location": "군산시 궁포2로 25(조촌동)",
    "total_units": 854, "total_buildings": 6, "use_approval_date": "2018-11-16",
    "lawsuit_date": "2020-10-15", "judgment_date": "2023-11-16",
    "court_name": "서울중앙지방법원", "court_division": "제47민사부"
  },
  "parties": [
    {"party_name": "이편한세상 디오션시티 입주자대표회의", "party_role": "원고",
     "representative": "강경권(대표자)", "law_firm": "법무법인(유한) 영진(담당변호사 유경재,정민영)",
     "liability_ratio": None, "area_assignment_ratio": 0.9847},
    {"party_name": "주식회사 디오션시티투", "party_role": "피고_위탁자(분양자 지위 승계)",
     "representative": "권육상(대표이사)", "law_firm": "법무법인(유한) 율촌(담당변호사 이동건)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "디엘이앤씨 주식회사(대림산업 소송수계)", "party_role": "피고_시공사1",
     "representative": "마창민(대표이사)", "law_firm": "법무법인(유한) 한별(담당변호사 성학녕,한상민)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "디엘건설 주식회사(구 삼호→대림건설)", "party_role": "피고_시공사2",
     "representative": "곽수윤(대표이사)", "law_firm": "법무법인(유한) 한별(담당변호사 성학녕,한상민)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 한별(담당변호사 성학녕,한상민)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "관리형토지신탁_면책적승계", "work_type_major": "법리",
     "work_type_detail": "코리아신탁(수탁자/분양자)→신탁계약 종료(2020.2.10)→디오션시티투(위탁자)에 면책적 포괄승계",
     "location_category": "법리", "location_sub": "분양자 지위",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "바탕만들기_비용_누락_증액", "work_type_major": "건축/구조",
     "work_type_detail": "[공용후1,3,8~13,29,36,82][전유후57,58,61] 바탕만들기 비용 누락→감정보완 후 증액 인정",
     "location_category": "공용/전유", "location_sub": "균열보수",
     "warranty_year": "2~10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_100%기준", "work_type_major": "건축/타일",
     "work_type_detail": "[전유전18] 100%=떠붙임 공법→빈틈없이 눌러붙임. 80% 대한건축학회=최소기준→하자보수비에 불적용",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용후13] 0.3mm 미만도 충전식 보수. Cold Joint→표면처리→재발생. 2016 건설감정실무 기준",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "대피공간_도어체크_미시공", "work_type_major": "건축/방화",
     "work_type_detail": "[전유전25] 설계도면 미지시+2018.1.23 이전 사업승인→도어체크 미시공=하자 아님",
     "location_category": "전유부분", "location_sub": "대피공간",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "대피공간_면적_중심선치수", "work_type_major": "건축/설계",
     "work_type_detail": "[전유전24] 건축법 시행령§119①③→중심선치수 원칙. 안목치수=설계원칙이나 하자판단 기준은 아님. 법제처 해석=§119①③나목 미적용 취지",
     "location_category": "전유부분", "location_sub": "대피공간",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "욕실거울_변색_책임제한반영", "work_type_major": "건축/마감",
     "work_type_detail": "[전유후18] 욕실 수납장 거울 변색→시공하자+관리잘못 구분 곤란→하자 인정(철거재시공) but 책임제한 반영",
     "location_category": "전유부분", "location_sub": "욕실",
     "warranty_year": "2년차", "judgment_result": "PARTIAL"},
    {"defect_id": "2~6차_2년차_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "2~7차 채권양도세대: 통지도달 2020.11.17~2023.4.18. 사용검사 2018.11.16+2년=2020.11.16→2차이후 2년차 제척기간 도과. 공용부분 2년차 하자보수비 안분공제",
     "location_category": "법리", "location_sub": "제척기간",
     "warranty_year": "2년차", "judgment_result": "PARTIAL"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 486268573, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1296716195, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 810447622, "judgment_amount": None, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 648358098, "judgment_amount": None, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "디오션시티투(분양자)+디엘이앤씨+디엘건설(시공사, 공동)", "area_type": "채권양도841세대(98.47%)",
     "final_liability_amount": 2767566021,
     "notes": "공용1,742M+전유1,513M=3,255M×85%=2,767,566,021원. 7차 분할. 1,200M@2020.12.16+1,553M@2023.2.8+13.9M@2023.8.25. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 877869382,
     "notes": "공동824M(디오션시티투+DL과)+단독52M. 합계877M. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "extraction_confidence": "high",
    "extraction_notes": "70페이지 전체 추출. 관리형 토지신탁(코리아신탁→디오션시티투 승계). 대림산업→DL이앤씨 인적분할, 삼호→대림건설→DL건설 상호변경. 보조참가인: 우드피아(도배),현대엘리베이터(승강기),대림통상(욕실). 주요 판시: (1)바탕만들기 비용 누락→증액, (2)타일 뒤채움100%, (3)층간균열 충전식, (4)대피공간 도어체크=2018.1.23 이전→미하자, (5)대피공간 면적=중심선치수, (6)욕실거울 변색→책임제한 반영, (7)2~7차 2년차 제척기간 도과(공용안분공제), (8)책임제한85%"
  }
}
path = os.path.join(BASE, "P079_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P079 saved -> {path}")
