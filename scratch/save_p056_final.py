import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p056 = {
  "project": {
    "project_id": "P056", "case_no": "2019가합538680", "case_name": "하자보수에 갈음하는 손해배상 청구의 소",
    "project_name": "풍무푸르지오아파트",
    "location": "김포시 유현로 200(풍무동)", "total_units": 2712, "total_buildings": 23,
    "use_approval_date": "2016-06-24", "lawsuit_date": "2019-06-11",
    "judgment_date": "2023-09-06", "court_name": "서울중앙지방법원", "court_division": "제24민사부"
  },
  "parties": [
    {"party_name": "풍무푸르지오아파트 입주자대표회의", "party_role": "원고",
     "representative": "도태주(회장)", "law_firm": "법무법인 산하(담당변호사 정연채, 성경화, 김태완)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.979007},
    {"party_name": "스카이랜드 주식회사", "party_role": "피고_시행사(분양자)",
     "representative": "백승오(대표이사)", "law_firm": "법무법인(유한) 지평(담당변호사 백종현, 이종준, 강원일)",
     "construction_scope": "사업주체/분양자. 분양계약서상 매도인. 무자력 내지 이에 준하는 상태(변론종결일 현재)",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주식회사 대우건설", "party_role": "피고_시공사(공동분양자)",
     "representative": "백정완(대표이사)", "law_firm": "법무법인 이지(담당변호사 손성진)",
     "construction_scope": "시공사(공동수급체 53.72%). 분양계약서상 시행사 겸 시공사·매도인으로 기재→공동분양자로서 책임. 동부건설 시공중단 후 단독 시공. 설령 공동분양자 아니라도 스카이랜드 무자력→집합건물법§9③①에 따라 책임",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "동부건설 주식회사", "party_role": "피고_시공사(회생면책/소각하)",
     "representative": "허상희(대표이사)", "law_firm": "법무법인 이지(담당변호사 손성진)",
     "construction_scope": "시공사(공동수급체 46.28%). 2015.1.7 회생절차개시→2015.7.3 회생계획인가→2016.10.27 회생종결. 회생 전 시공중단→대우건설 단독 시공. 하자보수채권=회생채권(신고 미이행)→실권→소 각하",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "최영묵(이사장)", "law_firm": "법무법인 이지(담당변호사 손성진)",
     "construction_scope": "하자보수보증(1/2/3/4/5/10년). 대우건설 단독 명의 보증계약. 보증금 합계 10,315,617,828원. 책임제한 80%",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층간균열_충전식공법_인정", "work_type_major": "구조",
     "work_type_detail": "공용1-4,1-9,6-4,6-8,27-3,추가공용13-4: 내·비내력벽 층간 균열. 피고: 0.3mm 미만→표면처리 공법. 법원: (1)외벽 층간균열=구조체 중요 하자, (2)Cold Joint→충전식이 적합, (3)2016년 건설감정실무 기준, (4)방수키 시공했어도 누수 100% 차단 불가→충전식 인정",
     "location_category": "공용부분", "location_sub": "각 동 외벽/지하주차장/옹벽", "defect_type": "부실시공",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "층간균열(Cold Joint)→충전식 보수공법 적용(표면처리 배척)", "secondary_causes": ["0.3mm 미만도 장기방치 시 철근부식·내구력 감소", "방수키 시공 인정하나 100% 차단 불가"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "수지미장_준공도면_우선", "work_type_major": "마감",
     "work_type_detail": "추가공용3: 계단실·EV홀 벽체 수지미장 미시공. 준공내역서=수지미장, 준공도면=콘크리트 면처리. 법원: 준공도면과 준공내역서 상충 시→준공도면 우선. 실제 콘크리트 면처리 시공됨→하자 아님",
     "location_category": "공용부분", "location_sub": "계단실/EV홀 벽체", "defect_type": "부실시공",
     "warranty_year": "미시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "준공도면(콘크리트 면처리) vs 준공내역서(수지미장) 상충→도면 우선 원칙 적용", "secondary_causes": ["건축물 설계도서 작성기준 제9조: 공사시방서>설계도면>전문시방서>표준시방서>산출내역서", "준공내역서=산출내역서→도면보다 하위"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "타일_뒤채움_85%기준_인정", "work_type_major": "마감",
     "work_type_detail": "전유56: 욕실 벽체 타일 뒤채움 부족. 피고: 공사시방서 70% 기준. 법원: (1)2016년 건설감정실무: 중대한 기능·안전상 시공기준→표준시방서 우선, (2)표준시방서: 떠붙이기=빈틈없이→100%가 원칙, (3)감정인 85%는 100% 범위 내→피고에 불리하지 않음→85% 기준 인정",
     "location_category": "전유부분", "location_sub": "욕실 벽체", "defect_type": "부실시공",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "뒤채움 85% 미만→기능·안전상 하자(타일 들뜸·균열·탈락 다수 확인)", "secondary_causes": ["공사시방서 70%<표준시방서 100%→중대 기능·안전 기준은 표준시방서 우선"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "동부건설_회생면책_소각하", "work_type_major": "기타",
     "work_type_detail": "동부건설: 2014년 회생신청→2015.1.7 개시→2015.7.3 인가→2016.10.27 종결. 하자보수채권은 회생개시 전 원인→회생채권. 구분소유자/원고 미신고→실권. 다만 관리인이 채권자목록에 미기재+구분소유자 회생절차 불지(不知)→실권 아닐 여지. 그러나 회생계획인가 후 권리변경 없이 종전 채무 이행 강제 불가→소 각하",
     "location_category": "법리", "location_sub": "회생면책", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "DISMISSED",
     "cause_profile": {"primary_cause": "회생계획인가→회생채권 실권(채무자회생법 §251)", "secondary_causes": ["관리인 채권자목록 미기재+채권자 부지→실권 아닐 여지 인정", "그러나 다른 회생채권자와의 형평→종전 동일 채무 이행 강제 불가→소각하"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "소방시설_하자_제척기간경과", "work_type_major": "기타",
     "work_type_detail": "추가공용11 외 12건: 소방시설 하자, 어린이집 누수·결로 등. 모두 공용부분 1~3년차. 법원: (1)당초 감정신청(2019.8)에 미포함, (2)당초 현장조사(2020.8~2021.5)에서 미발견, (3)추가감정 현장조사(2021.8.18)=사용승인 후 5년2개월→하자담보책임기간 도과 후 발생→하자 제외",
     "location_category": "공용부분", "location_sub": "소방시설/어린이집", "defect_type": "기타",
     "warranty_year": "1~3년차", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "감정 현장조사 이후 추가 발생→하자담보책임기간 경과 후 하자", "secondary_causes": ["대우건설이 2017~2019 상반기 소방점검 지적사항 보수 완료 확인"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년/마감공사)", "issuer": "건설공제조합", "bond_amount": 1031561783, "coverage_period": "2016.6.28~2017.6.27", "judgment_amount": 381396408, "status": "하자476M×80%=381M<보증금1,031M"},
    {"bond_type": "하자보수보증(2년/대지조성공사등)", "issuer": "건설공제조합", "bond_amount": 2578904457, "coverage_period": "2016.6.28~2018.6.27", "judgment_amount": 304598273, "status": "하자380M×80%=304M<보증금2,578M"},
    {"bond_type": "하자보수보증(3년/지정및기초등)", "issuer": "건설공제조합", "bond_amount": 2063123566, "coverage_period": "2016.6.28~2019.6.27", "judgment_amount": 13499452, "status": "하자16M×80%=13M<보증금2,063M"},
    {"bond_type": "하자보수보증(4년/철근콘크리트,지붕및방수)", "issuer": "건설공제조합", "bond_amount": 1547342674, "coverage_period": "2016.6.28~2020.6.27", "judgment_amount": 50853541, "status": "하자63M×80%=50M<보증금1,547M"},
    {"bond_type": "하자보수보증(5년/보,바닥,지붕)", "issuer": "건설공제조합", "bond_amount": 1547342674, "coverage_period": "2016.6.28~2021.6.27", "judgment_amount": 1466004828, "status": "하자1,832M×80%=1,466M<보증금1,547M"},
    {"bond_type": "하자보수보증(10년/기둥,내력벽)", "issuer": "건설공제조합", "bond_amount": 1547342674, "coverage_period": "2016.6.28~2026.6.27", "judgment_amount": 839246507, "status": "하자1,049M×80%=839M<보증금1,547M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "스카이랜드(시행/분양자)+대우건설(시공/공동분양자)", "area_type": "채권양도 2,654세대(97.9007%)",
     "warranty_year": "전체", "repair_cost_subtotal": 6515171823, "repair_cost_adjusted": 6383915145,
     "joint_liability_amount": 5107132113, "final_liability_amount": 5107132113,
     "notes": "공용4,165M+전유2,349M=합계6,515M→채권양도세대 공용4,078M+전유2,305M=6,383M×80%=5,107,132,113원. 스카이랜드+대우건설 공동 지급. 동부건설=소 각하(회생면책)"},
    {"responsible_party": "건설공제조합(보증)", "area_type": "사용검사 후 하자(주택법 기준)",
     "warranty_year": "1~10년차", "repair_cost_subtotal": 3819498763, "repair_cost_adjusted": None,
     "joint_liability_amount": 2996042023, "final_liability_amount": 3055599009,
     "notes": "합계 3,819M×80%=3,055M. 공동2,996M+단독59M. 5년차 보증 초과 쟁점 있었으나 80% 적용 후 보증금 미만→판단 불요. 소송비용 원고25%(보증), 35%(스카이랜드/대우)"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 항목별 하자보수비 집계표), 별지2(전유부분 항목별 하자보수비 집계표), 별지3(세대별 전유부분 하자보수비 집계표), 별지4(구 주택법 하자담보책임기간별 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "본문 40페이지+별지 21페이지. OCR 품질 양호(깨짐 없음). 특이사항: (1)4피고 대형 구조(스카이랜드+대우건설+동부건설+건설공제조합), (2)동부건설 회생면책→소 각하(채무자회생법 §251, 대법원 2014다59422), (3)대우건설=분양계약서상 '시행사겸시공사/매도인'→공동분양자 책임, (4)2712세대 대규모 단지(23개동), (5)책임제한 80%, (6)5차 채권양도(2018~2023), (7)준공도면 vs 준공내역서 상충 시 도면 우선 원칙, (8)타일 뒤채움 85% 기준 인정(P048과 동일 기조, 공사시방서 70%<표준시방서 100%), (9)보증사=건설공제조합(주택도시보증공사 아님), (10)청구 7,897M→인용 5,107M(인용률 약64.7%)"
  }
}

outpath = os.path.join('structured_v2', 'P056_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p056, f, ensure_ascii=False, indent=2)
print(f'P056 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
