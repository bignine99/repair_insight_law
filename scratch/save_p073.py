import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P073", "case_no": "2020가합561686", "case_name": "하자보수보증금 등",
    "project_name": "수성롯데캐슬더퍼스트", "location": "대구 수성구 수성로69길 65(수성동1가)",
    "total_units": 979, "total_buildings": 15, "use_approval_date": "2015-08-28",
    "lawsuit_date": "2020-07-30", "judgment_date": "2022-10-12",
    "court_name": "서울중앙지방법원", "court_division": "제36민사부"
  },
  "parties": [
    {"party_name": "수성롯데캐슬더퍼스트 입주자대표회의", "party_role": "원고",
     "representative": "최억(대표자)", "law_firm": "법무법인 인터로(담당변호사 신현호)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9657},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_시공사(채권자대위)",
     "representative": "하석주(대표이사)", "law_firm": "법무법인(유한) 정률(담당변호사 강형석,송종호)",
     "construction_scope": "시공사. 구 집합건물법(2012.12.18 개정 전) 적용→§9③ 직접청구 불가→채권자대위(재건축조합=무자력/해산). 피대위채권 3,760M×70%→피보전채권 3,630M. 초과 536M 소각하",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인(유한) 정률(담당변호사 강형석,송종호)",
     "construction_scope": "하자보수보증(1~10년). 보증채권자: 수성구청장→원고. 책임제한70%",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "수성1가 주택재건축정비사업조합", "party_role": "사업주체(분양자, 해산)",
     "representative": None, "law_firm": None,
     "construction_scope": "사업주체. 2019.9.27 해산→무자력→채권자대위 피보전채권 성립. 구 집합건물법§9①+민법§667②",
     "liability_ratio": 0.70, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "채권자대위_구조", "work_type_major": "법리",
     "work_type_detail": "구 집합건물법(2013.6.19 시행 전 분양)→§9③ 직접청구 불가→채권자대위: 조합 해산(2019.9)→무자력→피보전채권 성립. 피보전채권3,630M<피대위채권3,760M→초과536M 소각하",
     "location_category": "법리", "location_sub": "채권자대위",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "구법 적용→채권자대위 구조", "secondary_causes": ["조합 해산→무자력","피보전<피대위→초과 소각하"]}},
    {"defect_id": "액체방수_두께_노무비", "work_type_major": "방수",
     "work_type_detail": "준공도면 두께 미지시. 1999/2006 삭제=현실적 이유(성능 무관 아님). 누수 실제 발생. 노무비: 시공물량 증가→작업시간 증가→노무비 포함 적정",
     "location_category": "공용/전유", "location_sub": "방수",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "두께 부족→누수 가능성→하자 인정", "secondary_causes": ["노무비 포함 적정"]}},
    {"defect_id": "타일_접착력_부족", "work_type_major": "건축/타일",
     "work_type_detail": "바닥타일 부착강도 적용(표준시방서 미구분). 평균22.7N/cm²<기준39.2N/cm². 시일경과 강도감소 과학적 근거 없음. 6년 경과→책임제한 반영",
     "location_category": "공용부분", "location_sub": "타일",
     "defect_type": "변경시공", "warranty_year": "사용검사 전", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "부착강도 기준 대폭 미달(22.7<39.2)", "secondary_causes": ["6년 경과→책임제한 반영"]}},
    {"defect_id": "방화문_내화성능_불량", "work_type_major": "소방/안전",
     "work_type_detail": "4개 시험체 전부 부적격. 방화문=견고한 재질→통상 사용으로 성능 급감 불가→사용검사 전 하자. 세트별(미는면+당기는면) 판정. KS F 2268-1 양면시험 원칙",
     "location_category": "공용/전유", "location_sub": "방화문",
     "defect_type": "변경시공", "warranty_year": "사용검사 전", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "전수 부적격→사용검사 전 하자", "secondary_causes": ["세트별 판정","짝별→책임제한 반영"]}},
    {"defect_id": "긴급보수비_일부인정", "work_type_major": "기타",
     "work_type_detail": "총10,751,510원 중 옥상바닥 방수불량4,763,000원+감압밸브 누수1,657,700원=6,420,700원만 인정. 나머지: 감정인 실질판단 미이행→증거 부족→제외",
     "location_category": "공용부분", "location_sub": "옥상/설비",
     "defect_type": "기타", "warranty_year": "긴급보수", "judgment_result": "PARTIAL",
     "cause_profile": {"primary_cause": "누수 긴급보수 2항목만 인정", "secondary_causes": ["나머지 증거 부족→제외"]}},
    {"defect_id": "조경수_감액", "work_type_major": "조경",
     "work_type_detail": "[공용1-89] 296,725,421원→추가식재비 78,974,436원 공제→217,750,985원 인정. 고사=부실시공(생육지장 없으면 고사 불발생). 교체식재 확인서=하자보수 완료 확인≠권리포기",
     "location_category": "공용부분", "location_sub": "조경",
     "defect_type": "부실시공", "warranty_year": "3년차", "judgment_result": "PARTIAL",
     "cause_profile": {"primary_cause": "고사=시공상 하자+추가식재비 공제", "secondary_causes": ["관리상 잘못→책임제한 반영"]}},
    {"defect_id": "부가가치세_미공제", "work_type_major": "법리",
     "work_type_detail": "재건축조합 해산(2019.9)→명의로 도급계약 체결 불가→부가세 공제/환급 사실상 불가능→귀책 없음→손배액에서 미공제(2021다210195)",
     "location_category": "법리", "location_sub": "부가가치세",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "조합 해산→부가세 환급 불가→미공제", "secondary_causes": ["2021다210195"]}},
    {"defect_id": "지상기기_이설_제외", "work_type_major": "전기",
     "work_type_detail": "준공인가조건(한전 분전함 이설)→재건축조합 의무→시공사 공사범위 아님→하자 아님",
     "location_category": "부대시설", "location_sub": "전기설비",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "시공사 공사범위 외→하자 부정", "secondary_causes": []}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 560993739, "coverage_period": "2015.8.17~2016.8.16", "judgment_amount": 128574205, "status": "70%적용"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1402484344, "coverage_period": "2015.8.17~2017.8.16", "judgment_amount": 219855244, "status": "70%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1221987475, "coverage_period": "2015.8.17~2018.8.16", "judgment_amount": 8214633, "status": "70%적용(긴급보수비 포함)"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 841490606, "coverage_period": "2015.8.17~2019.8.16", "judgment_amount": 181792401, "status": "70%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 841490606, "coverage_period": "2015.8.17~2020.8.16", "judgment_amount": 40911367, "status": "70%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 841490606, "coverage_period": "2015.8.17~2025.8.16", "judgment_amount": 655080273, "status": "70%적용(보증금 초과→보증금 한도)"}
  ],
  "liability_aggregation": [
    {"responsible_party": "롯데건설(시공사, 채권자대위)", "area_type": "채권양도945세대(96.57%)",
     "warranty_year": "전체", "repair_cost_subtotal": 5371828514,
     "repair_cost_adjusted": 5186860130, "joint_liability_amount": None,
     "final_liability_amount": 3630802091,
     "notes": "피대위채권: 공용3,211M+긴급6.4M+전유2,153M=5,371M×70%=3,760M. 피보전채권: 공용3,107M(96.57%)+전유2,079M=5,186M×70%=3,630M. 초과536M 소각하. 2,500M@2020.7.30+1,130M@2022.1.12. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자(1~10년)",
     "warranty_year": "1~10년차", "repair_cost_subtotal": None,
     "repair_cost_adjusted": None, "joint_liability_amount": 1194672180,
     "final_liability_amount": 1234428123,
     "notes": "공동1,194M(롯데건설과)+단독39M. 합계1,234M. 상법 연6%→판결선고일 후 연12%. 보증총액5,709M"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~4(공용/전유/방화문 하자목록별 집계표, 전유세대별 하자보수비) - 32페이지",
    "extraction_confidence": "medium",
    "extraction_notes": "58페이지 전체 추출(OCR 노이즈 다수). 재건축정비사업조합 사례(대구 수성). 구 집합건물법 적용→채권자대위 구조. 주요 판시: (1)구법→§9③ 직접청구 불가→채권자대위, (2)조합 해산→무자력→피보전채권 성립, (3)피보전<피대위→초과 소각하, (4)방화문 전수 부적격=사용검사 전 하자(세트별), (5)타일 부착강도 바닥 적용+시일경과 감소 근거 없음, (6)조경수 추가식재비 공제, (7)부가세 미공제(조합 해산), (8)책임제한70%"
  }
}
path = os.path.join(BASE, "P073_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P073 saved -> {path}")
