import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P017",
    "case_no": "2016가합528309",
    "case_name": "손해배상(건)",
    "project_name": "평거휴먼시아4단지아파트",
    "location": "진주시 새평거로 75(평거동)",
    "total_units": 706,
    "total_buildings": 13,
    "use_approval_date": "2011-09-21",
    "lawsuit_date": "2016-05-18",
    "judgment_date": "2019-08-23",
    "court_name": "서울중앙지방법원",
    "court_division": "제34민사부"
  },
  "parties": [
    {
      "party_name": "평거휴먼시아4단지 입주자대표회의",
      "party_role": "원고",
      "representative": "김진환",
      "law_firm": "법무법인 로직",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9781
    },
    {
      "party_name": "한국토지주택공사",
      "party_role": "피고_시행사",
      "representative": "변창흠",
      "law_firm": "변호사 김준엽",
      "construction_scope": "아파트 신축공사 시행사·도급인·분양자",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 진명",
      "construction_scope": "건축, 토목, 기계설비공사 도급 시공",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "스프링클러배관",
      "work_type_major": "설비",
      "work_type_detail": "스프링클러 배관(동관M형) 설계불량 - 전 세대 배관 철거 후 동관L형 재시공(4,964,777,833원→동관처분 274,195,914원 공제)",
      "location_category": "공용부분",
      "location_sub": "세대내부/전체동",
      "defect_type": "설계불량",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "LH가 2004년 스프링클러 자재 설계기준을 동관M형(두께 0.89mm)으로 변경. 물 정체환경에서 공식부식 발생. 비누수세대에도 부식염 확인. 에어샌딩 갱생공법 부적정. 동관L형 재시공 인정",
        "secondary_causes": ["442세대 중 56세대 59건 누수", "누수세대 지속 증가", "퇴직공제부금 포함 인정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공용전18",
      "work_type_major": "설비",
      "work_type_detail": "지하주차장 소화전 설치로 인한 주행로(6m) 폭 부족시공",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "법적 기준 6m 미달. 소화전 이전 설치 비용 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공용전24",
      "work_type_major": "마감",
      "work_type_detail": "계단실 및 E/V홀 무늬코트 상도 미시공",
      "location_category": "공용부분",
      "location_sub": "계단실",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "품질시험 합격(2011.4.8.), 감정인 견해 변경(객관적 자료 기반) → 하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용전29,68",
      "work_type_major": "마감",
      "work_type_detail": "지하 PIT층 및 지하주차장 트렌치 구배불량(물고임)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인이 퇴적물 적체 구간 제외, 순수 구배불량 구간만 하자 인정. 위생상·미관상 문제",
        "secondary_causes": ["관리상 과실 기여 가능성 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공용전48,후95등",
      "work_type_major": "조경",
      "work_type_detail": "단지 내 조경수 부족식재(미식재) 및 고사 등 12개 조경공사 관련 항목",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "미시공",
      "warranty_year": "사용승인전/2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "하자보수완료확인서는 조경수 고사 관련, 미식재까지 포괄하지 않음. 사용승인 사실만으로 미식재 부존재 단정 불가",
        "secondary_causes": ["유지관리 문제 기여 가능 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공용전62",
      "work_type_major": "마감",
      "work_type_detail": "지하 PIT층 창호 방충망 변경시공",
      "location_category": "공용부분",
      "location_sub": "지하",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "표준상세도 '1.6매쉬'는 매쉬 재료 두께 의미, 간격 아님 → 적법 시공 확인",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용전75",
      "work_type_major": "마감",
      "work_type_detail": "경로당/주민지원센터 천장 내 조적벽체 모르타르 미시공",
      "location_category": "공용부분",
      "location_sub": "부대시설",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "1층 단층건물로 오배수 배관 없어 해충/취기방지 해당 안 됨 → 하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용후30-3등",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "지붕층 내력벽체 균열 및 누수(0.3mm 이상 층간 건식균열) 등 6개 층이음 균열 항목",
      "location_category": "공용부분",
      "location_sub": "외벽/옥탑",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층간균열은 구조체 중요 하자. 충전식 균열보수 방법 적용 타당",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공용후47",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "지하주차장 바닥 균열(0.3mm 미만 포함 충전식 보수)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "균열",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "차량 이동 빈도 높아 표면처리 시 재발 우려. 무근콘크리트 균열은 충전식 보수 적절",
        "secondary_causes": ["유지관리/차량진동 기여 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "공기전6",
      "work_type_major": "설비",
      "work_type_detail": "지하주차장 스프링클러헤드 이격거리 부실시공(반경 60cm 공간 미확보)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "NFSC103 기준 살수장애물 하부 헤드 추가 설치 필요. 보수비 10,445,239원",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "전전5",
      "work_type_major": "마감",
      "work_type_detail": "주방 싱크대 하부 바닥 마루판 미시공(6개동만 인정, 에폭시 페인트 기준)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "7개동은 준공도면에 마감재 제외 표기 → 제외. 나머지 6개동은 지시 없어 하자. 에폭시 페인트 1회 시공 10,319,145원",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "전후22",
      "work_type_major": "마감",
      "work_type_detail": "단열시공 불량으로 인한 곰팡이 발생(거실/침실/발코니)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "결로",
      "warranty_year": "3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "발코니 단열재 미설계라도 결로방지 단열·환기방안 마련 의무. 환기는 근본해결 아님. 기능상·미관상 하자",
        "secondary_causes": ["사용·관리상 잘못 기여 가능 → 책임제한 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "전기전3",
      "work_type_major": "설비",
      "work_type_detail": "세대 천장 스프링클러 헤드 설치이격거리(2.6m) 부족시공",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "r2.6 제품으로 준공도면 일치 시공. 살수높이 고려 시 유효살수반경 2.6m 초과. 살수분포시험 미실시 → 하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "한국토지주택공사",
      "area_type": "공용부분(채권양도비율 97.81%)+전유부분(692세대-14국유세대 제외)+스프링클러(692세대)",
      "warranty_year": "전체(사용승인전+1~10년차)",
      "repair_cost_subtotal": 6537359025,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": 3654224389
    }
  ],
  "metadata": {
    "total_defect_items_found": 13,
    "has_appendix_table": True,
    "appendix_pages": "28-43",
    "extraction_confidence": "high",
    "extraction_notes": "LH(한국토지주택공사) 시행, 롯데건설 시공. 롯데건설 대위청구 각하(LH 무자력 미인정). 국유 14세대(군관사) 채권양도 무효(제1891부대장 처분권한 없음, 국방부 추인도 효력 불인정). 채권양도세대 692세대(97.81%), 3차에 걸쳐 양도. 책임제한 60%. 스프링클러 동관M형 설계불량이 최대 쟁점(4,690,581,919원-동관처분액). 퇴직공제부금 포함 적법성 상세 판시. 지연이율 연12%. 감정인 유윤옥(건축), 안무영(스프링클러). 사용검사전 하자비중 약 10%."
  }
}

outpath = os.path.join('structured_v2', 'P017_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
