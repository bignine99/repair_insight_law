import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p048 = {
  "project": {
    "project_id": "P048",
    "case_no": "2018가합588107",
    "case_name": "하자보수금 등 청구의 소",
    "project_name": "꿈의숲롯데캐슬아파트",
    "location": "서울 강북구 오현로 56(미아동)",
    "total_units": 615,
    "total_buildings": 11,
    "use_approval_date": "2017-02-27",
    "lawsuit_date": "2019-01-03",
    "judgment_date": "2021-11-24",
    "court_name": "서울중앙지방법원",
    "court_division": "제24민사부"
  },
  "parties": [
    {
      "party_name": "꿈의숲롯데캐슬아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "윤서준(회장)",
      "law_firm": "법무법인 산하(담당변호사 김미란, 홍경원)",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.970606
    },
    {
      "party_name": "미아제4구역주택재개발정비사업조합",
      "party_role": "피고_분양자(조합)",
      "representative": "김대웅(대표청산인)",
      "law_firm": "변호사 유정우",
      "construction_scope": "분양자/시행자. 2017.12.28 대의원결의로 해산→시공자 집합건물법 §9③ 책임 발동 근거",
      "liability_ratio": 0.9,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 민주(담당변호사 허반석)",
      "construction_scope": "시공사. 주위적 청구(공동사업주체) 기각→예비적 청구(집합건물법 §9①③, 시공자 책임) 인용. 조합 해산으로 시공자 보충책임 발동",
      "liability_ratio": 0.9,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증",
      "representative": "이재광(사장)",
      "law_firm": "법무법인 민주(담당변호사 허반석)",
      "construction_scope": "하자보수보증(2/3/5/10년). 보증금 합계 3,684,599,497원. 지연이자 연6%(상법). 채권양도세대 부분은 조합·롯데건설과 부진정연대, 나머지는 단독 부담",
      "liability_ratio": 0.9,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "지하주차장_에폭시_두께부족_기각",
      "work_type_major": "마감",
      "work_type_detail": "[공용098] 지하주차장 주차통로 에폭시라이닝 두께(표준시방서 THK3/시공 THK1). 현장조사 결과 평균 0.8mm. 그러나 사용승인도면에 별도의 두께 규정 없고, 표준시방서의 '에폭시계 일반형(코팅)'과 '에폭시계 두께 3mm형'은 도장횟수 규정이지 두께 규정이 아님→제외",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "사용승인도면에 두께 미규정→감정인 제외 판단 존중",
        "secondary_causes": ["표준시방서 해석: 도장횟수 규정≠두께 규정"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "외벽_균열_고소할증",
      "work_type_major": "구조",
      "work_type_detail": "[공용001-04,08,16,17,30,31,32] 외벽 균열보수 및 도장공사 노무비: 고소할증률 40.1% 적용 여부. 12~15층 아파트 외벽 로프작업→보통인부도 기능공과 한 팀→할증 적용 정당. 피고 주장 배척",
      "location_category": "공용부분",
      "location_sub": "각 동 외벽",
      "defect_type": "부실시공",
      "warranty_year": "5년차/10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "외벽 로프작업→고소할증률 40.1% 적용 정당",
        "secondary_causes": ["12~15층 아파트", "기능공+보통인부 한 팀 작업"],
        "liability_limit_applied": True,
        "liability_ratio": 0.9
      }
    },
    {
      "defect_id": "층간균열_보수공법",
      "work_type_major": "구조",
      "work_type_detail": "[공용001, 전유01] 폭 0.3mm 미만 층간균열 보수공법: 피고는 표면처리공법 주장→법원은 충전식 균열보수공법 적용(건설감정실무 2016년 기준). 층간균열은 장기간 방치 시 빗물침투→철근부식→구조체 내구력 감소 위험. 표면처리는 균열이 보이지 않게만 할 뿐 재발 위험",
      "location_category": "공용+전유",
      "location_sub": "외벽 및 세대 내부",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건설감정실무: 층간균열=균열 폭 무관 충전식 보수→피고 표면처리 주장 배척",
        "secondary_causes": ["장기 방치 시 구조체 내구력 감소"],
        "liability_limit_applied": True,
        "liability_ratio": 0.9
      }
    },
    {
      "defect_id": "벽체타일_뒷채움_부족",
      "work_type_major": "마감",
      "work_type_detail": "[전유31] 공용/부부 욕실 벽체 타일 뒷채움 부족시공. 현장조사 결과 뒷채움 22.22%만 시공. 피고는 80% 기준 주장→법원은 건축공사 표준시방서 '떠붙이기 공법: 빈틈 없이 눌러붙이기, 붙임몰탈 두께 12~24mm 표준' 기준 적용. 감정인은 평균값 18mm 기준→적정",
      "location_category": "전유부분",
      "location_sub": "욕실 벽체",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "뒷채움 22.22% 시공→명백한 부족→표준시방서 18mm(평균) 기준 적용",
        "secondary_causes": ["하자판정기준(행정규칙)≠법원 구속력 없음"],
        "liability_limit_applied": True,
        "liability_ratio": 0.9
      }
    },
    {
      "defect_id": "결로_비단열공간",
      "work_type_major": "단열",
      "work_type_detail": "[공용002/전유18] 결로 및 곰팡이: 피고는 비단열공간 결로=관리부주의/설계 하자 주장→법원 배척. 시공사는 결로방지 적절한 조치 의무 有. 관리상 잘못과 시공 잘못 구분 곤란→책임제한 단계에서 고려. 현장조사 당시 결로·곰팡이 경미하지 않음",
      "location_category": "공용+전유",
      "location_sub": "계단실/발코니",
      "defect_type": "단열",
      "warranty_year": "3년차/5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "비단열공간이라도 시공사 결로방지 의무→하자 인정",
        "secondary_causes": ["관리부주의 영향은 책임제한에서 반영(90%)"],
        "liability_limit_applied": True,
        "liability_ratio": 0.9
      }
    },
    {
      "defect_id": "조합해산_시공자_보충책임",
      "work_type_major": "기타",
      "work_type_detail": "롯데건설에 대한 주위적 청구(공동사업주체)→기각. 공급계약서: 조합=갑(시행자), 롯데건설=병(시공자)으로 구분. 매도인은 '갑(시행자)'만 특정→시공자는 공동사업주체 아님. 예비적 청구(집합건물법 §9③): 조합이 2017.12.28 해산→시공자 보충책임 발동→인용",
      "location_category": "법리",
      "location_sub": "시공자 책임 근거",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "집합건물법 §9③: 분양자 해산→시공자 보충적 담보책임 발동",
        "secondary_causes": ["공급계약서에 시공자=분양자 아님 명시"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "VAT공제_부정",
      "work_type_major": "기타",
      "work_type_detail": "피고 롯데건설 VAT 공제 주장→법원 배척. 원고=입주자대표회의→부가가치세법상 사업자 아님→매입세액 공제 불가→하자보수비에서 VAT 공제 불가. (cf. P046은 분양자가 과세사업자→VAT 공제 적용. 본건은 원고가 채권양도 받아 직접 행사→조합의 대위행사 아님)",
      "location_category": "법리",
      "location_sub": "부가가치세 공제",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "원고=입주대표회의≠부가가치세법상 사업자→VAT 공제 불가",
        "secondary_causes": ["대위행사 아닌 채권양도 직접행사→도급인(조합)의 매입세액 공제 무관"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 552689925, "coverage_period": "사용검사일~2년", "judgment_amount": 115413237, "status": "하자보수비 128,236,930→책임제한90%→115,413,237원(보증금 내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1473839799, "coverage_period": "사용검사일~3년", "judgment_amount": 14331708, "status": "하자보수비 15,924,121→책임제한90%→14,331,708원(보증금 내)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 921149874, "coverage_period": "사용검사일~5년", "judgment_amount": 43271364, "status": "하자보수비 48,079,294→책임제한90%→43,271,364원(보증금 내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 736919899, "coverage_period": "사용검사일~10년", "judgment_amount": 422837147, "status": "하자보수비 469,819,053→책임제한90%→422,837,147원(보증금 내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "조합 + 롯데건설 공동(부진정연대)",
      "area_type": "채권양도세대 597세대(97.0606%)",
      "warranty_year": "전체(사용검사전+후)",
      "repair_cost_subtotal": 1123022921,
      "repair_cost_adjusted": 1090769471,
      "joint_liability_amount": 981692521,
      "final_liability_amount": 981692521,
      "notes": "공용763M×채권양도비율=740M, 전유350M→합계1,090M×90%=981,692,521원. 6차에 걸친 채권양도. 롯데건설은 예비적 청구(조합 해산→시공자 보충책임)로 인용"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별)",
      "warranty_year": "2~10년차",
      "repair_cost_subtotal": 662059398,
      "repair_cost_adjusted": None,
      "joint_liability_amount": 579097138,
      "final_liability_amount": 595853456,
      "notes": "보증금 합계 3,684M. 사용검사 후 하자 662M→책임제한90%→595,853,456원. 그중 채권양도세대 부분(공동)=579,097,138원, 잔여(단독)=16,756,318원. 지연이자 연6%(상법)"
    }
  ],
  "metadata": {
    "total_defect_items_found": 7,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 항목별 하자보수비 집계표), 별지2(전유부분 항목별 하자보수비 집계표), 별지3(세대별 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "OCR 품질 양호. 33페이지 적정 규모. 주요 쟁점: (1)책임제한 90%, (2)롯데건설 주위적 청구(공동사업주체) 기각→예비적(시공자 보충책임) 인용, (3)조합 해산(2017.12.28 대의원결의)→집합건물법§9③ 발동, (4)VAT 공제 부정(원고=입주대표회의≠사업자), (5)채권양도 해지 통지 효력 부정(민법§452② 양수인 동의 없이 철회 불가), (6)1년차 하자 제척기간 도과 주장 배척(간접사실 추인), (7)에폭시 두께 하자 제외"
  }
}

outpath = os.path.join('structured_v2', 'P048_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p048, f, ensure_ascii=False, indent=2)
print(f'P048 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
