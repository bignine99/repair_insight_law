import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p040 = {
  "project": {
    "project_id": "P040",
    "case_no": "2018가합506181",
    "case_name": "손해배상(기) 등",
    "project_name": "레이크타운푸르지오아파트",
    "location": "안산시 단원구 광덕동로 25 (고잔동)",
    "total_units": 1569,
    "total_buildings": 11,
    "use_approval_date": "2016-02-01",
    "lawsuit_date": "2018-01-00",
    "judgment_date": "2021-01-21",
    "court_name": "서울중앙지방법원",
    "court_division": "제47민사부"
  },
  "parties": [
    {
      "party_name": "레이크타운푸르지오아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "최종택",
      "law_firm": "법무법인 일신",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9112
    },
    {
      "party_name": "주식회사 안산레이크타운피에프브이",
      "party_role": "피고_시행사(분양자)_청산종결",
      "representative": "윤우규(대표청산인)",
      "law_firm": "법무법인 화인",
      "construction_scope": "시행사(분양자). 구 집합건물법§9①→민법§667② 하자담보책임. 2016.5.20 해산→2016.12.28 청산종결등기→무자력",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 대우건설",
      "party_role": "피고_시공사(채권자대위)",
      "representative": "송문선",
      "law_firm": "법무법인 화인",
      "construction_scope": "시공사(수급인). 구 집합건물법→시공사 직접 청구 기각(공동분양자 증거 부족). 채권자대위 인정(시행사 청산종결→무자력). 피대위채권: 도급계약 수급인 하자보수 의무",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "서울보증보험 주식회사",
      "party_role": "피고_보증보험",
      "representative": "김상택",
      "law_firm": "법무법인 화인",
      "construction_scope": "하자보수보증계약. 보증금액 합계 7,160,513,000원",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "무늬코트상도_미시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용1-1] 계단실·EV홀 무늬코트 상도 미시공→물분무+물걸레 실험→칠자국 남음→재료량 부족 확인. 재료량 대비 부족부분 상도칠 차액→노무비 포함 산정 타당",
      "location_category": "공용부분",
      "location_sub": "계단실·EV홀",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 물분무+물걸레 실험→재료량 부족 확인→공사비 차액은 노무비 포함 개념",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "수목미식재_추가식재공제",
      "work_type_major": "조경",
      "work_type_detail": "[공용1-9] 수목 미식재·변경시공+[공용11-8] 수목 고사→감정결과: 34,793,466원. 추가식재 20주(18,607,264원) 공제→16,186,202원. 조경수 고사=시공상 원인 추정 인정. 책임제한 사유 별도 고려",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "미시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "고사=시공상 원인 추정. 추가식재비 공제 인정",
        "secondary_causes": ["관리상 부주의 일부 기여 가능→책임제한 사유"],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "EPS_TPS_구획벽체_미시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용1-16] EV홀 EPS/TPS실 구획벽체 일부 미시공 54,442,102원→피고: 은폐 공간, 설계도면 기준일 뿐 시공 잘못 아님. 법원: 설계도면 준수 기대→미시공=품질 미달→하자",
      "location_category": "공용부분",
      "location_sub": "EV홀 EPS/TPS실",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계도면대로 시공 기대→미시공=품질·성상 미달→하자",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "도막방수_두께축소",
      "work_type_major": "방수",
      "work_type_detail": "[공용2-13] 도막방수 두께 축소+[전유2-4~6] 발코니·욕실 액체방수 성능부족→피고: 2006년 표준시방서 적용(두께 규정 삭제). 법원: 6mm/10mm 기준 합리적. 2013년 시방서 4mm=최소기준일 뿐, 하자보수비 산정 적정기준 아님",
      "location_category": "공용+전유",
      "location_sub": "옥상·발코니·욕실",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "6mm/10mm 기준 합리적→두께 현저 부족→누수 위험",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "층간균열_충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용4-1~3] 옥상·외벽·계단실 층간균열→0.3mm 미만도 충전식 인정. 표면처리=재발 위험→충전식 필수. 피고 262,985,759원(표면처리) 주장 배척",
      "location_category": "공용부분",
      "location_sub": "옥상·외벽·계단실",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "0.3mm미만도 빗물·이산화탄소→균열 확대→내구성 저하→충전식 필수",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "대피공간_도어체크_제외",
      "work_type_major": "마감",
      "work_type_detail": "[전유1-4] 대피공간 방화문 도어체크 미시공→사용승인도면 미표기+국토부 유권해석(2018.1.23 이후부터 의무화)→시공 시점은 의무화 전→하자 제외",
      "location_category": "전유부분",
      "location_sub": "대피공간 방화문",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "2018.1.23 이후 건축허가부터 도어체크 의무→시공 시점은 의무화 전→하자 아님",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "욕실벽타일_뒤채움_70%기준",
      "work_type_major": "마감",
      "work_type_detail": "[전유2-1] 욕실 벽체타일 뒤채움 부족→표준시방서 vs 특기시방서. 법원: 중요하지 않은 하자→설계도서 해석 우선순위에 따라 특기시방서(공사시방서) 우선→충진량 70% 기준→감정보완금액 19,570,221원으로 감액",
      "location_category": "전유부분",
      "location_sub": "욕실 벽체",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계도서 해석 우선순위: 중요하지 않은 하자→공사시방서(70%) 우선 적용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "선보수항목_제외",
      "work_type_major": "기타",
      "work_type_detail": "선보수 항목(공용13, 전용10 등)→2,3년차 하자. 하자담보책임기간 이후 보수. 원고 제출 자료만으로 시공상 잘못 인정 부족→제외",
      "location_category": "공용+전유",
      "location_sub": "선보수 항목",
      "defect_type": "기타",
      "warranty_year": "2~3년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "선보수 공사=하자담보책임기간 이후 실시. 시공상 잘못 인과관계 불명→제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "서울보증보험", "bond_amount": 716051300, "coverage_period": "1년차", "judgment_amount": 120167638, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "서울보증보험", "bond_amount": 1790128250, "coverage_period": "2년차", "judgment_amount": 336539743, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "서울보증보험", "bond_amount": 1432102600, "coverage_period": "3년차", "judgment_amount": 0, "status": "해당 하자 없음"},
    {"bond_type": "하자보수보증(4년)", "issuer": "서울보증보험", "bond_amount": 1074076950, "coverage_period": "4년차", "judgment_amount": 81616683, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "서울보증보험", "bond_amount": 1074076950, "coverage_period": "5년차", "judgment_amount": 271574214, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "서울보증보험", "bond_amount": 1074076950, "coverage_period": "10년차", "judgment_amount": 492594524, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "안산레이크타운PFV(시행사/분양자)",
      "area_type": "전체(채권양도 91.12%, 3차 분할양도)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2594754163,
      "repair_cost_adjusted": 2075803330,
      "joint_liability_amount": None,
      "final_liability_amount": 2075803330,
      "notes": "공용 1,563,727,830원(91.12%)+전유 1,031,026,333원=2,594,754,163원→80%=2,075,803,330원. 청산종결(2016.12.28)→무자력"
    },
    {
      "responsible_party": "대우건설(시공사/채권자대위)",
      "area_type": "채권자대위(시행사 무자력→피대위채권 범위)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2839149233,
      "repair_cost_adjusted": 2271319386,
      "joint_liability_amount": 2075803330,
      "final_liability_amount": 2075803330,
      "notes": "피대위채권=도급계약 하자보수의무 2,839M→80%=2,271M. 대위권 행사=피보전채권(2,075M) 범위내→2,075M. 직접청구(구 집합건물법)=기각. 초과분 563M=각하(당사자적격 없음)"
    },
    {
      "responsible_party": "서울보증보험(보증보험)",
      "area_type": "보증계약(사용검사 후 하자, 보증한도 이내, 80% 제한)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 1302492802,
      "joint_liability_amount": 1194440419,
      "final_liability_amount": 1302492802,
      "notes": "공동: 1,194,440,419원(채권양도비율91.12%+80% 제한). 단독: 108,052,383원"
    }
  ],
  "metadata": {
    "total_defect_items_found": 8,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 집계표), 별지2(전유부분 집계표), 별지3(세대별 전유부분 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)적용법률: 구 집합건물법 적용(분양계약 2012.12~→개정법 시행 2013.6.19 전). '분양'=분양계약 체결시. '건물'=1동 전체(개별 세대 아님). (2)시공사 직접청구 기각: 구 집합건물법→시공사=분양자 아닌 한 하자담보책임 없음. 공동분양자 증거 부족. (3)채권자대위: 시행사(PFV) 청산종결→무자력→대위 인정. 피대위채권 범위=피보전채권 범위 내 한정. 초과분 563M=각하. (4)선보수 항목: 하자담보책임기간 이후 보수→시공상 잘못 증명 부족→제외. (5)대피공간 도어체크: 2018.1.23 이후 의무→시공 시점은 의무화 전→제외. (6)설계도서 해석 우선순위: 중요하지 않은 하자→특기시방서>표준시방서(건설기술진흥법§40 취지). (7)보증보험+시공사+시행사 3자 중첩관계: 부진정연대 아님, 동일 하자보수 목적→일방 지급시 타방 소멸. 감정인 김종윤."
  }
}

outpath = os.path.join('structured_v2', 'P040_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p040, f, ensure_ascii=False, indent=2)
print(f'P040 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
