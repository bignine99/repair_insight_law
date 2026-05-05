import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P082", "case_no": "2021가합15976", "case_name": "하자보수에 갈음하는 손해배상",
    "project_name": "양산KCC스위첸아파트", "location": "양산시 평산회야로 167(평산동)",
    "total_units": 625, "total_buildings": 5, "use_approval_date": "2019-10-18",
    "lawsuit_date": "2021-10-01", "judgment_date": "2023-08-16",
    "court_name": "울산지방법원", "court_division": "제12민사부"
  },
  "parties": [
    {"party_name": "양산KCC스위첸아파트 입주자대표회의", "party_role": "원고",
     "representative": "정수현(회장)", "law_firm": "법무법인 하늘누리(담당변호사 한동희)",
     "liability_ratio": None, "area_assignment_ratio": 0.9922},
    {"party_name": "코스모건설 주식회사", "party_role": "피고_시행사(분양자, 유자력)",
     "representative": "오동원,이학주(공동대표)", "law_firm": "법무법인(유한) 한결(담당변호사 도종호)",
     "liability_ratio": 0.90, "area_assignment_ratio": None},
    {"party_name": "주식회사 케이씨씨건설", "party_role": "피고_시공사(§9③ 불인정→청구기각+채권자대위 각하)",
     "representative": "정봉열,윤희영(공동대표)", "law_firm": "법무법인 민주(담당변호사 김형근,허반석)",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "최영묵(이사장)", "law_firm": "법무법인 민주(담당변호사 김형근,허반석)",
     "liability_ratio": 0.90, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "보일러_온도조절_호환불량", "work_type_major": "설비/기계",
     "work_type_detail": "[전유2-23] 귀뚜라미 보일러+코덱 온도조절기=호환불량→온수→외출 모드 변경 시 85℃ 오작동. 전세대 온도조절기/구동기/모터콘트롤러 교체 272M 인정. 사용검사 전 오시공",
     "location_category": "전유부분", "location_sub": "설비",
     "warranty_year": "사용검사전 오시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-95~97] 0.3mm 미만도 충전식. 2016 건설감정실무=법원 통용 기준. 표면처리=균열 은폐에 불과→근본보수 아님",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "준공내역서_보충기준", "work_type_major": "법리",
     "work_type_detail": "[공용2-9,2-17,2-21,2-23,2-43,2-44,2-46,전유2-6,2-7,2-9,2-22] 준공내역서=준공도서 포함, 보충적 기준. 준공도면 누락→내역서 기준 하자 인정. 합계717M",
     "location_category": "공용/전유", "location_sub": "준공도면/내역서",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_두께부족", "work_type_major": "방수",
     "work_type_detail": "[공용2-13,2-17,2-23,2-48,전유2-6,2-7] 바닥10mm/벽8mm 기준. 4mm=부착강도 기준에 불과. 실내재료마감표 미기재이나 실시공→시공전문가 기술적 판단 인정. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "영구배수펌프_전기료_미인정", "work_type_major": "토목/배수",
     "work_type_detail": "[공용2-51] 영구배수공법=설계단계부터 계획. 입주자 모집공고 고지 완료. 40년 전기요금 192M→관리비용에 해당→하자 아님",
     "location_category": "공용부분", "location_sub": "지하층",
     "warranty_year": "설계", "judgment_result": "REJECTED"},
    {"defect_id": "타일_뒤채움_100%기준", "work_type_major": "건축/타일",
     "work_type_detail": "[전유2-4] 100%=표준시방서. 80% 건축기술지침=최소기준. 평균58.44%→최소기준도 미달. 노무비 포함. 욕실벽타일 높이 2.2m+욕실장면적 제외 반영→247M",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "시공사_직접책임_불인정", "work_type_major": "법리",
     "work_type_detail": "코스모건설: 아파트 일부 세대 소유+재산세 납부→유자력. §9③ 불인정→KCC건설 직접책임/채권자대위 모두 불인정",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "REJECTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 459061016, "judgment_amount": 120003272, "status": "90%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 1224162702, "judgment_amount": 166573941, "status": "90%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 765101689, "judgment_amount": 41938553, "status": "90%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 612081351, "judgment_amount": 196853642, "status": "90%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "코스모건설(분양자, 단독)", "area_type": "채권양도620세대(99.22%)",
     "final_liability_amount": 1671664891,
     "notes": "공용673M+전유1,178M+산안비5.3M=1,857M×90%=1,671,664,891원. 시공사(KCC건설) 직접책임 불인정. 3차 분할. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "건설공제조합(보증)", "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 530183508,
     "notes": "단독530M(KCC건설 청구기각으로 공동부담 아님). 90%적용+산안비 포함. 상법 연6%→판결선고일 후 연12%. 아파트+오피스텔 포함 보증"}
  ],
  "metadata": {
    "total_defect_items_found": 7, "has_appendix_table": True,
    "appendix_pages": "별지1~3(8페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "35+8페이지(별지) 추출. 울산지방법원(특수 관할). 보조참가인: 내외종합건축사사무소(설계). 시행사(코스모)=분양자+유자력→시공사(KCC) 직접책임 불인정(P080과 유사 패턴). 주요 판시: (1)보일러/온도조절기 호환불량=설계/시공 결함, (2)층간균열 충전식(상세법리 전개), (3)준공내역서 보충기준, (4)액체방수 두께부족(8mm 기준 최초), (5)영구배수펌프 전기료=관리비용(하자 아님), (6)타일100%, (7)책임제한90%(85%가 아닌 특수 비율)"
  }
}
path = os.path.join(BASE, "P082_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P082 saved -> {path}")
