import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P072", "case_no": "2020가합548409", "case_name": "하자보수금 등",
    "project_name": "제천강저롯데캐슬프리미어", "location": "제천시 청풍호로10길 53(강제동)",
    "total_units": 863, "total_buildings": 12, "use_approval_date": "2017-08-29",
    "lawsuit_date": "2019-08-28", "judgment_date": "2023-10-20",
    "court_name": "서울중앙지방법원", "court_division": "제27민사부"
  },
  "parties": [
    {"party_name": "제천강저롯데캐슬프리미어 입주자대표회의", "party_role": "원고",
     "representative": "유광균(회장)", "law_firm": "법무법인 아크로(담당변호사 송준엽)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9008},
    {"party_name": "세명건설 주식회사", "party_role": "피고_분양자(신탁사 지위 승계)",
     "representative": "이정희(대표이사)", "law_firm": "법무법인(유한) 동헌(담당변호사 이재호)",
     "construction_scope": "위탁자→신탁종료 후 하나자산신탁 분양자 지위 면책적 승계. 집합건물법§9①+민법§667. 사용검사 후 매매세대도 분양자로서 담보책임(§9④). 무자력 아님→롯데건설 직접청구 불가",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_시공사(청구기각)",
     "representative": "하석주(대표이사)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "construction_scope": "시공사. §9③ 직접청구: 세명건설 무자력 아님→기각. 채권자대위: 무자력 미증명→소각하. 공동주택관리법§37②: 내력구조부 중대하자 미증명→기각",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "엔지니어링공제조합", "party_role": "피고_보증",
     "representative": "김수보(이사장)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "construction_scope": "하자보수보증(2~10년). 보증채권자: 제천시청→원고. 책임제한80%",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "착공도면_준공도면_기준", "work_type_major": "법리",
     "work_type_detail": "[공용1,2,4,6] 착공도면 대비 하향변경→준공도면 기준 판단(2012다18762). 적법한 설계변경+경미변경신고→하자 아님",
     "location_category": "법리", "location_sub": "하자판정기준",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "준공도면 기준 적법 시공", "secondary_causes": ["2012다18762"], "liability_limit_applied": False}},
    {"defect_id": "상가_소송신탁_무효", "work_type_major": "법리",
     "work_type_detail": "상가 4세대 채권양도: 입대의=아파트 구분소유자 단체→상가 관리권한 없음→소송신탁(신탁법§6)→무효→소각하",
     "location_category": "법리", "location_sub": "당사자적격",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "소송신탁 무효→소각하", "secondary_causes": ["신탁법§6"], "liability_limit_applied": False}},
    {"defect_id": "부제소합의_무효", "work_type_major": "법리",
     "work_type_detail": "입주예정자대표회의 민원합의(2017.8.25)→사용검사 전 체결→하자 인지 불가→시공성 개선 목록 한정→부제소합의 부정. §9④ 매수인 불리한 특약 무효",
     "location_category": "법리", "location_sub": "부제소합의",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "하자 미인지 상태 합의→부제소합의 부정", "secondary_causes": ["2017다217151","§9④"], "liability_limit_applied": False}},
    {"defect_id": "방화문_성능불량", "work_type_major": "소방/안전",
     "work_type_detail": "피난계단실 방화문 1SET 불합격. 시험성적서 유효기간(2년)=성능유지기간 아님. 세트별 불합격률 적용(미는면+당기는면=1세트). 사용검사 전 하자",
     "location_category": "공용/전유", "location_sub": "방화문",
     "defect_type": "변경시공", "warranty_year": "사용검사 전", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "방화문 세트별 성능시험 불합격=사용검사 전 하자", "secondary_causes": ["KS F 2268-1","세트별 불합격률"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "타일_부착강도_부족", "work_type_major": "건축/타일",
     "work_type_detail": "[공용130,전유65] 바닥+벽체 타일. 불합격률60~100%. 표준시방서 기준 바닥타일 적용. 시험개소 부족(원고 제시)→책임제한 반영",
     "location_category": "공용/전유", "location_sub": "타일",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "부착강도 기준 미달(60~100% 불합격)", "secondary_causes": ["시험개소 부족→책임제한 반영"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "액체방수_두께부족_시방서우선", "work_type_major": "방수",
     "work_type_detail": "[전유63] 공사시방서 10mm 기준→표준시방서 4mm보다 우선(설계도서 작성기준§9). 노무비 포함 적정",
     "location_category": "전유부분", "location_sub": "욕실/발코니",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "공사시방서 10mm>표준시방서 4mm", "secondary_causes": ["설계도서 해석 우선순위"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "롯데건설_청구_전부기각", "work_type_major": "법리",
     "work_type_detail": "시공사 직접책임: 세명건설 무자력 아님(순자산86억)→§9③ 기각. 채권자대위: 무자력 미증명→소각하. 공동주택관리법§37②: 내력구조부 중대하자 미증명→기각",
     "location_category": "법리", "location_sub": "시공사 면책",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "분양자 무자력 아님→시공사 직접청구 불가", "secondary_causes": ["순자산86억","채권자대위 소각하"], "liability_limit_applied": False}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "엔지니어링공제조합", "bond_amount": 629540628, "coverage_period": "2017.8.30~2019.8.29", "judgment_amount": 181910271, "status": "80%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "엔지니어링공제조합", "bond_amount": 1678775008, "coverage_period": "2017.8.30~2020.8.29", "judgment_amount": 211391710, "status": "80%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "엔지니어링공제조합", "bond_amount": 1049234380, "coverage_period": "2017.8.30~2022.8.29", "judgment_amount": 486535750, "status": "80%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "엔지니어링공제조합", "bond_amount": 839387504, "coverage_period": "2017.8.30~2027.8.29", "judgment_amount": 584670940, "status": "80%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "세명건설(분양자 지위 승계)", "area_type": "채권양도776세대(90.08%)",
     "warranty_year": "전체", "repair_cost_subtotal": 3567409563,
     "repair_cost_adjusted": 3219478237, "joint_liability_amount": None,
     "final_liability_amount": 2575582589,
     "notes": "공용2,590M+전유971M+안전5.8M=3,567M. 양도비율90.08%→3,219M×80%=2,575,582,589원. 2,000M@2019.8.28+575M@2022.4.15. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "엔지니어링공제조합(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "warranty_year": "2~10년차", "repair_cost_subtotal": None,
     "repair_cost_adjusted": None, "joint_liability_amount": 1323638801,
     "final_liability_amount": 1464508672,
     "notes": "공동1,323M(세명건설과)+단독140M. 합계1,464M. 상법 연6%→판결선고일 후 연12%"},
    {"responsible_party": "롯데건설(시공사)", "area_type": "전부",
     "warranty_year": "전체", "repair_cost_subtotal": None,
     "repair_cost_adjusted": None, "joint_liability_amount": None,
     "final_liability_amount": 0,
     "notes": "§9③ 기각(분양자 무자력 아님)+채권자대위 소각하+공동주택관리법§37② 기각. 원고 청구 전부 기각"}
  ],
  "metadata": {
    "total_defect_items_found": 7, "has_appendix_table": True,
    "appendix_pages": "별지 목록1~3(공용/전유 하자목록별 보수비, 채권양도세대 전유부분) - 25페이지",
    "extraction_confidence": "high",
    "extraction_notes": "105페이지 전체 추출. 분양형 토지신탁(하나자산신탁→세명건설 승계) 사례. 롯데건설=시공사 전부 기각(분양자 무자력 아님). 주요 판시: (1)착공→준공 설계변경=적법→하자 아님, (2)부제소합의 무효(하자 미인지), (3)상가 소송신탁 무효, (4)방화문 세트별 불합격률, (5)타일 부착강도 바닥 적용, (6)공사시방서>표준시방서 우선, (7)부가가치세 공제 불가(입대의=최종소비자), (8)사용검사 후 매매세대도 §9 담보책임, (9)책임제한: 세명건설80%+공제조합80%"
  }
}
path = os.path.join(BASE, "P072_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P072 saved -> {path}")
