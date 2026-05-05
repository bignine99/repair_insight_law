import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p032 = {
  "project": {
    "project_id": "P032",
    "case_no": "2017가합580083",
    "case_name": "손해배상(기)",
    "project_name": "내포롯데캐슬아파트",
    "location": "충남 홍성군 홍북면 신대로 34",
    "total_units": 885,
    "total_buildings": None,
    "use_approval_date": "2012-12-04",
    "lawsuit_date": "2017-11-27",
    "judgment_date": "2019-07-11",
    "court_name": "서울중앙지방법원",
    "court_division": "제47민사부"
  },
  "parties": [
    {
      "party_name": "내포롯데캐슬아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "윤태호",
      "law_firm": "변호사 김남식, 신미연, 신민경, 유희주, 박세영",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9588
    },
    {
      "party_name": "충청남도개발공사",
      "party_role": "피고_시행사(공동분양)",
      "representative": "강익재",
      "law_firm": "법무법인(유한) 로고스",
      "construction_scope": "시행사=분양자. 아파트 신축하여 분양",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시행시공사(공동분양+시공)",
      "representative": "하석주",
      "law_firm": "법무법인(유한) 로고스",
      "construction_scope": "공동분양 시행사+시공사. 개발공사와 공동분양",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증공사",
      "representative": "이재광",
      "law_firm": "법무법인(유한) 로고스",
      "construction_scope": "하자보수보증(1~10년차, 6개 보증서)",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "트렌치구배불량_불인정",
      "work_type_major": "마감",
      "work_type_detail": "[공용47] 지하주차장 바닥 트렌치 구배불량/물고임 → 감정인: 구배 확보 불가능 부위, 잔습 수준→배수지장 없음→하자 불인정",
      "location_category": "공용부분",
      "location_sub": "지하주차장 트렌치",
      "defect_type": "부실시공",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "감정인 의견: 구배 확보 불가능 부위, 배수 지장 없는 잔습 수준→하자 미인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "조적벽체마감누락_불인정",
      "work_type_major": "마감",
      "work_type_detail": "[공용117] 각동 계단실·E/V홀 AD,PD,EPS 내부 조적벽체 마감 누락 → 설계도서에 별도지시 없음. 모르타르 15.37mm 시공(표준 15mm 이상)→하자 불인정",
      "location_category": "공용부분",
      "location_sub": "계단실·E/V홀",
      "defect_type": "미시공",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도서에 조적벽체 마감 별도지시 없음. 외벽벽돌쌓기 부분 시멘트모르타르 상부까지 밀실 시공→해충·취기 미발생→감정인 의견 존중",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "무두못코킹_불인정",
      "work_type_major": "방수",
      "work_type_detail": "[공용124] 옥상 경사지붕 무두못 수밀코킹 미시공 → 감정인: 못은 패스너 종류 아님→하자 불인정. 2006 표준시방서에 실란트 규정 없음",
      "location_category": "공용부분",
      "location_sub": "옥상 경사지붕",
      "defect_type": "미시공",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "못≠패스너(감정인 의견). 건축공사표준시방서(2006)에 실란트 규정 없음→하자 판정 불가",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "벽타일뒤채움100%",
      "work_type_major": "마감",
      "work_type_detail": "[전유60] 세대 욕실 벽타일 뒤채움 부족 → 대한건축학회 기준 80% 이상이나, 공극 발생 시 모르타르 보충 의무→100% 기준 증액 인정(665,662,301원)",
      "location_category": "전유부분",
      "location_sub": "세대 욕실",
      "defect_type": "부실시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축기술지침: 뒷채움 80% 이상은 최소기준. 공극 발생 시 보충 의무→100% 기준 산정이 타당. 들뜸·처짐·탈락 우려",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "소화전함재질_불인정",
      "work_type_major": "기계",
      "work_type_detail": "[공용178] 옥내 소화전함 재질 상이시공(스테인레스1.5mm→아연도강판1.2mm+도장) → 시공방법 일부변경으로 볼 여지, 추정적 승낙→하자 불인정",
      "location_category": "공용부분",
      "location_sub": "옥내 소화전함",
      "defect_type": "변경시공",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "시공여건에 따른 전체시공방법 일부변경. 도장비용 과도하지 않아 구분소유자 추정적 승낙 인정→하자 불인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "층간균열충전식공법",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1] 각동 외벽 균열 보수방법: 피고 주장(0.3mm미만=표면처리) 배척→건설감정실무(2016)에 따라 충전식 공법 적용. 층간균열은 중요 하자, 장기간 방치 시 빗물침투→철근부식→내구력 감소",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건설감정실무(2016): 외부 층간균열→충전식 보수방법 명시. 표면처리=표면만 은폐, 균열진행·재발위험 존재→충전식 적용 타당",
        "secondary_causes": ["대법원 2012.1.12. 2009다84608"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "액체방수1종2종",
      "work_type_major": "방수",
      "work_type_detail": "[공용156~163, 전유57~59] 방수층 설계도서 '액체방수 1층, 2층'=1999 표준시방서의 1종, 2종 의미→인정. 다만 2013 표준시방서 두께 4mm, 감정인 의견(두께≠방수성능 비례)→증액 불인정",
      "location_category": "공용+전유",
      "location_sub": "방수층 전반",
      "defect_type": "부실시공",
      "warranty_year": "3년차~10년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "사용승인도면 '액체방수 1종' 기재→1999 표준시방서 기준. 다만 하자보수비는 감정인의 4mm 기준 보수방법 존중→증액 배척",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "퇴직공제부금_포함",
      "work_type_major": "간접비",
      "work_type_detail": "퇴직공제부금 포함 인정. 의무가입 아니나, 임의가입 인정+정책적 확산 목표→객관적 적정 공사비용에 포함",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "간접비",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건설근로자 퇴직공제제도 의무가입=최소한 저변확보 취지. 임의가입 폭넓게 인정. 의무가입자 아닌 이유만으로 제외 부당→적정 공사비용에 포함",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "미조사세대통계기법",
      "work_type_major": "기타",
      "work_type_detail": "885세대 중 750세대(84.74%) 현장조사 후 나머지 통계기법 적용→인정. 공동주택 유형적 하자에 합리적 범위 내 표본조사 허용",
      "location_category": "전유부분",
      "location_sub": "전체",
      "defect_type": "해당없음",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계·시공방법 동일, 전 세대 공통 유형적 하자→84.74% 표본 후 통계적 방법 현저히 불합리하지 않음→인정",
        "secondary_causes": ["대법원 2012.1.12. 2009다84608"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "제01292012-201-0002801호", "period": "사용검사일~1년", "amount": 377854554, "year": "1년차"},
    {"bond_no": "제01292012-201-0002802호", "period": "사용검사일~2년", "amount": 944636385, "year": "2년차"},
    {"bond_no": "제01292012-201-0002803호", "period": "사용검사일~3년", "amount": 755709108, "year": "3년차"},
    {"bond_no": "제01292012-201-0002804호", "period": "사용검사일~4년", "amount": 566781831, "year": "4년차"},
    {"bond_no": "제01292012-201-0002805호", "period": "사용검사일~5년", "amount": 566781831, "year": "5년차"},
    {"bond_no": "제01292012-201-0002806호", "period": "사용검사일~10년", "amount": 566781831, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "충청남도개발공사+롯데건설(공동)",
      "area_type": "공동분양자+시공사. 구 집합건물법§9 분양자 법정책임(10년 소멸시효)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2275715462,
      "repair_cost_adjusted": 1706786596,
      "joint_liability_amount": None,
      "final_liability_amount": 1706786596
    },
    {
      "responsible_party": "주택도시보증공사(공동+단독)",
      "area_type": "보증보험. 공동584,312,473원+단독20,767,961원",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 605080434,
      "joint_liability_amount": 584312473,
      "final_liability_amount": 605080434
    }
  ],
  "metadata": {
    "total_defect_items_found": 9,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 하자목록별 보수비 집계표), 별지2(전유부분 하자목록별 집계표), 별지3(전유부분 세대별 하자보수비 합계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)충청남도개발공사(시행)+롯데건설(공동분양+시공) 공동책임. (2)벽타일 뒤채움 100% 기준 증액(665,662,301원). (3)층간균열 충전식 공법 적용(표면처리 배척). (4)퇴직공제부금 포함. (5)액체방수 1종/2종 인정, 증액은 불인정(4mm 기준). (6)미조사 세대 통계기법(84.74% 표본) 인정. (7)소멸시효: 구 집합건물법§9 법정책임→민법 10년 시효→5년 상사시효 항변 배척. (8)사용검사 전 하자 책임제한도 동일(75%). (9)하자담보책임기간 내 발생 추정 인정(간접사실 증명). (10)4차 채권양도(543+296+9+1=849세대). 감정인 이종서. 책임제한 75%."
  }
}

outpath = os.path.join('structured_v2', 'P032_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p032, f, ensure_ascii=False, indent=2)
print(f'P032 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
