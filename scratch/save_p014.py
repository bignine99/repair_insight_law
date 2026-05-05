import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

data = {
  "project": {
    "project_id": "P014",
    "case_no": "2016가합78574",
    "case_name": "하자보수금 등 청구의 소",
    "project_name": "김포한강자연앤힐스테이트아파트",
    "location": "김포시 김포한강7로22번길 22(마산동, 솔터마을자연앤힐스테이트)",
    "total_units": 1382,
    "total_buildings": 14,
    "use_approval_date": "2013-02-28",
    "lawsuit_date": "2016-08-29",
    "judgment_date": "2018-07-19",
    "court_name": "수원지방법원",
    "court_division": "제11민사부"
  },
  "parties": [
    {
      "party_name": "김포한강자연앤힐스테이트아파트입주자대표회의",
      "party_role": "원고",
      "representative": "인용찬",
      "law_firm": "법무법인 산하",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.8944
    },
    {
      "party_name": "경기도시공사",
      "party_role": "피고_시행사",
      "representative": "김용학",
      "law_firm": "법무법인 화인",
      "construction_scope": "아파트 건축·분양 사업주체",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 우미토건",
      "party_role": "피고보조참가인_시공사",
      "representative": "김영길",
      "law_firm": "법무법인 화인",
      "construction_scope": "신축공사 하수급인",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "현대건설 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "박동욱",
      "law_firm": "법무법인 화인",
      "construction_scope": "신축공사 하수급인",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "동부건설 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "이중길",
      "law_firm": "법무법인 화인",
      "construction_scope": "신축공사 하수급인",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 동양건설산업",
      "party_role": "피고보조참가인_시공사",
      "representative": "우승헌",
      "law_firm": "법무법인 화인",
      "construction_scope": "신축공사 하수급인",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "공용5,18",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "아파트 외부벽체 균열·누수 및 옥상 콘크리트 구조체 균열(충전식 보수)",
      "location_category": "공용부분",
      "location_sub": "외벽/옥탑",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "균열은 내구성 저하 초래, 온도변화로 확대 가능. 충전식 균열보수 공법 적용 타당(표면처리공법 불인정)",
        "secondary_causes": ["국토교통부 하자판정기준은 행정규칙으로 대외적 구속력 없음"],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "공용17",
      "work_type_major": "마감",
      "work_type_detail": "아파트 계단실 무늬코트 탑코팅 누락(롤러칠 공법)",
      "location_category": "공용부분",
      "location_sub": "계단실",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "표준품셈 기준 롤러칠 공법 적용 타당. 뿜칠공법으로의 변경 불인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "공용43",
      "work_type_major": "조경",
      "work_type_detail": "단지 내 조경수 고사 및 미식재",
      "location_category": "공용부분",
      "location_sub": "단지내",
      "defect_type": "고사",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "피고 보수완료 주장 후 얼마 안 되어 수목고사 재확인. 확인서는 단순 작업완료 문서에 불과",
        "secondary_causes": ["유지관리 소홀 가능성은 책임제한에 반영"],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "공용51",
      "work_type_major": "마감",
      "work_type_detail": "지하주차장 바닥 줄눈 코킹 누락 및 파손",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공도면 A2-701 근거, 신축줄눈 코킹은 일반적 공법. 코킹 누락 하자 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "공용52",
      "work_type_major": "마감",
      "work_type_detail": "지하주차장 바닥 에폭시 들뜸 및 마모",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "들뜸",
      "warranty_year": "2년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "마찰에 의한 마모 부분 제외, 시공상 하자만 인정(19,124,471→15,168,824원)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "공용53",
      "work_type_major": "마감",
      "work_type_detail": "지하주차장 바닥(기초 접한 바닥) 들뜸",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "들뜸",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "하자 위치 도면 표시 구체적. 피고 보수완료 확인서는 단순 작업확인 문서에 불과",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "공용9",
      "work_type_major": "마감",
      "work_type_detail": "아파트 주출입구 실내 바닥 대리석 변색",
      "location_category": "공용부분",
      "location_sub": "기타",
      "defect_type": "변색",
      "warranty_year": "사용승인전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "최초 조사시 미발견, 재조사시 발견됐으나 시공상 하자인지 사용상 하자인지 불분명(4년8개월 경과)",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용27",
      "work_type_major": "조경",
      "work_type_detail": "옥상조경 새덤 식재 고사",
      "location_category": "공용부분",
      "location_sub": "옥탑",
      "defect_type": "고사",
      "warranty_year": "2년차",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "최초 조사시 고사 미발견, 재조사시 발견됐으나 시공상 하자 누락인지 최초 조사 후 신규 고사인지 불분명",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "전유15",
      "work_type_major": "마감",
      "work_type_detail": "욕실 벽체 타일 뒷채움 불량 및 균열·들뜸",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "서울중앙지법 건설감정실무 하자판정 기준 적용. 노무비 포함 보수비 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "전유19",
      "work_type_major": "마감",
      "work_type_detail": "싱크 하부 마감재 누락",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "사용승인전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "싱크대 하부 음식 보관시 위생 영향. 설계도면 '별도 마감 없음' 기재에도 불구 하자 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "전유3",
      "work_type_major": "마감",
      "work_type_detail": "욕실 도어 래핑지 누락 및 쉬트지 벗겨짐",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "미시공",
      "warranty_year": "1년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "18세대 중 2세대에서만 하자 확인. 미조사 세대 포함 전체 하자 추정 불가 → 2세대만 인정(11,810,644→106,273원)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "전유4",
      "work_type_major": "마감",
      "work_type_detail": "싱크 상하부장 경첩 유압기능 상실",
      "location_category": "전유부분",
      "location_sub": "세대내부",
      "defect_type": "기능불량",
      "warranty_year": "1년차",
      "judgment_result": "PARTIAL",
      "cause_profile": {
        "primary_cause": "15세대 중 4세대만 하자 확인 → 4세대만 인정(23,762,851→294,055원)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "퇴직공제부금",
      "work_type_major": "기타",
      "work_type_detail": "하자보수비 내 퇴직공제부금 포함 여부 쟁점",
      "location_category": "전체",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "퇴직공제부금은 일반적 하자보수에 필요·적정한 공사비용으로 객관적 인정 가능. 의무가입자 여부와 무관하게 손해배상액에 포함",
        "secondary_causes": ["임의가입자 자격 폭넓게 인정", "퇴직공제제도 확산이 정책목표"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "경기도시공사",
      "area_type": "공용부분(채권양도비율)+전유부분(채권양도세대)",
      "warranty_year": "전체(사용승인전+1~10년차)",
      "repair_cost_subtotal": 3071217570,
      "repair_cost_adjusted": 2746512232,
      "joint_liability_amount": None,
      "final_liability_amount": 2197209785
    }
  ],
  "metadata": {
    "total_defect_items_found": 13,
    "has_appendix_table": True,
    "appendix_pages": "21-37",
    "extraction_confidence": "high",
    "extraction_notes": "사업주체 경기도시공사(1인 피고), 시공사 4개사(우미토건·현대건설·동부건설·동양건설산업)는 피고보조참가인. 채권양도비율 89.44%(509동 1903호 9/10지분 제외). 책임제한 80%. 구 집합건물법 제9조 청구(주택법 제46조 청구 아님). 사용검사전 하자/미시공은 담보책임기간 제한 없음. 퇴직공제부금 포함 인정. 최초감정→보완감정 통해 다수 항목 조정. 보증공사 관련 사안 없음(보증보험 미체결 또는 미청구)."
  }
}

outpath = os.path.join('structured_v2', 'P014_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
