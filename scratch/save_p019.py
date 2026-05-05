import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P019",
    "case_no": "2016가합563722",
    "case_name": "손해배상(기)",
    "project_name": "송도롯데캐슬아파트",
    "location": "인천 연수구 송도과학로27번길 70(송도동)",
    "total_units": 643,
    "total_buildings": 6,
    "use_approval_date": "2012-10-25",
    "lawsuit_date": "2016-10-24",
    "judgment_date": "2022-04-29",
    "court_name": "서울중앙지방법원",
    "court_division": "제34민사부"
  },
  "parties": [
    {
      "party_name": "송도롯데캐슬아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "김영진",
      "law_firm": "법무법인 황해",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9501
    },
    {
      "party_name": "송도국제화복합단지개발 주식회사",
      "party_role": "피고_분양사",
      "representative": "장현근",
      "law_firm": "변호사 손동각",
      "construction_scope": "분양자(구 집합건물법 제9조)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 민주",
      "construction_scope": "신축공사 도급 시공사",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증보험",
      "representative": "김선덕",
      "law_firm": "법무법인 민주",
      "construction_scope": "하자보수보증계약 보증인(1~10년차)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "외벽건식석재변경시공",
      "work_type_major": "마감",
      "work_type_detail": "단지내 아파트 및 부대복리시설 외벽 건식석재공사 변경시공(꽂임촉→에폭시) - 시공비차액 12,238,296원",
      "location_category": "공용부분",
      "location_sub": "외벽",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "하자 인정하되, 중요하지 않은 하자 + 보수비 과다(철거재시공 1,513,779,821원 vs 차액 12,238,296원, 123배 차이). 시공비 차액으로 산정",
        "secondary_causes": ["8년6개월 경과 후 탈락·이격 미발생 확인"],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "층이음균열충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "각 동 외벽/옥탑 층이음 균열(공용3-2, 6-2) - 0.3mm 미만도 충전식 보수 적용(166,246,800+8,851,900원)",
      "location_category": "공용부분",
      "location_sub": "외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건설감정실무: 균열폭 무관 충전식 보수. 발코니 확장 합법화(2005)로 외기유입·누수 위험 증대. 표면처리로 근본보수 불가",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "바닥타일시공불량",
      "work_type_major": "마감",
      "work_type_detail": "각 동 E/V홀·계단실 바닥 타일 시공불량(공용44) + 경로당·보육시설 타일(공용133) - 시공비차액 18,760,394+423,235원으로 감액, 선보수비 2,634,500원 제외",
      "location_category": "공용부분",
      "location_sub": "계단실/복리시설",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "중요하지 않은 하자+보수비 과다 → 시공비 차액으로 산정. 선보수비(공용44-5) 증거부족 제외",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "지하주차장방수변경시공",
      "work_type_major": "방수",
      "work_type_detail": "지하주차장 벽체·바닥·기둥 방수 변경시공(공용66) + 부대복리시설 액체방수 두께 부족(공용125)",
      "location_category": "공용부분",
      "location_sub": "지하주차장/복리시설",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "최소두께 기준(바닥10mm, 벽6mm) 참조 하자 인정. 노무비 100% 적용. 1999년 두께규정 삭제는 현실적 이유, 성능무관 아님",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "스프링클러헤드",
      "work_type_major": "소방",
      "work_type_detail": "지하주차장 스프링클러 헤드 설치불량(공용74) - 살수장애 관련 원고 주장 84,376,600원 배척, 감정인 이원구 6,382,039원 인정",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "3년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "NFSC103 제10조 제8항 예외규정(보 55cm 초과+헤드 55cm 이하) 적용 → 원고 주장 배척. 감정인 이원구 결과 채택",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "건설폐기물미처리",
      "work_type_major": "기타",
      "work_type_detail": "각 동 지하 PIT 내부 건설폐기물 미처리(공용80) 37,243,000원 - 잉여자재 포함 여부 무관, 전액 인정",
      "location_category": "공용부분",
      "location_sub": "지하PIT",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공시점 모든 건축자재 반출 의무. 잉여자재 보관 합의 증거 없음. 감정인 현장조사시 건설폐기물 산재 확인",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "01292012-201-0002601", "period": "2012.10.30~2013.10.30", "amount": 573101978, "year": "1년차"},
    {"bond_no": "01292012-201-0002602", "period": "2012.10.30~2014.10.30", "amount": 1432754946, "year": "2년차"},
    {"bond_no": "01292012-201-0002603", "period": "2012.10.30~2015.10.30", "amount": 1146203959, "year": "3년차"},
    {"bond_no": "01292012-201-0002604", "period": "2012.10.30~2016.10.30", "amount": 859652967, "year": "4년차"},
    {"bond_no": "01292012-201-0002605", "period": "2012.10.30~2017.10.30", "amount": 859652967, "year": "5년차"},
    {"bond_no": "01292012-201-0002606", "period": "2012.10.30~2022.10.30", "amount": 859652967, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "송도국제화복합단지개발 주식회사",
      "area_type": "분양자(구집합건물법§9) - 채권양도세대(611.5세대, 95.01%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1134819615,
      "repair_cost_adjusted": 907855692,
      "joint_liability_amount": None,
      "final_liability_amount": 907855692
    },
    {
      "responsible_party": "롯데건설 주식회사",
      "area_type": "시공사(채권자대위) - 부가세 공제 후",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1134819615,
      "repair_cost_adjusted": 907855692,
      "joint_liability_amount": None,
      "final_liability_amount": 833939733
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "1~10년차 하자보수보증(사용검사후)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 634743833,
      "repair_cost_adjusted": 507795065,
      "joint_liability_amount": 484881599,
      "final_liability_amount": 507795065
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "37-67",
    "extraction_confidence": "medium",
    "extraction_notes": "분양자 송도국제화복합단지개발 무자력 인정(부채94,479,541,304원/자산94,779,541,304원). 채권자대위권에 의한 롯데건설 청구. 초과청구분(2,419,908,592원) 각하(당사자적격 부재). 부가가치세 공제(국민주택규모 초과 89.56%분: 73,915,959원 공제). 4차 채권양도통지(2019.10.22). 책임제한 80%. 연12% 지연이율. 감정인 양동권/이원구. OCR 노이즈 심한 별지(37~67p) 대부분 테이블 데이터 손상."
  }
}

outpath = os.path.join('structured_v2', 'P019_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
