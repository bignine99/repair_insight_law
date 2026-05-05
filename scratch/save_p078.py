import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P078", "case_no": "2020가합590677", "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "명촌효성해링턴플레이스(81블록)", "location": "울산 북구 명촌17길 23(명촌동)",
    "total_units": 78, "total_buildings": 2, "use_approval_date": "2018-03-29",
    "lawsuit_date": "2020-10-22", "judgment_date": "2023-08-23",
    "court_name": "서울중앙지방법원", "court_division": "제24민사부"
  },
  "parties": [
    {"party_name": "원고들(구분소유자 78세대 전원)", "party_role": "원고(직접소제기)",
     "representative": "변호사 이명재,이호영",
     "law_firm": "변호사 이명재,이호영",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "에코하우스 주식회사", "party_role": "피고_위탁자(분양자 지위 승계, 무자력)",
     "representative": "장윤준(사내이사)", "law_firm": "법무법인 웅지(담당변호사 안재열)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "효성중공업 주식회사", "party_role": "피고_시공사(§9③)",
     "representative": "김동우,요코타타케시(공동대표)", "law_firm": "법무법인 미래로(담당변호사 이민형,김경수,조근주)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-01-03] 0.3mm 미만도 충전식. Cold Joint→표면처리→재발생 가능. 방수키 시공→but 외기유입/결로/단열 미해결",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_6mm벽_10mm바닥", "work_type_major": "방수",
     "work_type_detail": "표준품셈 재료량 동일(1994→2013)→벽6mm/바닥10mm 기준 적정. 4mm=부착강도 기준에 불과. 1mm 논문=하자기준 아님. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_100%기준", "work_type_major": "건축/타일",
     "work_type_detail": "[공용11-03][전유11-04] 100%=표준시방서 기준. 80%=대한건축학회 최소기준→하자보수비 산정에 직접 적용 부적절. 노무비 포함 적정",
     "location_category": "공용/전유", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "퇴직공제부금_포함", "work_type_major": "법리",
     "work_type_detail": "하자보수공사=의무가입 미해당→적정 공사비용으로 포함. P077과 동일 판시",
     "location_category": "법리", "location_sub": "하자보수비 산정",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "보통인부_고소할증_47.25%", "work_type_major": "법리",
     "work_type_detail": "고소할증률47.25%. 보통인부+기능공=팀작업→작업능률 저하 수반",
     "location_category": "법리", "location_sub": "노무비 산정",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "원고_김동극_2년차_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "원고 김동극: 최고서 2020.10.5 발송→2020.10.6 도달. 사용승인 2018.3.29+2년=2020.3.29 경과→2년차 제척기간 도과. 공용2,478,254+전유1,346,267원으로 감액",
     "location_category": "법리", "location_sub": "제척기간",
     "warranty_year": "2년차", "judgment_result": "PARTIAL"},
    {"defect_id": "에코하우스_무자력", "work_type_major": "법리",
     "work_type_detail": "P077과 동일(완전자본잠식+법인세체납)→§9③ 효성중공업 직접책임",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "부가가치세_미공제", "work_type_major": "법리",
     "work_type_detail": "§9①③ 직접책임→에코하우스 환급 여부 무관+원고들 비사업자→미공제. P077과 동일",
     "location_category": "법리", "location_sub": "부가가치세",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {"responsible_party": "에코하우스(분양자)+효성중공업(시공사, 공동)", "area_type": "구분소유자78세대 전원(직접소제기)",
     "final_liability_amount": None,
     "notes": "공용206M+전유140M=346M. 원고별 별지2 인용금액표. 85% 적용. 보증사 없음(구분소유자 직접→보증공사 미소제기). @2021.4.24(소장)+@2022.9.22(변경). 민법 연5%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~5(17페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "31+17페이지(별지) 추출. 81블록(2개동 78세대) 개별소제기(입대의 아닌 구분소유자 전원). 관리형 토지신탁(우리자산신탁→에코하우스 승계). 보조참가인: 현대엘리베이터(승강기),이앤씨상봉(미장/타일). 주요 판시: (1)준공도면>준공내역서(PVC 벽체배수판=별도 방수공법→액체방수 미시공→하자 아님), (2)층간균열 충전식+방수키 무관, (3)액체방수 6/10mm 기준, (4)타일 뒤채움100%, (5)원고 김동극 2년차 제척기간 도과, (6)에코하우스 무자력→§9③, (7)부가세 미공제, (8)책임제한85%. P077 자매사건(동일 단지 다른 블록)"
  }
}
path = os.path.join(BASE, "P078_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P078 saved -> {path}")
