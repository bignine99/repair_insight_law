import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P080", "case_no": "2020가합605951", "case_name": "손해배상(기)",
    "project_name": "군산미장2차아이파크", "location": "군산시 미장안길 45(미장동)",
    "total_units": 540, "total_buildings": 7, "use_approval_date": "2017-06-02",
    "lawsuit_date": "2020-12-08", "judgment_date": "2023-06-23",
    "court_name": "서울중앙지방법원", "court_division": "제27민사부"
  },
  "parties": [
    {"party_name": "군산미장2차아이파크 입주자대표회의", "party_role": "원고",
     "representative": "이상호(회장)", "law_firm": "법무법인(유한) 영진(담당변호사 유경재,정민영)",
     "liability_ratio": None, "area_assignment_ratio": 0.9888},
    {"party_name": "주식회사 성원", "party_role": "피고_위탁자(분양자 지위 승계, 유자력)",
     "representative": "김인재(대표이사)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철,성학녕)",
     "liability_ratio": 0.78, "area_assignment_ratio": None},
    {"party_name": "에이치디씨현대산업개발 주식회사", "party_role": "피고_시공사(§9③ 불인정→청구기각)",
     "representative": "정익희,최익훈,김회언(공동대표)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철,성학녕)",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철,성학녕)",
     "liability_ratio": 0.78, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "준공내역서_보충기준", "work_type_major": "법리",
     "work_type_detail": "준공도면>준공내역서(설계도서 우선순위). but 준공도면 누락→준공내역서=보충적 하자기준. [공용6,64,151] 에폭시/석재뿜칠 두께부족 인정",
     "location_category": "법리", "location_sub": "준공도면/내역서",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "FMS준공도면_기준인정", "work_type_major": "법리",
     "work_type_detail": "한국시설안전관리공단 접수 FMS 준공도면(2017.5.10)=원고 관리 준공도면 누락부분 보충. [공용41~50] 옥상 경사지붕 하자 50.8M 인정",
     "location_category": "공용부분", "location_sub": "옥상",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_100%기준", "work_type_major": "건축/타일",
     "work_type_detail": "[전유25] 100%=표준시방서 기준. 80% 대한건축학회=최소기준→불적용. 뒤채움 부족시 들뜸/처짐/탈락. 노무비 포함",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "대피공간_면적_중심선치수", "work_type_major": "건축/설계",
     "work_type_detail": "[전유6] 건축법 시행령§119①③→중심선치수 원칙. 안목치수=설계원칙이나 하자판단 기준 아님. P079와 동일 판시",
     "location_category": "전유부분", "location_sub": "대피공간",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "시공사_직접책임_불인정", "work_type_major": "법리",
     "work_type_detail": "피고 성원: 순자산48.5억>손해배상. 성원에너지 비상장주식29.3억+단기대여금17.3억=유자력. §9③ 불인정→현대산업개발 청구기각",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "2년_3년차_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "사용검사 2017.6.2+3년=2020.6.2. 소장도달 2021.1.8→1~7차 전부 2,3년차 제척기간 도과. 공용160M+전유67M=228M 소멸",
     "location_category": "법리", "location_sub": "제척기간",
     "warranty_year": "2~3년차", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 345595826, "judgment_amount": 76354474, "status": "78%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 921588870, "judgment_amount": 103107220, "status": "78%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 575993044, "judgment_amount": 64587675, "status": "78%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 460794434, "judgment_amount": 271262338, "status": "78%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "성원(분양자, 단독)", "area_type": "채권양도534세대(98.88%)",
     "final_liability_amount": 1437028151,
     "notes": "공용940M+전유901M=1,842M×78%=1,437,028,151원. 시공사(HDC현산) 직접책임 불인정(분양자 유자력). 7차 분할. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 515311707,
     "notes": "공동509M(성원과)+단독6.2M. 합계515M. 78%적용. 상법 연6%→판결선고일 후 연12%. 보증채권자=군산시→입대의 변경. 보증금≠채권양도비율 구속 아님"}
  ],
  "metadata": {
    "total_defect_items_found": 6, "has_appendix_table": True,
    "extraction_confidence": "high",
    "extraction_notes": "94페이지 전체 추출. 관리형 토지신탁(하나자산신탁→성원 승계). 시공사=HDC현대산업개발 but 분양자(성원) 유자력→§9③ 불인정→시공사 청구 기각(특수 사례). 주요 판시: (1)준공내역서=보충적 하자기준, (2)FMS 준공도면=보충적 기준, (3)타일100%, (4)대피공간 중심선치수, (5)성원 유자력→시공사 직접책임 불인정, (6)2/3년차 전부 제척기간 도과, (7)책임제한78%(85%가 아닌 특수 비율)"
  }
}
path = os.path.join(BASE, "P080_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P080 saved -> {path}")
