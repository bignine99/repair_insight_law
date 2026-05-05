import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P085", "case_no": "2021가합103803", "case_name": "하자보수에갈음하는 손해배상",
    "project_name": "사하뷰웰아파트(신평LH천년나무)", "location": "부산 사하구 신산북로43번길 59(신평동)",
    "total_units": 900, "total_buildings": 13, "use_approval_date": "2016-12-02",
    "lawsuit_date": "2021-11-29", "judgment_date": "2024-05-22",
    "court_name": "부산지방법원 서부지원", "court_division": "제1민사부"
  },
  "parties": [
    {"party_name": "사하뷰웰아파트 입주자대표회의", "party_role": "원고",
     "representative": "이기환(회장)", "law_firm": "법무법인 하늘누리(담당변호사 한동희)",
     "liability_ratio": None, "area_assignment_ratio": 0.96849},
    {"party_name": "한국토지주택공사", "party_role": "피고_분양자(시행사, 유자력)",
     "representative": "김현준(사장)", "law_firm": "법무법인(유한) 클라스한결(담당변호사 도종호)",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "동광건설 주식회사", "party_role": "피고_시공사(§9③ 불인정→LH 유자력+청구기각, 회생절차 2024.5.3)",
     "representative": "황철재(대표이사)", "law_firm": None,
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "건설공제조합", "party_role": "피고_보증(보증채권자=LH→원고 지위 미이전→청구기각)",
     "representative": "최영묵(이사장)", "law_firm": "변호사 신효진,이진호",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "타일_뒤채움_100%기준", "work_type_major": "건축/타일",
     "work_type_detail": "[전유1-1] 100%=표준시방서. 80% 건축기술지침=최소기준. 평균57.09%. 110동2102호 심한 훼손→표본 제외. 노무비 포함(배합/비빔 증가)",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_두께부족", "work_type_major": "방수",
     "work_type_detail": "[공용2-32,2-33] 바닥10mm/벽6mm. 성능기준이나 두께 무시 불가. 노무비 포함. 다만 PIT바닥 일부 오류 수정(111M→111.4M)",
     "location_category": "공용부분", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-6-1] 건설감정실무=충전식. 0.3mm 미만도 포함. 층간균열=cold joint→표면처리시 재균열 우려. 방수키 시공 미확인. 보통인부 고소할증 인정",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "무늬코트_상도_미시공", "work_type_major": "건축/도장",
     "work_type_detail": "[공용2-15] 물뿌림 테스트=일반적 확인방법. 상도 미시공→장기 오염방지/부착력/내구성 저하. 뿜칠 공법 일위대가 적용. 시공사 반입자료 반영→176M",
     "location_category": "공용부분", "location_sub": "도장",
     "warranty_year": "미시공", "judgment_result": "PARTIAL"},
    {"defect_id": "욕실천장내_벽타일여장_미시공", "work_type_major": "건축/타일",
     "work_type_detail": "[전유1-4] 사용승인도면 CAD상 천장틀 상부 벽타일 표기. LH건축표준상세도에도 여장붙임 표기→미시공 하자",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "대피공간_방화문_도어체크", "work_type_major": "건축/소방",
     "work_type_detail": "[전유1-6] 2018.1.23이후 의무설치이나 사용검사 전 규정에도 갑종방화문=항시 닫힌 구조 필요(구 피난방화기준§14②). 화재 안전상 도어체크 필수→미시공 하자",
     "location_category": "전유부분", "location_sub": "소방",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "시공사_직접책임_불인정", "work_type_major": "법리",
     "work_type_detail": "LH=유자력(원고 2024.3.26 무자력주장 철회)→§9③ 불인정→동광건설 청구기각. 동광건설 2024.5.3 회생절차개시(서울회생법원)",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "보증채권자_지위_미이전", "work_type_major": "법리",
     "work_type_detail": "보증채권자=LH(피고주택공사). 하자보수보증서 특약에 입대위 변경 규정 없음→원고 직접청구 부적법→건설공제조합 청구기각",
     "location_category": "법리", "location_sub": "보증",
     "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "제척기간_포괄적_권리행사", "work_type_major": "법리",
     "work_type_detail": "2018.8.21~30여차례 하자보수요청. 2018.11.12 종합현황 첨부→포괄적 권리행사 인정. 코콤 홈오토 485건 A/S(2017.1.2~). 2/3년차 제척기간 미도과",
     "location_category": "법리", "location_sub": "제척기간",
     "warranty_year": "2~3년차", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 729339300, "judgment_amount": None, "status": "보증채권자 지위 미이전→청구기각"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 823746964, "judgment_amount": None, "status": "보증채권자 지위 미이전→청구기각"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 499209900, "judgment_amount": None, "status": "보증채권자 지위 미이전→청구기각"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 889724130, "judgment_amount": None, "status": "보증채권자 지위 미이전→청구기각"}
  ],
  "liability_aggregation": [
    {"responsible_party": "한국토지주택공사(분양자, 단독)",
     "area_type": "채권양도871세대(96.849%)",
     "final_liability_amount": 2042625388,
     "notes": "공용1,857M+전유1,060M=2,918M×70%=2,042,625,388원. 시공사(동광건설) §9③ 불인정→LH 단독. 보증사(건설공제조합) 보증채권자 지위 미이전→청구기각. 3차 분할. 사용검사후5년8월경과→70%(최저수준). 민법 연5%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 9, "has_appendix_table": True,
    "appendix_pages": "별지1~3(11페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "50페이지(본문39+별지11) 추출. 부산서부지원. LH(시행+분양)+동광건설(시공, 회생절차)+건설공제조합(보증). 보조참가인6인(코콤/태호이앤씨/한양이엔지/드림네트웍스/에이치제이중공업/한국장애인개발원). 주요 판시: (1)70% 책임제한(5년8월경과=최저수준), (2)타일100%, (3)액체방수 10/6mm, (4)층간균열 충전식, (5)무늬코트 물뿌림(감액), (6)여장타일 미시공, (7)대피공간 도어체크, (8)동광건설 §9③불인정+회생절차, (9)보증채권자 지위 미이전(특수 판단)"
  }
}
path = os.path.join(BASE, "P085_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P085 saved -> {path}")
