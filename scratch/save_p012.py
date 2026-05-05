import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P012",
    "case_no": "2015가합545819",
    "case_name": "하자보수보증금 등",
    "project_name": "양천롯데캐슬아파트",
    "location": "서울 양천구 오목로5길 19(신월동, 양천롯데캐슬)",
    "total_units": 317,
    "total_buildings": 5,
    "use_approval_date": "2010-07-22",
    "lawsuit_date": "2015-07-17",
    "judgment_date": "2017-06-07",
    "court_name": "서울중앙지방법원",
    "court_division": "제19민사부"
  },
  "parties": [
    {
      "party_name": "양천롯데캐슬아파트입주자대표회의",
      "party_role": "원고",
      "representative": "유근수",
      "law_firm": "법무법인 산하",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9032
    },
    {
      "party_name": "신월4동431번지일대주택재건축정비사업조합",
      "party_role": "시행사(비소송당사자)",
      "representative": None,
      "law_firm": None,
      "construction_scope": "아파트 건축·분양 사업주체(2015.6.11 해산·청산종결)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 남산",
      "construction_scope": "아파트 건축공사 도급 시공",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증기관",
      "representative": "김선덕",
      "law_firm": "법무법인 남산",
      "construction_scope": "하자보수의무 보증",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "1~3년차 하자 전체",
      "work_type_major": "기타",
      "work_type_detail": "1~3년차 하자담보책임기간 내 발생 하자 전부",
      "location_category": "공용부분+전유부분",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "1년차~3년차",
      "judgment_result": "REJECTED_STATUTE_OF_LIMITATIONS",
      "cause_profile": {
        "primary_cause": "재건축조합(도급인)의 제척기간 도과. 사용승인 2010.7.22, 소제기 2015.7.17 → 1~3년차 하자담보책임 소멸",
        "secondary_causes": ["채권자대위 구조에서 도급계약상 제척기간 적용", "원고 하자보수 요청은 재건축조합 대위 의사 미명시"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "방근시트 미시공",
      "work_type_major": "방수",
      "work_type_detail": "지하주차장 상부 조경 방근시트 미시공(672,966,215원 청구)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "사용승인도면·공사시방서에 방근시트 시공 명시 없음. 조경설계기준상 '균열·뿌리 침투 우려 시'에만 시공",
        "secondary_causes": ["지하주차장 부분에 특별히 침투 우려 사정 미소명"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용102,122,137,전유28,45",
      "work_type_major": "소방",
      "work_type_detail": "각동 옥상·계단실·지하층·세대 방화문 도어체크 변경시공(설계:방화용/시공:일반용)",
      "location_category": "공용부분+전유부분",
      "location_sub": "계단실",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "사용승인도면 대비 방화용→일반용 변경시공 확인. 방화문 항시 닫힘 유지 현실 불가능, 방화용 도어체크 필요",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용105",
      "work_type_major": "설비",
      "work_type_detail": "각동 E/V HALL PD 내 배관 관통부위 슬리브 미시공",
      "location_category": "공용부분",
      "location_sub": "계단실",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "국토교통부 사실조회: 계단실 부분 설비배관 공간은 층간 방화구획 적용 제외 가능",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용106,114,118",
      "work_type_major": "마감",
      "work_type_detail": "각동 E/V HALL PD·피로티PD·지하PIT PD 조적벽 미장마감 미시공",
      "location_category": "공용부분",
      "location_sub": "지하층",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "설계자 회신: 조적벽 외부 안미장, 내부 노출이 설계 의도. 기능·미관상 문제 미발생",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용109",
      "work_type_major": "전기",
      "work_type_detail": "각동 지하층·11층 이상 통로유도등 변경시공(설계:중형/시공:소형)",
      "location_category": "공용부분",
      "location_sub": "지하층",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "설계자 회신: 도면 표기 단순 오류. 법령 위반 사정 없음",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용120",
      "work_type_major": "방수",
      "work_type_detail": "각동 지하PIT 벽체 액체방수 보호몰탈 두께 부족(설계:T18/시공:T6.66)",
      "location_category": "공용부분",
      "location_sub": "지하층",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "두께 현저 부족으로 하자 인정, 단 현 상태가 정벌미장에 가까워 보수비 22,626,097원으로 감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용121",
      "work_type_major": "마감",
      "work_type_detail": "각동 지하PIT 벽체 상부 환기용 갤러리 미시공(62개소)",
      "location_category": "공용부분",
      "location_sub": "지하층",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "도면상 상하 갤러리 설계, 하부만 시공. 보수시 수밀코킹방식 필요 → 감정인 판단 수용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용124,147",
      "work_type_major": "마감",
      "work_type_detail": "지하주차장·전기실 바닥 트렌치 규격 변경시공(설계:W200/시공:W185~190)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "평면도 W=200은 내면치수, 제조사 표준도면도 상부 끝부분 200mm 지시 → 감정인 판단 수용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용127,146,190",
      "work_type_major": "전기",
      "work_type_detail": "지하주차장 전기트레이 접지점퍼 일부 미시공 및 금속몰드 접지 미시공",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "접지 본딩 개수 법정 기준 없음. 감정인도 현 시공 상태 기능 문제 없다고 판단. 미관·기능·안전 지장 미입증",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용135",
      "work_type_major": "방수",
      "work_type_detail": "지하주차장 외벽 액체방수 두께 부족시공",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "설계도면에 액체방수 두께 표기 없음. 1999년 건축공사표준시방서 두께규정 삭제. 감정인도 기능 지장 없다고 판단",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용136,154",
      "work_type_major": "소방",
      "work_type_detail": "지하주차장 1층 천정·지하저수조 천정 무기질계 뿜칠 두께 부족(설계:T10/시공:T4.82)",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "도면 주기란 'THK7~10' 오차 감안 수치 표기. 실측 7.7mm(136), 7.6mm(154) → 오차범위 내. 기능 하자 미입증",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용145",
      "work_type_major": "마감",
      "work_type_detail": "발전기실 천장재 변경시공(설계:글라스크로스/시공:뿜칠)",
      "location_category": "공용부분",
      "location_sub": "기타",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "사용승인도면 발전기실 천정 글라스크로스 마감 명시. 흡음성능 필요. 감정인 판단 수용",
        "secondary_causes": ["동일 도면 내 일부 단면도 무기질계 뿜칠 표기는 부분적 표현"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용183",
      "work_type_major": "전기",
      "work_type_detail": "경비실-관리사무소 인터폰 연동 미시공",
      "location_category": "공용부분",
      "location_sub": "기타",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "설계도서·기타지시서에 연결 표기 없음. 민원사항에 불과",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용186",
      "work_type_major": "마감",
      "work_type_detail": "지상~지하1층 램프 바닥 무색코팅 미시공",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 육안 확인 무색코팅 미시공. 피고 주장(마모) 불인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "공용195",
      "work_type_major": "소방",
      "work_type_detail": "지하1층 E/V홀 천장 내부 스프링클러 미시공",
      "location_category": "공용부분",
      "location_sub": "지하층",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "E/V홀 천장 내부 가연성 전선관·보온재 존재 → 스프링클러 설치 필요. 감정인 판단 수용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "전유40",
      "work_type_major": "마감",
      "work_type_detail": "각 세대 욕실 천장 달대 미시공 및 몰딩 변경시공(설계:W형AL몰딩/시공:PVC)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "W형은 AL몰딩 표현 방식. 감정인 판단 수용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "전유44",
      "work_type_major": "창호",
      "work_type_detail": "59.34(24PY)세대 실외기실 창호 규격 변경시공(설계:1000x2440/시공:1000x2000)",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "변경시공",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "설계 내용이 시공 상황과 불일치(설계자 착오). 현재 기능·미관·안전 문제 미입증",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "전유49",
      "work_type_major": "마감",
      "work_type_detail": "각 세대 욕실 천정 등기구 보강 미시공",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "천장달대·경량천장틀 도면 대비 부실 시공 → 전등 처짐 예상 → 보강대 필요. 감정인 판단 수용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    }
  ],
  "warranty_bonds": [
    {
      "bond_type": "하자보수보증서",
      "issuer": "주택도시보증공사",
      "beneficiary": "양천롯데캐슬아파트입주자대표회의",
      "warranty_year": "3년차",
      "bond_period_start": "2010-07-23",
      "bond_period_end": "2013-07-22",
      "bond_amount": 595537326,
      "work_scope": "지정 및 기초 등"
    },
    {
      "bond_type": "하자보수보증서",
      "issuer": "주택도시보증공사",
      "beneficiary": "양천롯데캐슬아파트입주자대표회의",
      "warranty_year": "5년차",
      "bond_period_start": "2010-07-23",
      "bond_period_end": "2015-07-22",
      "bond_amount": 297768663,
      "work_scope": "보, 바닥, 지붕"
    },
    {
      "bond_type": "하자보수보증서",
      "issuer": "주택도시보증공사",
      "beneficiary": "양천롯데캐슬아파트입주자대표회의",
      "warranty_year": "10년차",
      "bond_period_start": "2010-07-23",
      "bond_period_end": "2020-07-22",
      "bond_amount": 297768663,
      "work_scope": "기둥, 내력벽"
    }
  ],
  "liability_aggregation": [
    {
      "responsible_party": "롯데건설 주식회사",
      "area_type": "공용부분(채권양도비율)+전유부분(채권양도세대)",
      "warranty_year": "사용승인전+5년차+10년차",
      "repair_cost_subtotal": 554383552,
      "repair_cost_adjusted": 500788965,
      "joint_liability_amount": 110226094,
      "final_liability_amount": 350552275
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "5년차+10년차 하자(보증기간 내)",
      "warranty_year": "5년차+10년차",
      "repair_cost_subtotal": 173191251,
      "repair_cost_adjusted": 121233874,
      "joint_liability_amount": 110226094,
      "final_liability_amount": 121233874
    }
  ],
  "metadata": {
    "total_defect_items_found": 19,
    "has_appendix_table": True,
    "appendix_pages": "24-36",
    "extraction_confidence": "high",
    "extraction_notes": "재건축조합(시행사) 해산→무자력 인정으로 채권자대위 적법. 1~3년차 하자 제척기간 도과(건설산업기본법 제28조). 보증공사 3년차 보증도 보증사고 미입증으로 기각. 5,10년차만 인정. 채권양도비율 90.32%. 책임제한 70%. 방근시트 미시공 불인정. 보증공사 공동 110,226,094원+단독 11,007,780원."
  }
}

outpath = os.path.join('structured_v2', 'P012_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
