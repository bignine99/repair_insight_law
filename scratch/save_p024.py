import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p024 = {
  "project": {
    "project_id": "P024",
    "case_no": "2017가합101381",
    "case_name": "하자보수금 등",
    "project_name": "동편마을4단지아파트",
    "location": "안양시 동안구 동편로 135(관양동)",
    "total_units": 711,
    "total_buildings": None,
    "use_approval_date": "2012-03-19",
    "lawsuit_date": "2017-03-17",
    "judgment_date": "2019-05-17",
    "court_name": "수원지방법원 안양지원",
    "court_division": "제1민사부"
  },
  "parties": [
    {
      "party_name": "동편마을4단지아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "박영길",
      "law_firm": "법무법인 로원",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9310
    },
    {
      "party_name": "한국토지주택공사",
      "party_role": "피고_사업주체",
      "representative": "박상우",
      "law_firm": "법무법인 공유",
      "construction_scope": "사업주체(분양자, 구 집합건물법§9)",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 남산",
      "construction_scope": "시공사(피고보조참가인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "스프링클러배관부식",
      "work_type_major": "소방",
      "work_type_detail": "전유부분 스프링클러 동배관 내부 부식·누수. 비누수세대도 부식요인 내포→전체 711세대 배관 철거후 소방용 합성수지배관 재시공(2,456,950,718원)",
      "location_category": "전유부분",
      "location_sub": "각세대 천정",
      "defect_type": "부실시공",
      "warranty_year": "3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "동배관 내 염화물·황화물 침전→공식(pitting)→누수. 비누수세대 시료에서도 발청 확인. 사용검사 직후부터 부식 진행 추정",
        "secondary_causes": ["누수세대 52→82세대 증가 추세", "플러싱으로 완전 예방 불가(한국화학융합시험연구원 사실조회)"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "지하결로곰팡이",
      "work_type_major": "단열",
      "work_type_detail": "[공용002~004/전유03] 계단실·E/V홀·지하주차장·세대발코니 결로·곰팡이. 비단열공간이라도 기능상·미관상 하자 인정(건설감정실무2016 참조)",
      "location_category": "공용+전유",
      "location_sub": "계단실/지하/발코니",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공도면 일치 여부 무관, 결로·곰팡이=기능상 하자. 국토부 하자판정기준은 참고자료일 뿐 구속력 없음",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "조경수고사보수완료",
      "work_type_major": "조경",
      "work_type_detail": "[공용045/047/051/053] 조경수 고사목(32,213,977원)+조경시설물(2,672,431원) → 하자담보책임기간 내 보수완료 확인 → 하자 제외",
      "location_category": "공용부분",
      "location_sub": "단지",
      "defect_type": "미시공",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "형진조경·코원건설이 관목(2014.4), 교목(2014.12) 보수완료. 관리소장 작업확인서 존재. 5년7개월 후 감정 시 확인된 고사목은 책임기간 후 발생 추정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "루버창에어컨불량",
      "work_type_major": "기타",
      "work_type_detail": "[전유42] 세대 실외기실 루버창 규격 불량→에어컨 사용불량. 준공도면·법령상 규격기준 없음. 대부분 세대 불편 없음(63/711세대만 불편) → 하자 제외",
      "location_category": "전유부분",
      "location_sub": "실외기실",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "준공도면·관계법령에 실외기실 루버창 규격 기준 없음. 동일 규격 시공인데 일부 세대만 불편→ 하자 인정 부족",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "층이음균열충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1] 0.3mm 미만 층이음균열 포함 충전식 공법 적용. 표면처리공법 부적정(균열 재발 위험). 건설감정실무 기준 적용",
      "location_category": "공용부분",
      "location_sub": "각동 벽체/천장",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층이음균열도 습기침투→철근부식→내구력 감소. 충전식공법이 표면처리보다 근본적 보수. 건설감정실무: 폭 무관 충전식 적용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "거울변색철거재시공",
      "work_type_major": "마감",
      "work_type_detail": "[전유22] 욕실 거울 변색 442세대(62%) 발생. 제품결함→몰딩보수시 재하자 우려→철거 재시공 비용 인정",
      "location_category": "전유부분",
      "location_sub": "욕실",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "전체 62% 세대 발생→제품결함. 테두리 몰딩은 재하자 위험→철거 재시공 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "한국토지주택공사",
      "area_type": "사업주체(분양자) - 채권양도 661/711세대(93.10%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 3898584382,
      "repair_cost_adjusted": 2729009067,
      "joint_liability_amount": None,
      "final_liability_amount": 2729009067
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "28-38",
    "extraction_confidence": "high",
    "extraction_notes": "스프링클러 동배관 전세대 교체(합성수지배관 재시공) 인정이 핵심 쟁점. 5차에 걸친 채권양도(118+477+33+17+16=661세대). 퇴직공제부금 포함 인정(건설근로자 복지 취지). 고소부위 위험할증률 44.69% 적용. 비단열공간 결로도 기능상 하자 인정. 조경고사목+시설물은 보수완료 확인→제외. 바닥포장재 일부 감액(작업완료확인서 미기재분 제외). 외부계단 단높이 하자 제외(도면 기준 불명). 선보수비용 제외(발생시기·적정성 미확인). 책임제한 70%. 연15% 지연이율. 감정인 손은성(일반), 김정환(스프링클러)."
  }
}

outpath = os.path.join('structured_v2', 'P024_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p024, f, ensure_ascii=False, indent=2)
print(f'P024 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
