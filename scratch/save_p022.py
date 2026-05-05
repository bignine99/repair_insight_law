import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p022 = {
  "project": {
    "project_id": "P022",
    "case_no": "2017가합15848",
    "case_name": "하자보수금 등",
    "project_name": "기흥역롯데캐슬스카이아파트",
    "location": "용인시 기흥구 중부대로 375(신갈동)",
    "total_units": 625,
    "total_buildings": 3,
    "use_approval_date": "2014-12-23",
    "lawsuit_date": "2017-04-07",
    "judgment_date": "2019-10-18",
    "court_name": "서울중앙지방법원",
    "court_division": "제27민사부"
  },
  "parties": [
    {
      "party_name": "기흥역롯데캐슬스카이 입주자대표회의",
      "party_role": "원고",
      "representative": "강현구",
      "law_firm": "법무법인(유한) 영진",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9552
    },
    {
      "party_name": "주식회사 제이엘유나이티드1",
      "party_role": "피고_시행사",
      "representative": "전은수",
      "law_firm": "법무법인 민주",
      "construction_scope": "시행사(분양자, 관리형토지신탁→하나다을신탁)",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 민주",
      "construction_scope": "시공사(채권자대위 피고, 시행사 무자력)",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증보험",
      "representative": "김선덕",
      "law_firm": "법무법인 민주",
      "construction_scope": "하자보수보증계약 보증인(1~10년차)",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "층간균열충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용11/14] 계단실·복도 벽체 건식 균열, 외부 벽체 균열 중 0.3mm 미만 층간균열 → 충전식 공법 적용(9,766,562+59,160,588원)",
      "location_category": "공용부분",
      "location_sub": "계단실/외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건설감정실무 2016: 층간이음 균열은 폭 무관 충전식 적용. 외부균열→빗물침투→철근부식→내구력감소",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "헬리포트기준",
      "work_type_major": "소방",
      "work_type_detail": "[공용167] 헬리포트 설치기준 미준수, 오시공 → 2009 개정 건축법 적용시 헬리콥터 구조공간 기준 충족 → 하자 불인정",
      "location_category": "공용부분",
      "location_sub": "옥상",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "개정 건축법 시행령(2009.7.16)에 의해 헬리포트 또는 구조공간 선택적 설치 가능. 현재 기준 충족",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "빌트인가전불량",
      "work_type_major": "기타",
      "work_type_detail": "[전유56/57/59/60/70] 빌트인 가전제품(가스렌지26, 음식물처리기10, 주방TV10, 빨래건조대13, 비데6세대) → 일부세대 발생 → 사용과실 가능성 → 하자 불인정",
      "location_category": "전유부분",
      "location_sub": "각세대",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "전체 대비 극히 일부 세대에서만 발생 → 사용상 과실 가능성 배제 불가",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "창호결로곰팡이",
      "work_type_major": "단열",
      "work_type_detail": "[전유9/47/48] 창호결로·샤시곰팡이, 외벽·발코니 결로 → 접합부 밀실불량 원인 인정. 코킹 재시공 비용 18,079,529원만 인정(단열필름 비용 배제)",
      "location_category": "전유부분",
      "location_sub": "세대 창호/외벽/발코니",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "시공상 잘못 인정. 다만 창호결로 보수방법: 코킹 제거·재시공으로 충분 → 단열필름 비용 배제",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "방화문처짐균열",
      "work_type_major": "마감",
      "work_type_detail": "[공용26/28/34, 전유2] 방화문 파손/불량/처짐/이격 → 설치 시 외력·처짐 존재 인정. 일부 사용확대 가능성은 감액 사유로 참작",
      "location_category": "공용+전유",
      "location_sub": "EPS실/계단실/현관",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "설치 당시 외력·처짐 존재. 입주자 사용확대 가능성은 감액 사유로만 참작",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "특별피난계단방화문유효폭",
      "work_type_major": "소방",
      "work_type_detail": "[추가2차12] 특별피난계단 방화문 유효폭 변경시공 → 900mm 기준 대비 40~60mm 부족(6%)이나 대피기능 지장 없음 → 하자 불인정",
      "location_category": "공용부분",
      "location_sub": "계단실",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "유효너비 시작/끝점 기준 불명확. 부족분 6%에 불과. 대피 기능상 지장 없음",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "01292014-201-0004001", "period": "사용검사일~1년", "amount": 835583548, "year": "1년차"},
    {"bond_no": "01292014-201-0004002", "period": "사용검사일~2년", "amount": 835583545, "year": "2년차"},
    {"bond_no": "01292014-201-0004003", "period": "사용검사일~3년", "amount": 1253375317, "year": "3년차"},
    {"bond_no": "01292014-201-0004004", "period": "사용검사일~5년", "amount": 626687658, "year": "5년차"},
    {"bond_no": "01292014-201-0004005", "period": "사용검사일~10년", "amount": 626687658, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "주식회사 제이엘유나이티드1 + 롯데건설 주식회사 (공동)",
      "area_type": "시행사+시공사(채권자대위) - 채권양도 597/625세대(95.52%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 793725428,
      "repair_cost_adjusted": 674666613,
      "joint_liability_amount": 674666613,
      "final_liability_amount": 674666613
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "1~10년차 하자보수보증",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 765186335,
      "repair_cost_adjusted": 650408382,
      "joint_liability_amount": 627127813,
      "final_liability_amount": 650408382
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "25-47",
    "extraction_confidence": "high",
    "extraction_notes": "시행사 제이엘유나이티드1 무자력(2016년 이후 법인세 미납, 매출 405만원) → 채권자대위권 행사. 초과청구 1,002,075,658원 각하(피보전채권 범위 초과). 개정 집합건물법§9③ 적용 불가(2012.9 분양→시행일2013.6.19 이전). 퇴직공제부금 하자보수비 포함 인정. 1년차 하자종결확인서 배척(전문지식 부재 추정). 4년차 하자는 5년 보증계약에서 보장. 책임제한 85%. 연12% 지연이율. 감정인 김대련. 보조참가인: 대한전선, 환웅전기."
  }
}

outpath = os.path.join('structured_v2', 'P022_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p022, f, ensure_ascii=False, indent=2)
print(f'P022 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
