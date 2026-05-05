import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P077", "case_no": "2020가합588544", "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "명촌효성해링턴플레이스(82~85블록)", "location": "울산 북구 명촌18길 5(명촌동)",
    "total_units": 595, "total_buildings": 11, "use_approval_date": "2018-01-30",
    "lawsuit_date": "2020-10-15", "judgment_date": "2023-08-23",
    "court_name": "서울중앙지방법원", "court_division": "제24민사부"
  },
  "parties": [
    {"party_name": "강변효성해링턴 입주자대표회의", "party_role": "원고",
     "representative": "최충열(회장)", "law_firm": "변호사 이명재,이호영",
     "liability_ratio": None, "area_assignment_ratio": 0.993278},
    {"party_name": "에코하우스 주식회사", "party_role": "피고_위탁자(분양자 지위 승계, 무자력)",
     "representative": "장윤준(사내이사)", "law_firm": "법무법인 웅지(담당변호사 안재열)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 미래로(담당변호사 이민형,김경수,조근주)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "효성중공업 주식회사", "party_role": "피고_시공사(§9③)",
     "representative": "김동우,요코타타케시(공동대표)", "law_firm": "법무법인 미래로(담당변호사 이민형,김경수,조근주)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "관리형토지신탁_면책적승계", "work_type_major": "법리",
     "work_type_detail": "KB부동산신탁(수탁자/분양자)→신탁계약 종료(2022.8)→에코하우스(위탁자)에 면책적 포괄승계. 분양계약§20 특약",
     "location_category": "법리", "location_sub": "분양자 지위",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "에코하우스_무자력", "work_type_major": "법리",
     "work_type_detail": "2021.12.31 부채62,382M>자산38,406M. 자본금300M 완전자본잠식. 법인세 12,020M 체납. →무자력→§9③ 효성중공업 직접책임",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "퇴직공제부금_포함", "work_type_major": "법리",
     "work_type_detail": "하자보수공사=의무가입 미해당→but 퇴직공제부금=적정 공사비용. P075와 동일 판시",
     "location_category": "법리", "location_sub": "하자보수비 산정",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "보통인부_고소할증", "work_type_major": "법리",
     "work_type_detail": "고소할증률45.14% 일률적용. 보통인부=옥상 작업줄→위험노출+작업능률 저하 수반. P075와 동일 판시",
     "location_category": "법리", "location_sub": "노무비 산정",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-01-03] 외벽 층간균열. 0.3mm 미만도 충전식(Cold Joint→표면처리→재발생 높음). 2016 건설감정실무 기준",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "부가가치세_미공제", "work_type_major": "법리",
     "work_type_detail": "피고 효성중공업 주장: 에코하우스 부가세 환급 가능→공제. 법원: §9①③ 직접책임이므로 에코하우스 환급 여부와 무관+원고는 사업자 아님→미공제",
     "location_category": "법리", "location_sub": "부가가치세",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)_4블록합산", "issuer": "주택도시보증공사",
     "bond_amount": 283586607,
     "judgment_amount": None, "status": "85%적용(블록별 별도 산정)"},
    {"bond_type": "하자보수보증(3년)_4블록합산", "issuer": "주택도시보증공사",
     "bond_amount": 756230945,
     "judgment_amount": None, "status": "85%적용(블록별 별도 산정)"},
    {"bond_type": "하자보수보증(5년)_4블록합산", "issuer": "주택도시보증공사",
     "bond_amount": 472644342,
     "judgment_amount": None, "status": "85%적용(블록별 별도 산정)"},
    {"bond_type": "하자보수보증(10년)_4블록합산", "issuer": "주택도시보증공사",
     "bond_amount": 378115474,
     "judgment_amount": None, "status": "85%적용(10년차 보증금 초과 발생)"}
  ],
  "liability_aggregation": [
    {"responsible_party": "에코하우스(분양자)+효성중공업(시공사, 공동)", "area_type": "채권양도591세대(99.33%)",
     "final_liability_amount": 2092119905,
     "notes": "공용1,408M+전유1,053M=2,461M×85%=2,092,119,905원. 1,671M@2020.10.23+397.5M@2021.6.15+23.6M@2022.9.20. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2~10년, 4블록별)",
     "final_liability_amount": 886523654,
     "notes": "4블록 합계: 82블록212M+83블록303M+84블록104M+85블록265M=886M. 공동884M(에코+효성과)+단독2.4M. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 6, "has_appendix_table": True,
    "appendix_pages": "별지1~4(17페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "42+17페이지(별지) 추출. 4블록 복합단지(울산 명촌). 관리형 토지신탁(KB부동산신탁→에코하우스 승계). OCR 노이즈 다수(개인정보유출주의 워터마크). 보조참가인: 현대엘리베이터(승강기),이앤씨상봉(미장/타일). 주요 판시: (1)면책적 포괄승계(분양계약§20), (2)에코하우스 완전자본잠식→무자력→§9③, (3)퇴직공제부금 포함, (4)보통인부 고소할증, (5)층간균열 충전식, (6)부가세 미공제(직접책임+원고 비사업자), (7)책임제한85%. 블록별 보증금 별도산정"
  }
}
path = os.path.join(BASE, "P077_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P077 saved -> {path}")
