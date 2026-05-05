import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p028 = {
  "project": {
    "project_id": "P028",
    "case_no": "2017가합546649",
    "case_name": "손해배상(기)등",
    "project_name": "거제자이아파트",
    "location": "거제시 해명로 52(수월동)",
    "total_units": 1196,
    "total_buildings": 15,
    "use_approval_date": "2008-12-26",
    "lawsuit_date": "2017-07-07",
    "judgment_date": "2019-06-26",
    "court_name": "서울중앙지방법원",
    "court_division": "제45민사부"
  },
  "parties": [
    {
      "party_name": "거제자이 입주자대표회의",
      "party_role": "원고",
      "representative": "김은실",
      "law_firm": "법무법인 일신",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9008
    },
    {
      "party_name": "대한토지신탁 주식회사",
      "party_role": "피고_분양자(신탁사)",
      "representative": "박성표",
      "law_firm": "법무법인(유한) 원",
      "construction_scope": "분양자(관리형토지신탁, 집합건물법§9)",
      "liability_ratio": 0.55,
      "area_assignment_ratio": None
    },
    {
      "party_name": "지에스건설 주식회사",
      "party_role": "피고_시공사(각하)",
      "representative": "허창수, 임병용",
      "law_firm": "법무법인(유한) 원",
      "construction_scope": "시공사(주위적: 직접책임 없음, 예비적: 대위→무자력 미증명→각하)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "서울보증보험 주식회사",
      "party_role": "피고_보증보험",
      "representative": "김상택",
      "law_firm": "법무법인 민주",
      "construction_scope": "하자보수보증(1~10년차)",
      "liability_ratio": 0.55,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "액체방수두께부족",
      "work_type_major": "방수",
      "work_type_detail": "[공용88/전유52] 액체방수 두께부족 → 1999년 시방서 개정(두께→성능 기준) 불구, 일정두께 없이 방수성능 불가. 현장시방서 기준 하자 인정. 최초 감정금액 유지",
      "location_category": "공용+전유",
      "location_sub": "욕실/지하/옥상",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "94년 시방서 두께규정→99년 성능기준 변경되었으나, 정상적 자재량 시공시 일정두께 확보 불가피. 현저히 부족→기능상 하자",
        "secondary_causes": ["2013년 4mm기준은 부착강도 측정 최소두께에 불과"],
        "liability_limit_applied": True,
        "liability_ratio": 0.55
      }
    },
    {
      "defect_id": "층간균열충전식보수",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용3] 층이음부 균열 0.3mm미만 포함→충전식 보수. 표면처리는 재발위험→부적절. 건설감정실무2016 기준",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층간균열은 구조체 하자로 중요. 표면처리→재발위험. 서울중앙지법 건설감정실무: 층간균열은 폭 불문 충전식",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.55
      }
    },
    {
      "defect_id": "수목고사",
      "work_type_major": "조경",
      "work_type_detail": "[공용51] 단지내 수목고사 128,591,698원 → 하자 인정. 다만 시공잘못+관리잘못 구별 어려움→책임제한에서 고려",
      "location_category": "공용부분",
      "location_sub": "단지 조경",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "생육지장 없으면 고사 진행 안됨→부실시공 추정. 하자보수종료확인서는 외견상 완료일 뿐 하자면제 아님",
        "secondary_causes": ["시공잘못+관리잘못 구별 어려움→책임제한 사유로 고려"],
        "liability_limit_applied": True,
        "liability_ratio": 0.55
      }
    },
    {
      "defect_id": "지하층결로_유지관리",
      "work_type_major": "단열",
      "work_type_detail": "[공용11] 지하층 결로 → 피고가 제습기 17대 지급. 감정인: 유지관리상 하자 판단→하자 제외",
      "location_category": "공용부분",
      "location_sub": "지하층",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "피고 제습기 지급→감정인도 유지관리상 하자 판단. 시공상 하자로 볼 사정 없음→제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "무늬코트상도미시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용79] 계단실 무늬코트 상도 미시공 → 성분분석 아크릴 미검출이나, 9년 경과후 검사. 현재 입자탈락 없음→하자 미인정",
      "location_category": "공용부분",
      "location_sub": "계단실",
      "defect_type": "미시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "사용검사후 약9년 경과 시점 감정→성분분석만으로 미시공 인정 부족. 입자탈락 등 기능문제 미발견→제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "시공사대위소송_각하",
      "work_type_major": "기타",
      "work_type_detail": "GS건설 대위소송→(주위적)시공사 직접 집합건물법 책임 없음, (예비적)분양자(대한토지신탁) 무자력 미증명→각하",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "DISMISSED",
      "cause_profile": {
        "primary_cause": "시공사는 분양자 아닌→직접 집합건물법 책임 없음. 대위: 분양자 무자력 미증명→부적법",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "신탁사하자면제약정_배척",
      "work_type_major": "기타",
      "work_type_detail": "대한토지신탁: 관리형신탁계약 특약(§11)으로 하자면제 주장→배척. 공급계약(§14)에서 수분양자 대 하자책임 명시. 신탁내부약정→수분양자 불적용",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "DISMISSED",
      "cause_profile": {
        "primary_cause": "공급계약서§14: 분양자(신탁사) 하자책임 명시. 신탁계약 특약은 내부약정→수분양자 적용 불가",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "100-000-200804484418", "period": "2008.12.29~2009.12.28(1년)", "amount": 1564952232, "year": "1년차"},
    {"bond_no": "100-000-200804512082", "period": "2008.12.29~2010.12.28(2년)", "amount": 1564952232, "year": "2년차"},
    {"bond_no": "100-000-200804483653", "period": "2008.12.29~2011.12.28(3년)", "amount": 2347428348, "year": "3년차"},
    {"bond_no": "100-000-200804483961", "period": "2008.12.29~2013.12.28(5년)", "amount": 1173714174, "year": "5년차"},
    {"bond_no": "100-000-200804484007", "period": "2008.12.29~2018.12.28(10년)", "amount": 1173714174, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "대한토지신탁",
      "area_type": "분양자 단독(신탁사). 공용(90.08%)+전유(1,081세대). 시공사 직접책임 없음",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2301807056,
      "repair_cost_adjusted": 1265993880,
      "joint_liability_amount": None,
      "final_liability_amount": 1265993880
    },
    {
      "responsible_party": "서울보증보험(공동+단독)",
      "area_type": "보증보험. 사용검사후 하자 1~10년차. 분양자와 공동524,043,151원 + 단독53,137,829원",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 577180980,
      "joint_liability_amount": 524043151,
      "final_liability_amount": 577180980
    }
  ],
  "metadata": {
    "total_defect_items_found": 7,
    "has_appendix_table": True,
    "appendix_pages": "별지1~4(제척기간도과세대, 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)관리형토지신탁사(대한토지신탁)=분양자→집합건물법§9 하자책임. 신탁계약 내부약정(하자면제)→수분양자 불적용. (2)시공사(GS건설) 직접 집합건물법 책임 없음+대위 무자력 미증명→각하. (3)12세대 제척기간 도과(10년 초과 채권양도통지)→부적법 각하. (4)보증보험 소멸시효: 보증사고일=하자발생일이 아닌 '불이행 시점'→시효 미완성. (5)퇴직공제부금: 하자보수비에 포함 타당. (6)선보수비용: 적정지출 확인 불가→제외. (7)빌트인 가전: 제조사 A/S와 별개로 시행사 담보책임 인정. 책임제한 55%. 감정인 김종윤."
  }
}

outpath = os.path.join('structured_v2', 'P028_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p028, f, ensure_ascii=False, indent=2)
print(f'P028 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
