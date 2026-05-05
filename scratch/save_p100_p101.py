import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P100
data100 = {
  "project": {
    "project_id": "P100", "case_no": "2022가합515410, 2023가합62210(병합)",
    "case_name": "하자보수금 등 청구",
    "project_name": "동광뷰엘 아파트", "location": "화성시 남양읍 역골중앙로 118(남양리)",
    "total_units": 673, "total_buildings": 8, "use_approval_date": "2018-05-31",
    "lawsuit_date": "2020-05-27", "judgment_date": "2025-03-28",
    "court_name": "서울중앙지방법원", "court_division": "제34민사부"
  },
  "parties": [
    {"party_name": "동광뷰엘아파트 입주자대표회의", "party_role": "원고",
     "representative": "서정민(회장)", "law_firm": "법무법인 태성(담당변호사 원혜원,박규훈)",
     "liability_ratio": None, "area_assignment_ratio": 0.944},
    {"party_name": "주식회사 웰랜드", "party_role": "피고_위탁자/분양자(무자력)",
     "representative": "김두현(대표이사)", "law_firm": "변호사 이채은",
     "liability_ratio": 0.75, "area_assignment_ratio": None,
     "notes": "교보자산신탁에 분양형토지신탁→신탁종료→웰랜드가 분양자 지위 포괄승계. 자본잠식(2022말 -10억, 2023말 -11.7억)→무자력 인정"},
    {"party_name": "회생채무자 동광건설 주식회사(관리인 황철재)", "party_role": "피고_시공사(§9③ 인용=무자력)",
     "representative": "황철재(관리인/대표이사)", "law_firm": "변호사 이채은",
     "liability_ratio": 0.75, "area_assignment_ratio": None,
     "notes": "2024.5.3 회생절차개시. 회생채권 3,396,450,868원 확정. 분양자 웰랜드 무자력→시공사 직접책임 인정"},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "이석용(이사장)", "law_firm": "변호사 이채은",
     "liability_ratio": 0.75, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "분양자_무자력_인정_시공사§9③", "work_type_major": "법리",
     "work_type_detail": "웰랜드(위탁자/분양자): 자본총계 2022말 -10억, 2023말 -11.7억→자본잠식→무자력 인정. 동광건설(시공사)→§9③ 직접 손해배상책임 인정",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "동광건설_회생절차_회생채권확정", "work_type_major": "법리",
     "work_type_detail": "동광건설 2024.5.3 회생절차개시(서울회생법원 2024회합100042). 관리인=대표이사 황철재. 회생채권=2,924,542,097원+지연손해금471,908,771원=3,396,450,868원",
     "location_category": "법리", "location_sub": "회생절차", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_두께기준_감정인유지", "work_type_major": "방수",
     "work_type_detail": "[공용056,081,484,전유021,034] 사용승인도면+공사시방서+준공내역서→두께 및 공정횟수 기준→하자보수비 산정. 복합방수중 도막방수 두께 비례품셈 적용. 피고 대안재료→동등성능 미입증→배척",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "층이음균열_충전식_유지", "work_type_major": "건축/구조",
     "work_type_detail": "[공용160] 0.3mm미만 불문→충전식. 표면처리=은폐→근본보수 아님. 방수키 설치와 무관→빗물 침투. 건설감정실무(2016) 적용",
     "location_category": "공용부분", "location_sub": "외벽균열", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "고소할증_보통인부_적용", "work_type_major": "건축/균열",
     "work_type_detail": "[공용160~164,222,전유097,098] 보통인부+기능공 한팀→위험노출 구분 불가→일률 적용. 건설감정실무(2016) 기준",
     "location_category": "공용부분", "location_sub": "외벽", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_뒤채움_80%_기준_배척", "work_type_major": "건축/타일",
     "work_type_detail": "[공용486,전유031] 건축기술지침80%=최소기준→100%기준 적용 가능. 떠붙이기 공법=100% 불가 아님. 욕실장/거울후면=설계도서 미제외→포함",
     "location_category": "공용/전유", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "은폐부위_싱크대하부_마감_하자", "work_type_major": "건축/마감",
     "work_type_detail": "[전유015,102] 입주자모집공고='마감재 미시공'=벽지/마루→에폭시페인트 등 최소 분진방지는 필요. 건설감정실무(2016) 하자 인정. 싱크대 하부=분진/위생 문제",
     "location_category": "전유부분", "location_sub": "마감", "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "월패드_예비전원장치_미시공", "work_type_major": "전기/통신",
     "work_type_detail": "[전유020] 지능형 홈네트워크=설치 선택→BUT 설치 후 구 홈네트워크 기술기준§11①(정전시 예비전원) 적합 의무. 배터리형 대안=동등성능 미입증→배척",
     "location_category": "전유부분", "location_sub": "전기", "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "형별성능관계내역_시공기준_인정", "work_type_major": "건축/단열",
     "work_type_detail": "[전유022,109] 사용승인도면(A-702,A-703) 부위별성능관계내역→시공기준→하자 인정. 물량=단열재 설치 벽체면적",
     "location_category": "전유부분", "location_sub": "단열", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "2년차_제척기간_도과", "work_type_major": "법리",
     "work_type_detail": "사용검사2018.5.31. 1차(2020.5.27)+2차(2023.5.15)+3차(2023.5.30). 2년차 제척기간 도과→공용28M+전유57M=85M 소멸",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2년차", "judgment_result": "PARTIAL(도과)"},
    {"defect_id": "채권양도_81세대_유효", "work_type_major": "법리",
     "work_type_detail": "채권양도 후 구분소유권 양도(81세대, 그중10세대=매매계약후 양도)→하자담보추급권은 양도대상에서 제외→원고 채권양도 유효(2009다9539)",
     "location_category": "법리", "location_sub": "채권양도", "warranty_year": "전체", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 469549665, "judgment_amount": 192329937, "status": "75%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 1252132440, "judgment_amount": 81899559, "status": "75%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 782582775, "judgment_amount": 350883364, "status": "75%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 626066220, "judgment_amount": 281904168, "status": "75%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "웰랜드(분양자)+동광건설(시공사, 공동)",
     "area_type": "채권양도635.5세대(94.4%)",
     "final_liability_amount": 2924542097,
     "notes": "공용1,993M+전유1,900M+안전관리비5M=3,899M×75%=2,924M. 웰랜드 무자력→동광건설 §9③ 직접책임. 민법 연5%→판결선고일(2025.3.28) 후 연12%. 회생채권3,396M 확정"},
    {"responsible_party": "건설공제조합(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 907017028,
     "notes": "공동795M+단독111M=907M. 75%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 11, "has_appendix_table": True,
    "appendix_pages": "별지1~3",
    "extraction_confidence": "high",
    "extraction_notes": "47페이지(텍스트 양호). 서울중앙지방법원 제34민사부. 웰랜드(위탁자/분양자, 무자력)+동광건설(시공사, 회생절차)+건설공제조합. 주요 판시: (1)75%책임제한, (2)웰랜드 자본잠식→무자력→동광건설 §9③ 직접책임, (3)동광건설 회생절차→회생채권 확정, (4)액체방수 두께기준, (5)층이음균열 충전식, (6)타일 뒤채움80% 배척, (7)싱크대하부 마감 하자, (8)월패드 예비전원, (9)채권양도81세대 유효"
  }
}
with open(os.path.join(BASE, "P100_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data100, f, ensure_ascii=False, indent=2)
print("P100 saved")

# P101
data101 = {
  "project": {
    "project_id": "P101", "case_no": "2022가합537076", "case_name": "하자보수보증금 등 청구의 소",
    "project_name": "동천센트럴자이 아파트", "location": "용인시 수지구 고기로45번길 40-18",
    "total_units": 1057, "total_buildings": 8, "use_approval_date": "2019-05-30",
    "lawsuit_date": "2022-05-10", "judgment_date": "2025-04-29",
    "court_name": "서울중앙지방법원", "court_division": "제18민사부"
  },
  "parties": [
    {"party_name": "동천센트럴자이 입주자대표회의", "party_role": "원고",
     "representative": "문연시(회장)", "law_firm": "법무법인 산하(담당변호사 홍경원,김지혜,장성학,박가영)",
     "liability_ratio": None, "area_assignment_ratio": 0.9945},
    {"party_name": "디에스디삼호 주식회사", "party_role": "피고_위탁자/실질분양자",
     "representative": "이윤권(대표이사)", "law_firm": "법무법인(유한) 예일중앙(담당변호사 김진환)",
     "liability_ratio": 0.85, "area_assignment_ratio": None,
     "notes": "교보자산신탁으로부터 신탁종료→분양자 지위 포괄승계. 순자산 4,700억원대→무자력 아님"},
    {"party_name": "교보자산신탁 주식회사", "party_role": "피고_수탁자/분양자(면책)",
     "representative": "조혁종(대표이사)", "law_firm": "법무법인 거산(담당변호사 김태현)",
     "liability_ratio": None, "area_assignment_ratio": None,
     "notes": "신탁종료→면책적 포괄승계→더이상 분양자 아님→기각"},
    {"party_name": "지에스건설 주식회사", "party_role": "피고_시공사(§9③ 기각=무자력 아님)",
     "representative": "허창수,허윤홍(대표이사)", "law_firm": "법무법인 거산(담당변호사 김태현)",
     "liability_ratio": None, "area_assignment_ratio": None,
     "notes": "디에스디삼호 순자산4,700억→무자력 아님→§9③ 기각"},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인 거산(담당변호사 김태현)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "시공사_무자력_부정_순자산4700억", "work_type_major": "법리",
     "work_type_detail": "디에스디삼호(위탁자/분양자): 순자산 2021말~2023말 4,677~5,256억원, 이익잉여금 4,055~5,530억원, 법인세 392억원(2022~2024)→무자력 아님→GS건설(시공사) §9③ 기각",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "교보자산신탁_신탁종료_면책", "work_type_major": "법리",
     "work_type_detail": "관리형토지신탁→신탁종료+소유권이전 완료→분양계약§18(2)에 따라 면책적 포괄승계→교보자산신탁 분양자 지위 소멸→기각",
     "location_category": "법리", "location_sub": "신탁종료", "warranty_year": "전체", "judgment_result": "REJECTED"},
    {"defect_id": "보증금청구권_별개권리_제척기간무관", "work_type_major": "법리",
     "work_type_detail": "입주자대표회의 하자보수보증금청구권 ≠ 구분소유자 손해배상청구권(2009다23160, 2010다65436). 주채무/보증채무 관계 아님→제척기간 도과/시공사 책임부정→보증사 무관",
     "location_category": "법리", "location_sub": "보증책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "채권양도_작성일자미기재_131세대_유효", "work_type_major": "법리",
     "work_type_detail": "131세대 채권양도약정서 작성일자 미기재→BUT 등기부상 소유자 일치+양도의사 존재→유효. 다만 양도시점은 각 세대별로 확인 필요",
     "location_category": "법리", "location_sub": "채권양도", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "2_3_5년차_제척기간_차수별_도과", "work_type_major": "법리",
     "work_type_detail": "사용검사2019.5.30. 1,2차(2022.5)=2년차도과. 3,4차(2024.3/5)=2,3년차도과. 5차(2024.10)=2,3,5년차+사용검사전도과. 공용162M+전유194M=357M 소멸",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~5년차", "judgment_result": "PARTIAL(도과)"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 980828100, "judgment_amount": 275172901, "status": "85%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 2165541600, "judgment_amount": 274580567, "status": "85%적용(보증서번호2615541600→2165541600확인필요)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1634713500, "judgment_amount": 457458036, "status": "85%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1307770800, "judgment_amount": 460461592, "status": "85%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "디에스디삼호(위탁자/분양자, 단독)",
     "area_type": "채권양도1051세대(99.45%)",
     "final_liability_amount": 3504007548,
     "notes": "공용2,593M+전유1,528M=4,122M×85%=3,504M. GS건설(시공사)→분양자 무자력 아님(순자산4,700억)→기각. 교보자산신탁→신탁종료 면책→기각. 민법 연5%→판결선고일(2025.4.29) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 1467673097,
     "notes": "공동1,156M+단독311M=1,467M. 85%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1~2(본문46페이지+별지12페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "58페이지(텍스트 양호). 서울중앙지방법원 제18민사부. 디에스디삼호(위탁자/분양자)+교보자산신탁(수탁자,기각)+GS건설(시공사,기각)+주택도시보증공사. 주요 판시: (1)85%책임제한(약2년9월 경과), (2)디에스디삼호 순자산4,700억→무자력 아님→GS건설 §9③ 기각, (3)교보자산신탁 신탁종료→면책적 포괄승계→기각, (4)보증금청구권=별개권리→제척기간/시공사 책임 무관, (5)채권양도세대 5차에 걸쳐 양도(956+3+87+5=1051세대), (6)차수별 제척기간 도과 357M 소멸"
  }
}
with open(os.path.join(BASE, "P101_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data101, f, ensure_ascii=False, indent=2)
print("P101 saved")
