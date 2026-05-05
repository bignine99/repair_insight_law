import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p031 = {
  "project": {
    "project_id": "P031",
    "case_no": "2017가합576244",
    "case_name": "하자보수에 갈음하는 손해배상등 청구의 소",
    "project_name": "서초롯데캐슬프레지던트 아파트",
    "location": "서울 서초구 서초중앙로24길 57(서초동)",
    "total_units": 280,
    "total_buildings": 3,
    "use_approval_date": "2014-11-13",
    "lawsuit_date": "2017-11-06",
    "judgment_date": "2020-01-09",
    "court_name": "서울중앙지방법원",
    "court_division": "제28민사부"
  },
  "parties": [
    {
      "party_name": "서초롯데캐슬프레지던트 입주자대표회의",
      "party_role": "원고",
      "representative": "정연돈",
      "law_firm": "법무법인 센트로",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.8475
    },
    {
      "party_name": "삼익건설아파트 재건축조합",
      "party_role": "피고_분양자(재건축조합, 해산)",
      "representative": "남명일(조합장)",
      "law_firm": "변호사 함준표",
      "construction_scope": "분양자=사업주체. 2019.8.7 해산총회결의, 2019.8.13 해산등기. 무자력(자본잠식, 부동산무소유)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사(채권자대위→상계로 면책)",
      "representative": "하석주",
      "law_firm": "법무법인 남산",
      "construction_scope": "시공사(수급인). 미지급 공사대금 605,963,867원으로 상계→손해배상채무 전액 소멸",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증공사",
      "representative": "김선덕",
      "law_firm": "법무법인 남산",
      "construction_scope": "하자보수보증(1~10년차, 4년차 제외)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "외벽부분도장기준",
      "work_type_major": "마감",
      "work_type_detail": "원고가 전체도장 기준 요구→법원은 부분도장 기준 인정. 콘크리트 외벽 균열 하자는 균열부분만 도색이 통상적 보수방법",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "부분도장이 통상적 하자보수방법. 전체도장은 미관상·기능상 지장 미인정→원고 주장 배척",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "무근콘크리트소음_제외",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용40] 지하주차장 바닥 무근콘크리트 소음 → 감정인: 소음원인 불분명, 파손·균열은 별도항목 반영→0원. 원고의 21,221,687원 주장 배척",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "기타",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "소음원인 불분명. 감정인이 원고 요청에 따라 보수비 산출했을 뿐, 견해 변경 아님→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "에폭시라이닝두께_제외",
      "work_type_major": "마감",
      "work_type_detail": "[공용94] 지하주차장 에폭시라이닝 두께부족 → 준공도면·표준시방서에 두께 미특정(평균0.62mm시공). 원고 152,054,434원 주장→0원",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "준공도면 재료마감표·표준시방서에 라이닝 두께 미특정→두께부족 하자 불인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "신축이음관보온_제외",
      "work_type_major": "기계",
      "work_type_detail": "[공용139] 난방·급탕 입상관 신축이음관 보온재 미시공 → 준공도면에 보온재 시공 미명기. 기능상 지장 미인정→하자 제외",
      "location_category": "공용부분",
      "location_sub": "각동 난방·급탕 입상관",
      "defect_type": "미시공",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "도면에 보온재 시공 미명기. 열손실 발생 근거·자료 미제출→기능상 지장 없음→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "퇴직공제부금_포함인정",
      "work_type_major": "간접비",
      "work_type_detail": "피고들의 퇴직공제부금 제외 주장 배척. 하자보수공사는 건설근로자퇴직공제 의무가입 대상 아니나, 객관적·적정한 공사비용에 포함됨이 타당",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "간접비",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "서울중앙지법 건설감정실무(2016) 기준, 조달청 원가계산 제비율에 퇴직공제부금 포함. 임의가입 가능, 정책적 확산 추구→적정 공사비용에 해당",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "조경수목고사_인정",
      "work_type_major": "조경",
      "work_type_detail": "피고들의 수목고사 하자담보책임기간(2년) 도과 주장 배척. 감정인이 시공상 원인 추정 하자로 판단→인정. 사용·관리상 원인 병합→책임제한에서 고려",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인: 현장조사→준공도면 비교→시공상 원인 추정. 부실시공 아니면 고사 불발생이 일반적→하자 인정. 관리소홀 가능성→책임제한 반영",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "그라스크로스미시공_인정",
      "work_type_major": "마감",
      "work_type_detail": "[공용67] 각동 지붕층 HALL 벽체·천장 그라스크로스 미시공. 피고주장: 도면 오류→배척. 지붕층 HALL에 소음 미유발 단정 불가→하자인정",
      "location_category": "공용부분",
      "location_sub": "각동 지붕층 HALL",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공도면에 시공 표기→미시공=하자. '통상 미시공'만으로 소음 미발생 단정 불가",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "롯데건설_상계면책",
      "work_type_major": "기타",
      "work_type_detail": "시공사(롯데건설)의 미지급 공사대금(605,963,867원) 상계 항변 인용. 수동채권(손해배상509,137,492원) 전액 소멸→원고의 대위청구 기각",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "OFFSET_EXTINGUISHED",
      "cause_profile": {
        "primary_cause": "2019.6.13 도급변경계약서(정산): 미지급공사대금 2,905,963,867원 확정→2,300,000,000원 변제→잔액 605,963,867원. 자동채권(공사대금)>수동채권(손해배상)→전액 상계소멸. 실기한 공방 아님(2019.6.13 확정, 상계적상 소급)",
        "secondary_causes": ["대법원 2015.3.20. 2012다107662: 하자보수보증금채권≠하자담보추급권→상계에도 보증금채권 영향 없음"],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "채권양도후소유권변동_유효",
      "work_type_major": "기타",
      "work_type_detail": "11세대 채권양도 후 소유권 변동→피고들 '채권양도세대 제외' 주장 배척. 양도 당시 적법한 구분소유자+하자담보추급권 유보→특별사정 인정(대법원 2009다9539)",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "채권양도 후 집합건물 양도 시, 하자담보추급권 유보 의사 인정→제3취득자에게 추급권 미귀속",
        "secondary_causes": ["대법원 2009.5.28. 2009다9539"],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": None, "period": "2014.11.13~2015.11.12", "amount": 514963956, "year": "1년차"},
    {"bond_no": None, "period": "2014.11.13~2016.11.12", "amount": 514963956, "year": "2년차"},
    {"bond_no": None, "period": "2014.11.13~2017.11.12", "amount": 772445934, "year": "3년차"},
    {"bond_no": None, "period": "2014.11.13~2019.11.12", "amount": 386222967, "year": "5년차"},
    {"bond_no": None, "period": "2014.11.13~2024.11.12", "amount": 386222967, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "삼익건설아파트 재건축조합(분양자)",
      "area_type": "공용(84.75%)+전유(235세대). 구집합건물법§9→분양자 하자담보책임",
      "warranty_year": "전체",
      "repair_cost_subtotal": 636421865,
      "repair_cost_adjusted": 509137492,
      "joint_liability_amount": None,
      "final_liability_amount": 509137492
    },
    {
      "responsible_party": "롯데건설(시공사) - 상계로 면책",
      "area_type": "채권자대위→대위채권 509,137,492원 전액 상계소멸(미지급공사대금 605,963,867원)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 509137492,
      "repair_cost_adjusted": 0,
      "joint_liability_amount": None,
      "final_liability_amount": 0
    },
    {
      "responsible_party": "주택도시보증공사(공동+단독)",
      "area_type": "보증보험. 공동417,317,629원 + 단독72,541,486원. 상계로 롯데건설 면책되었으나 보증금채권은 별개→영향없음",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 489859115,
      "joint_liability_amount": 417317629,
      "final_liability_amount": 489859115
    }
  ],
  "metadata": {
    "total_defect_items_found": 9,
    "has_appendix_table": True,
    "appendix_pages": "별지(채권양도세대 목록), 하자보수비 집계표(엑셀 첨부)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)시공사(롯데건설) 미지급 공사대금(605,963,867원)으로 상계→손해배상채무(509,137,492원) 전액 소멸→원고 대위청구 기각(유일한 상계 면책 사례). (2)상계에도 보증금채권 불영향(대법원 2012다107662): 보증공사 채무는 별개 권리→상계 결과와 무관. (3)구 집합건물법 적용(2013.6.19 시행 전 분양→부칙§3). (4)채권양도 후 소유권변동 11세대: 하자담보추급권 유보→유효(2009다9539). (5)건산법§28 하자담보책임기간=하자발생기간(제척기간 아님). (6)퇴직공제부금: 의무가입 아니나 적정 공사비용에 포함→배척 불가. (7)조경수목 고사: 시공상 원인 추정→하자 인정. (8)에폭시라이닝 두께: 도면에 두께 미특정→0원. (9)감정인 배종태. 책임제한80%. 4년차 보증 미포함."
  }
}

outpath = os.path.join('structured_v2', 'P031_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p031, f, ensure_ascii=False, indent=2)
print(f'P031 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
