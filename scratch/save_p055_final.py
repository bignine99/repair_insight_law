import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p055 = {
  "project": {
    "project_id": "P055", "case_no": "2019가합530495", "case_name": "손해배상(기)",
    "project_name": "롯데캐슬알바트로스아파트",
    "location": "화성시 동탄순환대로21길 53(청계동)", "total_units": 1416, "total_buildings": 16,
    "use_approval_date": "2015-07-03", "lawsuit_date": "2019-05-10",
    "judgment_date": "2022-02-16", "court_name": "서울중앙지방법원", "court_division": "제24민사부"
  },
  "parties": [
    {"party_name": "롯데캐슬알바트로스아파트 입주자대표회의", "party_role": "원고",
     "representative": "김연재(회장)", "law_firm": "법무법인 해강(담당변호사 우지연, 김찬양)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9467},
    {"party_name": "코리아신탁 주식회사", "party_role": "피고_신탁사(사업주체)",
     "representative": "최익종(대표이사)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "construction_scope": "관리형 토지신탁 수탁자. 사업주체·분양자. 피고 라데빵스와 신탁계약(2013.3.29). 법원: 코리아신탁에 대한 청구 전부 기각(분양자 책임은 위탁자 라데빵스에 귀속)",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "주식회사 라데빵스", "party_role": "피고_위탁자(실질 분양자)",
     "representative": "전기봉(사내이사)", "law_firm": "법무법인 민주(담당변호사 김찬성)",
     "construction_scope": "위탁자(실질 분양자). 코리아신탁에 건축·분양 업무 위탁. 무자력 상태(부채 166억>자산 30.7억, 2018년 순손실 -9.2억)→피고 롯데건설에 대한 채권자대위 인정",
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_시공사",
     "representative": "하석주(대표이사)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "construction_scope": "시공사. 코리아신탁으로부터 도급받아 시공. 피고 라데빵스 대위→채권자대위로 책임. VAT 10% 공제 적용(라데빵스=사업자→매입세액 공제 가능→롯데건설 배상에서 VAT 차감)",
     "liability_ratio": 0.75, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "이재광(사장)", "law_firm": "법무법인 남산(담당변호사 정창훈)",
     "construction_scope": "하자보수보증(1/2/3/4/5/10년). 보증금 합계 9,134,781,642원. 책임제한 75%",
     "liability_ratio": 0.75, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "방근시트_미시공_제외", "work_type_major": "방수",
     "work_type_detail": "공용124: 단지 내 인공지반 방근시트 누락. 법원: (1)구 조경기준에 방근시트 한정 규정 없음, (2)조경설계기준: 방수층으로 방근 겸할 수 있고 뿌리침투 우려 시만 별도 시트 필요, (3)실제 뿌리 침투 미확인, (4)사용승인도면에 방근시트 시공지시 없음→하자 제외",
     "location_category": "공용부분", "location_sub": "인공지반(지하주차장 상부)", "defect_type": "부실시공",
     "warranty_year": "미시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "방근시트 미시공이나 방수층이 방근기능 수행+뿌리침투 미발생→하자 부정", "secondary_causes": ["설계사 의견: 방수층으로 방근 반영 완료", "특기시방서에 규격 명기되었으나 도면에 시공지시 없음"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "바닥타일_부착강도_제외", "work_type_major": "마감",
     "work_type_detail": "공용129+전유42: 바닥타일 부착강도 부족. 법원: (1)표본수 극히 부족(EV홀 2개/발코니 4개 vs 기준 600㎡당 1장→22개/24개 필요), (2)피고 동의 없이 원고 제공 표본만 시험, (3)기준 미달 타일도 0.35N/㎟로 기준 0.39N/㎟와 큰 차이 없음, (4)실제 들뜸·탈락 미발생→감정 방법 현저히 불합리→하자 제외",
     "location_category": "공용+전유", "location_sub": "EV홀/발코니 바닥", "defect_type": "부실시공",
     "warranty_year": "미시공/변경시공", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "표본 수 극히 부족+실제 하자 미발생→감정 방법 현저히 불합리", "secondary_causes": ["표본 원고만 제공→피고 동의 없음", "기준 미달폭 미미(0.35 vs 0.39)"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "액체방수_두께_인정", "work_type_major": "방수",
     "work_type_detail": "공용96(6항목)+전유35(3항목): 시멘트 액체방수 두께 상이시공. 설계도서·현장시방서 기준(벽6~9mm, 바닥10~15mm) 대비 부족. 피고: 2013년 표준시방서 기준 4mm→법원: 4mm는 최소한의 기준일 뿐, 설계도서 기준이 우선→하자 인정",
     "location_category": "공용+전유", "location_sub": "옥상/PIT/주차장/욕실/발코니", "defect_type": "부실시공",
     "warranty_year": "미시공/변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "설계도서·현장시방서 기재 두께 대비 실시공 두께 부족", "secondary_causes": ["피고 항변: 2013년 표준시방서 4mm 기준→배척(최소기준일 뿐)", "설계자 착오 주장→증거 없음"], "liability_limit_applied": True, "liability_ratio": 0.75}},
    {"defect_id": "제척기간_항변_배척", "work_type_major": "기타",
     "work_type_detail": "피고: 개정 집합건물법 적용→2/3년차 하자 제척기간 도과 주장. 법원: 분양계약 2013.2.28(개정법 시행 2013.6.19 이전)→구 집합건물법 적용→제척기간=인도일부터 10년. 설령 개정법 적용해도 2016.1부터 지속 보수요청→포괄적 권리행사 인정",
     "location_category": "법리", "location_sub": "제척기간", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "분양계약이 개정법 시행 전→구법(10년 제척기간) 적용", "secondary_causes": ["포괄적 권리행사 인정", "하자담보책임기간은 하자 발생기간이지 청구기간 아님"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "채권양도_후_전매_유효", "work_type_major": "기타",
     "work_type_detail": "피고: 채권양도 후 아파트 전매→현 구분소유자에게 하자담보추급권 귀속→원고 청구 부당. 법원: 양도인이 이미 손해배상채권을 원고에게 양도한 후 아파트 양도→하자담보추급권은 양도 대상에서 제외→원고의 양수 채권 유효(대법원 2001다47733)",
     "location_category": "법리", "location_sub": "채권양도", "defect_type": "기타",
     "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "채권양도 후 아파트 전매 시 하자담보추급권은 양도 대상에서 이미 제외됨", "secondary_causes": ["대법원 2001다47733, 2009다9539 참조"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 913478166, "coverage_period": "2015.7.15~2016.7.14", "judgment_amount": 70698915, "status": "하자94M×75%=70M<보증금913M"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 2283695410, "coverage_period": "2015.7.15~2017.7.14", "judgment_amount": 183936005, "status": "하자245M×75%=183M<보증금2,283M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1826956328, "coverage_period": "2015.7.15~2018.7.14", "judgment_amount": 1090241, "status": "하자1.4M×75%=1.09M<보증금1,826M"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 1370217246, "coverage_period": "2015.7.15~2019.7.14", "judgment_amount": 222106379, "status": "하자296M×75%=222M<보증금1,370M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1370217246, "coverage_period": "2015.7.15~2020.7.14", "judgment_amount": 525214071, "status": "하자700M×75%=525M<보증금1,370M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1370217246, "coverage_period": "2015.7.15~2025.7.14", "judgment_amount": 76429968, "status": "하자101M×75%=76M<보증금1,370M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "라데빵스(위탁자/분양자)", "area_type": "채권양도 1,341세대(94.67%)",
     "warranty_year": "전체", "repair_cost_subtotal": 2349038618, "repair_cost_adjusted": None,
     "joint_liability_amount": 1668641248, "final_liability_amount": 1668641248,
     "notes": "공용1,501M+전유842M+산업안전관리비5M=합계2,349M→채권양도비율 적용→×75%=1,668,641,248원. 코리아신탁 청구 기각(신탁사≠실질분양자)"},
    {"responsible_party": "롯데건설(시공사/채권자대위)", "area_type": "채권양도 1,341세대",
     "warranty_year": "전체", "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 1516946589, "final_liability_amount": 1516946589,
     "notes": "라데빵스 배상액÷1.1(VAT 10% 공제)=1,516,946,589원. 라데빵스 무자력→채권자대위. 라데빵스와 공동 지급"},
    {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자",
     "warranty_year": "1~10년차", "repair_cost_subtotal": 1439300775, "repair_cost_adjusted": None,
     "joint_liability_amount": 1022939654, "final_liability_amount": 1079475579,
     "notes": "합계 1,439M×75%=1,079M. 공동1,022M+단독56M. 단독=채권미양도세대 보증분"}
  ],
  "metadata": {
    "total_defect_items_found": 5, "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 항목별 하자보수비 집계표), 별지2(전유부분 항목별 하자보수비 집계표), 별지3(세대별 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "본문 33페이지+별지 27페이지. OCR 일부 깨짐(문자 노이즈)이나 핵심 수치·법리 모두 추출 성공. 특이사항: (1)4피고 구조(코리아신탁+라데빵스+롯데건설+보증공사), (2)코리아신탁(수탁자) 청구 기각→실질분양자=라데빵스, (3)라데빵스 무자력(부채166억>자산30억)→채권자대위로 롯데건설 책임, (4)롯데건설 책임에서 VAT 10% 공제(라데빵스=사업자), (5)구 집합건물법 적용(분양 2013.2→개정법 시행 2013.6 이전)→10년 제척기간, (6)채권양도 후 아파트 전매→양수채권 유효, (7)바닥타일 부착강도 표본부족→감정 배척, (8)방근시트 미시공→방수층으로 충분→하자 제외, (9)책임제한 75%(1416세대 대규모), (10)산업안전관리비 5,349,000원 포함"
  }
}

outpath = os.path.join('structured_v2', 'P055_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p055, f, ensure_ascii=False, indent=2)
print(f'P055 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
