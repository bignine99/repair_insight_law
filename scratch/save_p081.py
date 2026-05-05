import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P081", "case_no": "2021가합1765", "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "전주신원리브웰아파트", "location": "전주시 완산구 용머리로 101(효자동1가)",
    "total_units": 326, "total_buildings": None, "use_approval_date": "2017-08-30",
    "lawsuit_date": "2021-01-01", "judgment_date": "2024-02-07",
    "court_name": "전주지방법원", "court_division": "제12민사부"
  },
  "parties": [
    {"party_name": "신원리브웰아파트입주자대표회의", "party_role": "원고",
     "representative": "이교남(회장)", "law_firm": "변호사 최연희",
     "liability_ratio": None, "area_assignment_ratio": 0.9815},
    {"party_name": "주식회사 신원건설", "party_role": "피고_시공사(분양자=조합→해산→시공사 직접책임)",
     "representative": "강범준(대표이사)", "law_firm": "법무법인(유한) 율촌(담당변호사 유병수)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 율촌(담당변호사 유병수)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-01~1-12] 0.3mm 미만도 충전식. 계단실/EV홀 벽체도 콘크리트 구조부→충전식 적용. 방수키 미확인→미시공 가능",
     "location_category": "공용부분", "location_sub": "외벽/내벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경수목_고사_제외", "work_type_major": "조경",
     "work_type_detail": "[공용8-09,10-10] 고사목→시공/자연/관리 원인 구분 불가+2020.9.21 교체완료 후 발생→하자담보책임 경과 후. 경관녹지=전주시 소유→공용부분 아님",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "2년차", "judgment_result": "REJECTED"},
    {"defect_id": "왕벚나무_소나무_대체식재", "work_type_major": "조경",
     "work_type_detail": "[공용10-10] 왕벚나무 10주 중 7주=소나무 대체. 기능/미관/비용 차이 없음→상당한 대체식재→하자 아님",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "액체방수_두께부족_인정", "work_type_major": "방수",
     "work_type_detail": "[공용11-07,11-08] 준공도면 미지시이나 공사시방서→액체방수 실시공. 1998시방서 벽6/바닥10mm. 2013시방서 4mm=부착강도기준에 불과→두께부족=하자",
     "location_category": "공용부분", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_80%기준", "work_type_major": "건축/타일",
     "work_type_detail": "[공용11-03,전유11-04] 100%→먼저 시공 타일 밀어냄→평활도 유지 불가. 건축기술지침 80%=적정→80% 기준 유지(다른 법원과 달리 원고 주장 배척)",
     "location_category": "공용/전유", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "PARTIAL"},
    {"defect_id": "4차_채권양도_2년3년차_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "1~3차: 2019.6.12~6.18 도달(2017.8.30+2년=2019.8.30 이내)→준수. 4차: 2021.4.21 도달→2/3년차 도과. 공용4.5M+전유21.8M=26.3M 소멸",
     "location_category": "법리", "location_sub": "제척기간",
     "warranty_year": "2~3년차", "judgment_result": "PARTIAL"},
    {"defect_id": "조합_해산→시공사_직접책임", "work_type_major": "법리",
     "work_type_detail": "우진태하주택재건축조합: 2020.7.10 해산결의, 2020.7.29 해산등기→§9③ 적용→신원건설 직접책임",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "부가가치세_미공제", "work_type_major": "법리",
     "work_type_detail": "원고/구분소유자=도급인 아님+부가세 공제/환급 지위 아님→미공제",
     "location_category": "법리", "location_sub": "부가가치세",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 148848300, "judgment_amount": 148848300, "status": "85%적용(보증금<책임제한액)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 396928800, "judgment_amount": 77191679, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 248080500, "judgment_amount": 30333145, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 198464400, "judgment_amount": 190642485, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "신원건설(시공사, 단독)", "area_type": "채권양도320세대(98.15%)",
     "final_liability_amount": 821614741,
     "notes": "공용452M+전유509M+산안비5.3M=966M×85%=821,614,741원. 조합 해산→§9③. @2021.5.1. 상법 연6%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 449460145,
     "notes": "공동432M(신원건설과)+단독16.8M. 합계449M. 85%적용. 2년차: 보증금<책임제한액→보증금한도. 보증사고요건: 하자발생 추인(간접사실 증명)"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~9(15페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "25+15페이지(별지) 추출. 재건축정비사업조합(우진태하). 전주지방법원(서울중앙지법 아닌 관할). 주요 판시: (1)층간균열 충전식(계단실/EV홀 포함), (2)고사목=담보책임 경과 후→제외, (3)왕벚나무→소나무 대체=적정, (4)액체방수 두께부족=하자, (5)타일 뒤채움 80%=적정(100% 배척→평활도 유지 불가), (6)4차 2/3년차 제척기간 도과, (7)조합 해산→§9③, (8)부가세 미공제, (9)보증사고: 간접사실 증명→추인, (10)책임제한85%"
  }
}
path = os.path.join(BASE, "P081_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P081 saved -> {path}")
