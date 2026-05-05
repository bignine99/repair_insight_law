import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p023 = {
  "project": {
    "project_id": "P023",
    "case_no": "2017가합25874",
    "case_name": "손해배상(기)",
    "project_name": "광교자연앤힐스테이트아파트",
    "location": "수원시 영통구 도청로 65(이의동)",
    "total_units": 1764,
    "total_buildings": 18,
    "use_approval_date": "2012-11-29",
    "lawsuit_date": "2017-11-28",
    "judgment_date": "2020-07-08",
    "court_name": "수원지방법원",
    "court_division": "제12민사부"
  },
  "parties": [
    {
      "party_name": "광교자연앤힐스테이트 입주자대표회의",
      "party_role": "원고",
      "representative": "이오수",
      "law_firm": "법무법인(유한) 영진",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9580
    },
    {
      "party_name": "경기도시공사",
      "party_role": "피고_사업주체",
      "representative": "이헌욱",
      "law_firm": "법무법인(유한) 한결",
      "construction_scope": "사업주체(분양자, 구 집합건물법§9)",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "현대건설 주식회사",
      "party_role": "피고보조참가인_시공사1",
      "representative": "박동욱",
      "law_firm": "법무법인 우면",
      "construction_scope": "시공사1(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "신동아종합건설 주식회사",
      "party_role": "피고보조참가인_시공사2",
      "representative": "김장욱",
      "law_firm": "법무법인 우면",
      "construction_scope": "시공사2(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "이에스아이 주식회사",
      "party_role": "피고보조참가인_시공사3",
      "representative": "황근순, 정명숙",
      "law_firm": "법무법인 우면",
      "construction_scope": "시공사3(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 태영건설",
      "party_role": "피고보조참가인_시공사4",
      "representative": "윤석민, 이재규",
      "law_firm": "법무법인 우면",
      "construction_scope": "시공사4(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "계룡건설산업 주식회사",
      "party_role": "피고보조참가인_시공사5",
      "representative": "한승구",
      "law_firm": "법무법인 우면",
      "construction_scope": "시공사5(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "조경수미식재고사",
      "work_type_major": "조경",
      "work_type_detail": "[공용94/225] 단지내 조경수 미식재(384,838,772원)+고사(63,731,066원). 미식재에서 추가대체식재비 214,666,931원 공제→170,171,841원 인정",
      "location_category": "공용부분",
      "location_sub": "단지",
      "defect_type": "미시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "사용승인도면 기준 미식재 확인. 고사목: 시공원인 내재→하자담보기간 내 발생 추인. 조경 보수종료합의서 이후에도 다수 고사목 확인",
        "secondary_causes": ["관리부주의 가능성은 책임제한에서 참작"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "바닥타일접착강도",
      "work_type_major": "마감",
      "work_type_detail": "[추가1] 각동 ELEV.홀 바닥타일 접착강도 부족 - 6곳 시험 중 3곳 미달이나, 600㎡당 1장 시험 기준 미충족(23장 필요/6장 시행) → 하자 불인정",
      "location_category": "공용부분",
      "location_sub": "엘리베이터홀",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "표준시방서 시험방법(600㎡당 1장) 미충족. 6장 중 3장 적합. 절단면 시험≠타일 1장 전체 접착강도. 입증 부족",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "액체방수두께부족",
      "work_type_major": "방수",
      "work_type_detail": "[전유3] 욕실·발코니 바닥·벽체 액체방수 두께 부족시공(욕실바닥20mm/발코니10mm/벽체7mm 기준 미달). 노무비 포함 차액 인정",
      "location_category": "전유부분",
      "location_sub": "욕실/발코니",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "사용승인도면 명시 두께 미달=하자. 1999 표준시방서 두께기준 삭제 이유는 측정곤란(성능무관 아님). 자재량 증가→노무비 증가 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "싱크대하부바닥미시공",
      "work_type_major": "마감",
      "work_type_detail": "[전유23] 주방싱크대 하부 바닥 온돌마루 마감 미시공 → 공급안내문에 마감재 미설치 공고 확인 → 하자 제외",
      "location_category": "전유부분",
      "location_sub": "주방",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "공급안내문에 시공선후관계상 주방가구 하부 마감재 미설치 공고. 2016 건설감정실무지침은 시공 이후 기준이므로 소급 적용 불가",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "빌트인가전불량",
      "work_type_major": "기타",
      "work_type_detail": "[전유61~66/81~83] 비디오폰·홈네트워크·렌지후드·오븐·에어컨 등 빌트인 가전제품 → 분양계약상 하자담보책임 대상 인정. 제조물책임과 별개",
      "location_category": "전유부분",
      "location_sub": "각세대",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "빌트인 방식으로 분양 인도 → 분양계약상 하자담보책임 미침. 비디오폰은 107세대 공통 발생. 제조사 A/S는 별개",
        "secondary_causes": ["내구기간 경과·사용과실 경합 가능 → 책임제한 참작"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "거울변색철거재시공",
      "work_type_major": "마감",
      "work_type_detail": "[전유94] 욕실 거울 변색·오염·파손 → 습기 노출 특성 고려 시공 필요. 가장자리 몰딩 비용 불인정, 철거 후 재시공 비용 인정",
      "location_category": "전유부분",
      "location_sub": "욕실",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "변색 정도가 일반적 관리 부실 정도 초과. 가장자리 몰딩 보수 후에도 부식 확대 예상 → 철거 재시공 인정",
        "secondary_causes": ["사용과실 경합 가능 → 책임제한 참작"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "경기도시공사",
      "area_type": "사업주체(분양자) - 채권양도 1,690/1,764세대(95.80%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 4700736145,
      "repair_cost_adjusted": 3290515301,
      "joint_liability_amount": None,
      "final_liability_amount": 3290515301
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "25-60",
    "extraction_confidence": "high",
    "extraction_notes": "피고 경기도시공사(사업주체). 시공사 5개사(현대건설/신동아/이에스아이/태영/계룡)는 모두 피고보조참가인. 부가가치세 공제 배척(채권양도세대는 부가세법상 사업자 아님). 타일 접착강도 시험 부족으로 하자 불인정(23장 필요/6장 시행). 조경수 보수종료합의서 이후에도 고사 인정(시공원인 내재). 액체방수 두께규정 삭제 이유=측정곤란(성능무관 아님). 책임제한 70%. 연12% 지연이율. 감정인 서동욱."
  }
}

outpath = os.path.join('structured_v2', 'P023_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p023, f, ensure_ascii=False, indent=2)
print(f'P023 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
