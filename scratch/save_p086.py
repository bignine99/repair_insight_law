import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P086", "case_no": "2021가합408240", "case_name": "하자보수에 갈음하는 손해배상금",
    "project_name": "미사강변 동일하이빌아파트", "location": "하남시 미사강변서로 85(풍산동)",
    "total_units": 655, "total_buildings": 6, "use_approval_date": "2018-02-06",
    "lawsuit_date": "2021-08-17", "judgment_date": "2025-05-13",
    "court_name": "수원지방법원 성남지원", "court_division": "제1민사부"
  },
  "parties": [
    {"party_name": "미사강변 동일하이빌 입주자대표회의", "party_role": "원고",
     "representative": "김태군(회장)", "law_firm": "법무법인 더에이치황해(담당변호사 이나윤,강수민)",
     "liability_ratio": None, "area_assignment_ratio": 0.9699},
    {"party_name": "한국토지주택공사", "party_role": "피고_분양자(시행사, 단독)",
     "representative": "이한준(사장)", "law_firm": "법무법인(유한) 클라스한결(담당변호사 도종호)",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "외벽석재_꽂임촉_미시공_중대하자", "work_type_major": "건축/석재",
     "work_type_detail": "[공용65] 2013표준시방서=에폭시 사용금지+핀고정 지시. 감정인=중대하자 의견. 철거후 재시공비용(2안) 894M 인정→50%책임제한(=433M). T-bar 공법 대안 존재+탈락미발생=책임제한 근거",
     "location_category": "공용부분", "location_sub": "외벽석재",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED(50%제한)"},
    {"defect_id": "퇴직공제부금비_반영", "work_type_major": "법리",
     "work_type_detail": "건설산업기본법+건설근로자법→의무가입제도 취지. 하자보수비=객관적 공사비→퇴직공제부금비 포함. 입대위가 발주시 퇴직공제 가입업체 참여 구조적 제한 방지",
     "location_category": "법리", "location_sub": "공사비 구성",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1,전유1] 건설감정실무=충전식. 0.3mm 미만 포함. 갱폼 단차 시공 주장→증거 미제출. 저렴 자재 배척(동등성능 미증명)",
     "location_category": "공용/전유", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경수_고사_추가식재비_공제", "work_type_major": "조경",
     "work_type_detail": "[공용38] 하자 인정. BUT 추가식재비 75.4M>하자보수비 67.3M→공제 후 0원. 추가식재=미관향상/대체식재→조경하자보수 비용으로 인정",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "3년차", "judgment_result": "PARTIAL(공제→0)"},
    {"defect_id": "인공지반_방근시트_미시공_배제", "work_type_major": "조경",
     "work_type_detail": "[공용71] 조경기준§17=방수조치+뿌리침입방지(방근시트 의무 아님). 준공도면 지시 없음. 뿌리침투 미확인→하자 배제",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "홈게이트웨이_미시공_배제", "work_type_major": "전기/통신",
     "work_type_detail": "[전유48] 게이트웨이 제품(CGW-600A)=TTA시험 적합. 홈게이트웨이=네트워크접속장치(해킹방지 불요). 월패드 내장형→구 홈네트워크기술기준§25 충족",
     "location_category": "전유부분", "location_sub": "홈네트워크",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "선보수비_인정", "work_type_major": "건축/기타",
     "work_type_detail": "[공용50] 사용승인 5개월 후(2018.7)부터 매년 하자보수요청. 승강기/방수 등 긴급보수→피고 보수 미이행→원고 직접 시행. 하자담보기간내 발생+피고 보수요청 이력 존재→하자 인정",
     "location_category": "공용부분", "location_sub": "선보수",
     "warranty_year": "혼합", "judgment_result": "ACCEPTED"},
    {"defect_id": "마이너스옵션_세대_공제", "work_type_major": "법리",
     "work_type_detail": "15세대 마이너스옵션. 분양팜플렛=기본선택품목 명시(타일/가구/걸레받이/수전). 묵시적 합의(대법원2005다5812)→입주자 시공분 공제",
     "location_category": "전유부분", "location_sub": "마이너스옵션",
     "warranty_year": "전체", "judgment_result": "PARTIAL(공제)"}
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {"responsible_party": "한국토지주택공사(분양자, 단독)",
     "area_type": "채권양도635세대(96.99%)",
     "final_liability_amount": 2066554968,
     "notes": "이원 책임제한: 꽂임촉(공용65)=867M×50%=433M + 나머지(3,200M-867M)=2,332M×70%=1,632M = 합계2,066M. 보조참가인6인(씨엠테크/이화공영/동일토건/현대인더스트리/우드피아/우진도장건설). 시공사=보조참가인(§9③ 미적용). 민법 연5%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 8, "has_appendix_table": True,
    "appendix_pages": "별지1~3(14페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "58페이지(본문44+별지14) 추출. 수원성남지원. LH 단독피고+보조참가인6인. 주요 판시: (1)이원 책임제한(꽂임촉50%+나머지70%), (2)퇴직공제부금비 반영(최초 판시), (3)층간균열 충전식, (4)조경수 추가식재비 공제→0, (5)인공지반 방근시트 배제, (6)홈게이트웨이 TTA인증→배제, (7)선보수비 인정, (8)마이너스옵션 공제"
  }
}
path = os.path.join(BASE, "P086_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P086 saved -> {path}")
