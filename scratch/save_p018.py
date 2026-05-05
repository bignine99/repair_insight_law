import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P018",
    "case_no": "2016가합546246",
    "case_name": "하자보수에 갈음하는 손해배상",
    "project_name": "한밭자이아파트",
    "location": "대전 동구 대전로 935(삼성동)",
    "total_units": 1063,
    "total_buildings": 13,
    "use_approval_date": "2006-08-21",
    "lawsuit_date": "2016-08-17",
    "judgment_date": "2018-05-02",
    "court_name": "서울중앙지방법원",
    "court_division": "제36민사부"
  },
  "parties": [
    {
      "party_name": "한밭자이아파트입주자대표회의",
      "party_role": "원고",
      "representative": "배흥진",
      "law_firm": "변호사 김남식 외",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.8526
    },
    {
      "party_name": "주식회사 한국토지신탁",
      "party_role": "피고_시행사",
      "representative": "김두석, 차정훈",
      "law_firm": "법무법인 화인",
      "construction_scope": "시행사(토지신탁)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "지에스건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "허창수, 임병용",
      "law_firm": "법무법인 화인",
      "construction_scope": "신축공사 도급 시공·분양자",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    },
    {
      "party_name": "서울보증보험 주식회사",
      "party_role": "피고_보증보험",
      "representative": "최종구",
      "law_firm": "법무법인 화인",
      "construction_scope": "하자보수보증계약 보증인(1~10년차)",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "층이음균열",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "각 동 외벽 층 이음 균열(공용1-1-1,1-1-4) - 충전식 균열보수 인정",
      "location_category": "공용부분",
      "location_sub": "외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "시공조인트 불가피성 인정하나, 품질관리 소홀 시 벌어짐 발생. 감정인: 시공상 잘못 50% 존재 회신. 건설감정실무 기준 충전식 보수 적용",
        "secondary_causes": ["콘크리트 특성 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "조경수고사",
      "work_type_major": "조경",
      "work_type_detail": "조경수 고사 및 미식재(공용8-9,10-15)",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "미시공",
      "warranty_year": "2년차/사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "유지관리 주의의무 소홀 증거 부족. 시공상 잘못 인정",
        "secondary_causes": ["유지관리 부실 확대 가능 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "액체방수두께",
      "work_type_major": "방수",
      "work_type_detail": "액체방수 두께 부족(공용11-1, 전유11-1,11-3,11-4) - 전부 하자 제외",
      "location_category": "공용부분/전유부분",
      "location_sub": "욕실/옥상/발코니",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "1999년 건축공사 표준시방서 두께 기준 삭제(성능기준 채택). 설계도면에도 두께 미지정. 기능상 결함 미발견. 누수 경미 → 하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "싱크대하부벽체",
      "work_type_major": "마감",
      "work_type_detail": "싱크대 하부 벽체 마감 미시공(전유10-2-2) 176,299,357원 제외",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "설계도면 미표기 = 시공 불요 의미. 외부 비노출 부위. 기능상·안전상·미관상 지장 없음",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "욕실거울부식",
      "work_type_major": "마감",
      "work_type_detail": "세대 욕실 거울 부식 및 변색(전유9-1) 보수비 감액(24,573,906→14,743,820원)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "부실시공",
      "warranty_year": "1년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "하자 인정(부식·변색 심각), 보수방법 감액(화장경 설치→유리끼우기 노임 적용)",
        "secondary_causes": ["유지관리 부실 확대 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "빌트인가전",
      "work_type_major": "설비",
      "work_type_detail": "빌트인 가전제품 하자(전유8-2,8-3,8-11,8-17)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "빌트인 방식 전유부분과 일체화 → 하자담보책임 포함. 다수 세대 광범위 발생. 제조사 A/S는 별개 법률관계",
        "secondary_causes": ["유지관리 부실 확대 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "배관구배불량선보수",
      "work_type_major": "설비",
      "work_type_detail": "단지 내 배관 구배불량 및 파손(공용9-21) 선보수비 2,607,000원 감액",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "원보수 인정, 선보수(나무뿌리 제거 2,607,000원)는 담보책임기간 후 시행·증거 부족으로 제외",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "엘리베이터홀모르타르",
      "work_type_major": "마감",
      "work_type_detail": "각 동 E/V홀 및 계단실 벽체 시멘트 몰탈 누락/수지미장 변경시공(공용11-3)",
      "location_category": "공용부분",
      "location_sub": "계단실",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "사용승인도면에 시멘트 모르타르 명시. 수지미장 모르타르가 모든 면에서 우수하다 단정 불가. 시공비 차액 감정결과 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "지하주차장신축줄눈",
      "work_type_major": "마감",
      "work_type_detail": "지하주차장 바닥 신축줄눈 상이시공(공용11-10) 간격·깊이 모두 감정결과대로",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "미장공사편 3.0m×3.0m 간격기준 적용. 깊이 50mm 표준품셈 기준 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "137-023-200600007585", "period": "2006.8.23~2007.8.22", "amount": 831290400, "year": "1년차"},
    {"bond_no": "137-023-200600007586", "period": "2006.8.23~2008.8.22", "amount": 831290400, "year": "2년차"},
    {"bond_no": "137-023-200600007587", "period": "2006.8.23~2009.8.22", "amount": 1246935600, "year": "3년차"},
    {"bond_no": "137-023-200600007588", "period": "2006.8.23~2011.8.22", "amount": 623467800, "year": "5년차"},
    {"bond_no": "137-023-200600007589", "period": "2006.8.23~2016.8.22", "amount": 623467800, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "지에스건설 주식회사",
      "area_type": "공용부분(채권양도비율85.26%)+전유부분(901세대)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2021440044,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": 1212864026
    },
    {
      "responsible_party": "서울보증보험 주식회사",
      "area_type": "1~10년차 하자(공용+전유)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 1099668995,
      "repair_cost_adjusted": None,
      "joint_liability_amount": 567902338,
      "final_liability_amount": 659801397
    }
  ],
  "metadata": {
    "total_defect_items_found": 9,
    "has_appendix_table": True,
    "appendix_pages": "42-48",
    "extraction_confidence": "high",
    "extraction_notes": "한국토지신탁(시행사) 하자담보책임 부인(분양주체=GS건설 판시). GS건설 단독 분양자 인정. 서울보증보험 하자보수보증금 공동책임(채권양도세대분 567,902,338원)+단독책임(91,899,059원). 하자종결합의(2010/2013년) 효력 부인(작업완료확인서 부재/유보). 1~5년차 하자 담보책임기간 내 발생 추정(간접사실 입증법리). 액체방수 두께 전항목 제외(1999~2013년 두께기준 부재기간). 싱크대 벽체 미시공 제외. 보증보험 소멸시효 부정(기산점=보증사고발생시). 책임제한 60%. 연15% 지연이율. 감정인 이영용."
  }
}

outpath = os.path.join('structured_v2', 'P018_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
