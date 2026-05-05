import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P087", "case_no": "2021가합504949", "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "e편한세상 1단지아파트(영통2차)", "location": "수원시 영통구 봉영로 1410-17(망포동)",
    "total_units": 392, "total_buildings": None, "use_approval_date": "2016-12-13",
    "lawsuit_date": "2021-01-22", "judgment_date": "2023-04-13",
    "court_name": "서울중앙지방법원", "court_division": "제28민사부"
  },
  "parties": [
    {"party_name": "e편한세상 1단지아파트 입주자대표회의", "party_role": "원고",
     "representative": "석종현(회장)", "law_firm": "변호사 임아영,이명재,이호영,최연희",
     "liability_ratio": None, "area_assignment_ratio": 0.9903},
    {"party_name": "한국자산신탁 주식회사", "party_role": "피고_분양자(신탁종료→면책적 승계→청구기각)",
     "representative": "김규철(대표이사)", "law_firm": "법무법인 김장리(담당변호사 신영식)",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "인피니개발산업 주식회사", "party_role": "피고_시행사(위탁자, 분양자지위 면책승계, 무자력→자백간주)",
     "representative": "김형규(대표이사)", "law_firm": None,
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "디엘건설 주식회사", "party_role": "피고_시공사(§9③ 무자력인정→직접책임, 공동수급체)",
     "representative": "곽수윤(대표이사)", "law_firm": "법무법인 김장리(담당변호사 신영식)",
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "디엘이앤씨 주식회사(대림산업 소송수계인)", "party_role": "피고_시공사(§9③, 분할설립→소송수계)",
     "representative": "마창민(대표이사)", "law_firm": "법무법인 김장리(담당변호사 신영식)",
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 김장리(담당변호사 신영식)",
     "liability_ratio": 0.75, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "신탁종료_면책적승계", "work_type_major": "법리",
     "work_type_detail": "관리형토지신탁계약 종료(2021.1.5)→분양계약 특약+신탁계약§34: 한국자산신탁→인피니개발산업 면책적 포괄승계. 청구기각",
     "location_category": "법리", "location_sub": "분양자 지위",
     "warranty_year": "전체", "judgment_result": "REJECTED(한국자산신탁)"},
    {"defect_id": "시행사_무자력_인정", "work_type_major": "법리",
     "work_type_detail": "인피니개발산업: 자산250억 중 단기대여금170억(회수불확실). 2019~2021 영업손해 연속. 감사의견거절 4년연속→무자력. §9③→디엘건설/디엘이앤씨 직접책임",
     "location_category": "법리", "location_sub": "시공사 직접책임",
     "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "방수_제조사특기시방서_적용", "work_type_major": "방수",
     "work_type_detail": "[공용11-8,11-9,전유11-1~3] 건축시방서=방수재료 제조회사 특기시방 적용 지시. 감정인: 특기시방 미확보→10/6mm 적용. 보완감정: 특기시방 확보→4mm/2mm 기준 변경→감액",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "PARTIAL(감액)"},
    {"defect_id": "설계상_하자_시공자면책", "work_type_major": "법리",
     "work_type_detail": "[공용9-54,12-1~3] 감정인=설계상 하자 판단. 시공=도급인 지시 따른 것(민법§669). 시공자 고지의무 위반 미인정→시공자 면책",
     "location_category": "공용부분", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "REJECTED(설계하자)"},
    {"defect_id": "준공내역서_보충적_기준", "work_type_major": "법리",
     "work_type_detail": "[공용11-26] 지하주차장 무기질계뿜칠 10mm. 준공내역서=시설물안전법§17→설계도서. 수량산출서와 동일 위상→하자판단 근거. 시공비차액 적용",
     "location_category": "공용부분", "location_sub": "단열",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경수_고사_추가식재비_미공제", "work_type_major": "조경",
     "work_type_detail": "[공용8-8] 담보기간내 고사 추정. 추가식재→하자보수 갈음 미인정(건설감정실무: 고사목=동일사양 식재). 하자보수비 공제 배척",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "3년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "2년차_하자보수종결확인원", "work_type_major": "법리",
     "work_type_detail": "하자보수종결확인원 작성→BUT 범위=종결신청서에 특정된 하자에 한정. 미특정 하자(감정인 인정)=포기 대상 아님. 하자담보기간내 발생 추인",
     "location_category": "전유부분", "location_sub": "제척기간",
     "warranty_year": "2년차", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 212396100, "judgment_amount": None, "status": "75%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 566389600, "judgment_amount": None, "status": "75%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 353993500, "judgment_amount": None, "status": "75%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 283194800, "judgment_amount": None, "status": "75%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "인피니개발산업(시행사/분양자, 자백간주)",
     "area_type": "채권양도388세대(99.03%)",
     "final_liability_amount": 1212316204,
     "notes": "청구금액1,616M×75%=1,212M. 자백간주(불출석). 신탁종료→면책적 승계. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "디엘건설+디엘이앤씨(시공사, 공동수급→불가분채무, 부진정연대)",
     "area_type": "채권양도388세대(99.03%)",
     "final_liability_amount": 948460164,
     "notes": "채권양도세대 하자보수비1,264M×75%=948M. §9③→분양자(인피니) 무자력→직접책임. 인피니와 부진정연대. 3차 분할. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 491666047,
     "notes": "공동486M+단독4.9M=491M. 75%적용. 제척기간 소멸→보증채권 미소멸(별도 권리, 대법원2010다65436). 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 7, "has_appendix_table": True,
    "appendix_pages": "별지1~3(14페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "52페이지(본문38+별지14) 추출. 서울중앙지방법원. 관리형토지신탁(한국자산신탁→인피니개발산업 면책승계)+디엘건설/디엘이앤씨(공동수급)+주택도시보증공사. 주요 판시: (1)신탁종료→면책적 포괄승계(한국자산신탁 기각), (2)시행사 무자력(단기대여금170억 제외/감사의견거절)→§9③, (3)방수 제조사특기시방서(4mm/2mm), (4)설계상하자→시공자면책(민법§669), (5)준공내역서=설계도서, (6)조경수 추가식재비 미공제, (7)2년차 종결확인원 범위제한"
  }
}
path = os.path.join(BASE, "P087_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P087 saved -> {path}")
