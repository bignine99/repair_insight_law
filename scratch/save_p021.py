import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

# P021
p021 = {
  "project": {
    "project_id": "P021",
    "case_no": "2017가합12441",
    "case_name": "하자보수금 등 청구",
    "project_name": "호수마을이편한세상아파트",
    "location": "김포시 김포한강5로 385(구래동)",
    "total_units": 1167,
    "total_buildings": None,
    "use_approval_date": "2013-02-26",
    "lawsuit_date": "2017-03-09",
    "judgment_date": "2018-11-14",
    "court_name": "수원지방법원",
    "court_division": "제12민사부"
  },
  "parties": [
    {
      "party_name": "호수마을이편한세상아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "이상호",
      "law_firm": "법무법인 로원",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.8740
    },
    {
      "party_name": "경기도시공사",
      "party_role": "피고_사업주체",
      "representative": "김용학",
      "law_firm": "법무법인 화인",
      "construction_scope": "사업주체(분양자, 집합건물법§9)",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "대림산업 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "강영국, 김한기",
      "law_firm": "법무법인 우면",
      "construction_scope": "시공사(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "승강기PIT보호몰탈",
      "work_type_major": "방수",
      "work_type_detail": "[공용2-6-1] 승강기 지하PIT 벽체 액체방수 후 보호몰탈 미시공 - 15mm→6mm 두께 감액 인정(13,131,938→12,542,987원)",
      "location_category": "공용부분",
      "location_sub": "승강기PIT",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "방수층 보호몰탈 두께 사용승인도서 미명시. 6mm로도 보호역할 충분 → 감액 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "스프링클러살수장애",
      "work_type_major": "소방",
      "work_type_detail": "[공용2-13-1] 지하주차장 천장 스프링클러헤드 살수장애 오시공 - 동파 우려 배제 불가 → 드라이펜던트 보수비(20,780,445원) 인정",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "지하주차장 동파 우려 배제 불가 → 감정인 판단(하향식 드라이펜던트) 합리적",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "조경수고사",
      "work_type_major": "조경",
      "work_type_detail": "[공용9-9-1] 단지내 조경 고사 - 사용검사 2년 내 고사 발생 사실 인정(갑 제12호증)",
      "location_category": "공용부분",
      "location_sub": "단지",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "하자담보책임기간(2년) 내 고사 발생 확인. 피고 주장 배척",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "층간균열충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용11-10-3/10/16] 외벽·옥탑·계단실 벽체 층간균열 - 0.3mm 미만도 충전식 보수 적용",
      "location_category": "공용부분",
      "location_sub": "외벽/옥탑/계단실",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "외부균열→빗물유입→철근부식→내구성저하. 안전과 직결 → 충전식 보수 타당",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "방화문도어체크",
      "work_type_major": "소방",
      "work_type_detail": "[전유1-6-1] 대피공간 갑종방화문 도어체크 미부착 - 법령상 자동닫힘 구조 의무 → 하자 인정",
      "location_category": "전유부분",
      "location_sub": "대피공간",
      "defect_type": "미시공",
      "warranty_year": "4년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "방화문은 닫힌 상태 유지/자동닫힘 구조 의무(관련 규정). 승인도면 미명시 무관",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "발코니결로곰팡이",
      "work_type_major": "단열",
      "work_type_detail": "[전유5-4-4-1/2] 발코니 벽체·천장 곰팡이/결로 발생 - 공사상 잘못 배제 불가 → 하자 인정",
      "location_category": "전유부분",
      "location_sub": "발코니",
      "defect_type": "부실시공",
      "warranty_year": "4년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "결로가 오로지 사용관리 잘못이라 단정 불가. 시공상 잘못 가능성 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "경기도시공사",
      "area_type": "사업주체(분양자) - 채권양도 1,020세대(87.40%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1307510393,
      "repair_cost_adjusted": 980632788,
      "joint_liability_amount": None,
      "final_liability_amount": 980632788
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "12-40",
    "extraction_confidence": "high",
    "extraction_notes": "피고 경기도시공사(사업주체/분양자). 시공사 대림산업은 피고보조참가인(별도 판결대상 아님). 9차에 걸친 채권양도(42+487+225+135+71+17+41+1+1=1,020세대). 기판력 항변 배척(하자 내용별 별개 소송물). 전유1-12-1 감정수정 22,478,057원 감액 반영. 전유3-1-1-1 중복 79세대 중 5세대 비양도세대 제외 후 281,679원 공제. 책임제한 75%. 연15% 지연이율. 감정인 유규한."
  }
}

outpath = os.path.join('structured_v2', 'P021_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p021, f, ensure_ascii=False, indent=2)
print(f'P021 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
