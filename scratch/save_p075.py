import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P075", "case_no": "2020가합568274", "case_name": "손해배상(기)",
    "project_name": "배방역효성해링턴플레이스", "location": "아산시 배방읍 모산로 67",
    "total_units": 557, "total_buildings": 6, "use_approval_date": "2018-08-03",
    "lawsuit_date": "2020-07-14", "judgment_date": "2023-07-19",
    "court_name": "서울중앙지방법원", "court_division": "제23민사부"
  },
  "parties": [
    {"party_name": "배방역효성해링턴플레이스입주자대표회의", "party_role": "원고",
     "representative": "최동균", "law_firm": "법무법인(유한) 영진(담당변호사 유경재)",
     "liability_ratio": None, "area_assignment_ratio": 0.9901},
    {"party_name": "효성중공업 주식회사", "party_role": "피고_시공사(§9③)",
     "representative": "김동우,요코타타케시(공동대표)", "law_firm": "법무법인(유한) 율촌(담당변호사 이승용,주동진)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주식회사 운정건설", "party_role": "피고_분양자(신탁지위 승계, 무자력)",
     "representative": "이상욱(대표이사)", "law_firm": None,
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "최영묵(이사장)", "law_firm": "법무법인(유한) 율촌(담당변호사 이승용,주동진)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "대림통상 주식회사", "party_role": "보조참가인(하도급사)",
     "representative": "손병국(대표이사)", "law_firm": None,
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "서면합의_총회결의", "work_type_major": "법리",
     "work_type_detail": "비법인사단 총유→총회결의 필요 but 채권양도양수계약서=서면합의→§41 결의 의제. 551세대(98.92%/99.01%)→적법. 별도 총회 불요",
     "location_category": "법리", "location_sub": "소제기적격",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_현장시방서_우선", "work_type_major": "방수",
     "work_type_detail": "8항목 653M. 현장시방서 벽6mm+바닥10mm>표준시방서4mm. 현장시방서 총칙: '본 시방서 우선→표준시방서는 보충'. 설계자 착오 주장 배척. 노무비 포함 적정",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식보수", "work_type_major": "건축/구조",
     "work_type_detail": "[공용161] 557M→467M(감정보완). 0.3mm 미만도 충전식(표면처리 부적정). 콘크리트 일체화 미실시=시공상 하자. 수량오류26%→책임제한 반영",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "준공내역서_하자기준", "work_type_major": "법리",
     "work_type_detail": "13항목 352M. 시설물안전법§7→FMS 등록 의무→설계도서(준공도면 보충). 총액계약이라도 준공내역서=하자판정 기준",
     "location_category": "법리", "location_sub": "하자판정기준",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "퇴직공제부금_포함", "work_type_major": "법리",
     "work_type_detail": "하자보수공사=의무가입대상 아님 but 퇴직공제부금=적정 공사비용. 제도 취지(건설근로자 복지)+임의가입 인정→포함 적정",
     "location_category": "법리", "location_sub": "하자보수비 산정",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "고소부위_보통인부_할증", "work_type_major": "법리",
     "work_type_detail": "보통인부도 고소부위 위험할증률(51.63%) 적용. 기능공+보통인부=팀작업→작업능률 저하 수반. 위험 노출 구분 불명확",
     "location_category": "법리", "location_sub": "노무비 산정",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "분양자_무자력→시공사책임", "work_type_major": "법리",
     "work_type_detail": "운정건설: 재무제표 순자산 결손금>자본금(장기 자본잠식)+법인세0원→무자력. §9③→효성중공업 직접책임 인정",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "10년차_보증_중첩적용", "work_type_major": "법리",
     "work_type_detail": "10년차 공용618M→5년차 보증대상(철근콘크리트,지붕) 중첩. 보증기간+보증대상 중복배제 특약 없음→2,3,5년차 잔여한도 활용→전액 보증",
     "location_category": "법리", "location_sub": "보증 중첩",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_부착강도_부족", "work_type_major": "건축/타일",
     "work_type_detail": "[전유26] 190M. 기간경과 자연감소 주장 배척: 5mm 이상 시험체 두께 요구→실제 측정치 부착강도 기준 미달→시공상 하자. 시험개소 부족→책임제한 반영",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 190397258, "judgment_amount": 164037283, "status": "80%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 507726021, "judgment_amount": 178750148, "status": "80%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 317328863, "judgment_amount": None, "status": "80%적용+10년차 중첩"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 253863011, "judgment_amount": None, "status": "80%적용(보증금 초과→중첩적용)"}
  ],
  "liability_aggregation": [
    {"responsible_party": "운정건설(분양자)+효성중공업(시공사, 공동)", "area_type": "채권양도551세대(99.01%)",
     "final_liability_amount": 2551726795,
     "notes": "공용1,735M(99.01%)+전유1,453M=3,189M×80%=2,551,726,795원. 1,200M@2020.8.12+1,351M@2023.1.12. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "건설공제조합(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 885419206,
     "notes": "공동878M(운정+효성과)+단독6.9M. 합계885M. 10년차 보증초과분→5,3,2년차 잔여한도 중첩적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 9, "has_appendix_table": True,
    "extraction_confidence": "high",
    "extraction_notes": "70페이지 전체 추출. 관리형 토지신탁(하나자산신탁→운정건설 승계) 사례. 주요 판시: (1)서면합의=총회결의 의제(§41), (2)현장시방서>표준시방서 우선, (3)층간균열 충전식 적정(0.3mm 미만도), (4)준공내역서=FMS등록 의무서류=설계도서, (5)퇴직공제부금 포함 적정, (6)고소부위 보통인부 할증 적정, (7)분양자 무자력→시공사§9③ 직접책임, (8)10년차 보증 중첩적용(대법원 2008다27356), (9)책임제한80%. 보조참가인: 대림통상(하도급사)"
  }
}
path = os.path.join(BASE, "P075_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P075 saved -> {path}")
