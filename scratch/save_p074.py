import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P074", "case_no": "2020가합562788", "case_name": "하자보수금 등 청구의 소",
    "project_name": "충주시티자이", "location": "충주시 중앙탑면 원앙4길 51(용전리)",
    "total_units": 1596, "total_buildings": 20, "use_approval_date": "2017-11-29",
    "lawsuit_date": "2020-07-09", "judgment_date": "2023-10-26",
    "court_name": "서울중앙지방법원", "court_division": "제28민사부"
  },
  "parties": [
    {"party_name": "충주시티자이아파트 입주자대표회의", "party_role": "원고",
     "representative": "정성용(회장)", "law_firm": "법무법인 박앤정(담당변호사 채양석)",
     "liability_ratio": None, "area_assignment_ratio": 0.914623},
    {"party_name": "주식회사 엔디에스개발", "party_role": "피고_시행사1",
     "representative": "정철수(대표이사)", "law_firm": None,
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "씨와이개발 주식회사", "party_role": "피고_시행사2",
     "representative": "류민우(대표이사)", "law_firm": None,
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "지에스건설 주식회사", "party_role": "피고_시공사(§9③)",
     "representative": "허창수,임병용(공동대표)", "law_firm": "법무법인(유한) 현(담당변호사 김민영,이기영)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 현(담당변호사 김민영,이기영)",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "준공내역서_설계도서", "work_type_major": "법리",
     "work_type_detail": "준공내역서=수량산출서 동일→설계도서 포함→하자판정 기준(준공도면 보충). [공용138~143] 인정, [공용144 그래픽도장] 도안 불명→하자 제외",
     "location_category": "법리", "location_sub": "하자판정기준",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경수_추가식재_공제", "work_type_major": "조경",
     "work_type_detail": "[공용37] 고사51주+미식재223주=309M→추가식재515주 482M(초과)→전액 공제→하자 제외",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "3년차", "judgment_result": "REJECTED"},
    {"defect_id": "지붕층_도장_미시공_제외", "work_type_major": "건축/도장",
     "work_type_detail": "[공용75] 옥상 장식구조물 상부: 이용자 시야 밖→쇠흙손 마감 적정(설계자 의견)→하자 아님",
     "location_category": "공용부분", "location_sub": "옥상",
     "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "욕실_시멘트몰탈_중복", "work_type_major": "건축/타일",
     "work_type_detail": "[전유28] 961M→단열성능기준표 20mm=떠붙임몰탈(설계자 확인)→[전유32]와 중복→제외",
     "location_category": "전유부분", "location_sub": "욕실",
     "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "액체방수_5mm기준", "work_type_major": "방수",
     "work_type_detail": "[전유31] 6mm→5mm(제조사 특기시방서 기준). 82,734,840원으로 감액",
     "location_category": "전유부분", "location_sub": "욕실",
     "warranty_year": "변경시공", "judgment_result": "PARTIAL"},
    {"defect_id": "도막방수_KS기준", "work_type_major": "방수",
     "work_type_detail": "[전유34,35] KS F 4932 1.2mm 기준 적용→감액. 욕실+발코니 각각 조정",
     "location_category": "전유부분", "location_sub": "욕실/발코니",
     "warranty_year": "변경시공", "judgment_result": "PARTIAL"},
    {"defect_id": "담보신탁_채권양도_적법", "work_type_major": "법리",
     "work_type_detail": "정기산업(위탁자) 197세대: 담보신탁→대외적 소유권 이전과 별개로 보전관리 권한 행사 가능. 채권양도=보전관리+가치상승 행위→적법",
     "location_category": "법리", "location_sub": "채권양도",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "선보수_일부인정", "work_type_major": "기타",
     "work_type_detail": "[공용32] 소방점검 3,850,000원 인정. [공용54] 긴급하자→2년 담보기간 이후 발생→제외",
     "location_category": "공용부분", "location_sub": "선보수",
     "warranty_year": "2년차", "judgment_result": "PARTIAL"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 999422965, "judgment_amount": 328745672, "status": "80%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 2665127907, "judgment_amount": 130924928, "status": "80%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1665704942, "judgment_amount": 854937032, "status": "80%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1332563953, "judgment_amount": 290544432, "status": "80%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "시행사(엔디에스+씨와이)+GS건설(공동)", "area_type": "채권양도1455세대(91.46%)",
     "final_liability_amount": 2684942637,
     "notes": "공용2,306M+전유1,342M=3,649M. 양도비율별 산정→3,356M×80%=2,684,942,637원. 5차 분할 지연손해금"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 1605152064,
     "notes": "공동1,483M(시행사+GS건설과)+단독121M. 합계1,605M"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "extraction_confidence": "high",
    "extraction_notes": "50페이지 전체 추출. 관리형 토지신탁(우리자산신탁) 사례. 1,596세대 대규모. 주요 판시: (1)준공내역서=설계도서 포함(준공도면 보충), (2)담보신탁 위탁자 채권양도 적법, (3)조경수 추가식재비 공제(초과→전액제외), (4)지붕층 구조물 상부=시야 밖→하자 아님, (5)욕실 시멘트몰탈=떠붙임몰탈 중복→제외, (6)액체방수 제조사 시방서 5mm, (7)도막방수 KS기준 적용, (8)선보수 긴급항목 2년 초과→제외, (9)책임제한80%"
  }
}
path = os.path.join(BASE, "P074_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P074 saved -> {path}")
