import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p035 = {
  "project": {
    "project_id": "P035",
    "case_no": "2017가합583853",
    "case_name": "하자보수금 등 청구의 소",
    "project_name": "별내푸르지오아파트",
    "location": "남양주시 송산로307번길 22 (별내동)",
    "total_units": 1100,
    "total_buildings": 14,
    "use_approval_date": "2015-12-04",
    "lawsuit_date": "2017-12-01",
    "judgment_date": "2020-09-09",
    "court_name": "서울중앙지방법원",
    "court_division": "제45민사부"
  },
  "parties": [
    {
      "party_name": "별내푸르지오아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "이인수",
      "law_firm": "법무법인 로원",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9285
    },
    {
      "party_name": "주식회사 대우건설",
      "party_role": "피고_사업주체겸시공사",
      "representative": "김형",
      "law_firm": "법무법인 이지",
      "construction_scope": "사업주체(분양자)+시공사. 집합건물법§9+민법§667~671 하자담보책임",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    },
    {
      "party_name": "서울보증보험 주식회사",
      "party_role": "피고_보증보험",
      "representative": "김상택",
      "law_firm": "법무법인 이지",
      "construction_scope": "하자보수보증증권 발행 보증인",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "무늬코트상도_미시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용41] 계단실/EV홀 무늬코트 도장 상도 미시공. 육안·촉감 조사→상도용 아크릴 투명도료 미시공 확인. KCC 무광투명 제품 납품 확인되나 시공 입증 시험성적서 미제출→하자 인정",
      "location_category": "공용부분",
      "location_sub": "계단실/EV홀",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 육안·촉감 조사로 미시공 확인. 납품≠시공 입증. 시험성적서 미제출",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "수목고사_담보기간도과",
      "work_type_major": "조경",
      "work_type_detail": "[공용25] 단지 내 수목고사→하자담보책임기간(2년) 도과 후 발생. 고사목 83주 교체 완료 확인. 추가식재 860,017,340원→하자 제외",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "기타",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "하자담보책임기간 2년 도과 후 발생 하자. 고사목 교체 완료. 추가식재비 860M→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "데크파고라_설계변경",
      "work_type_major": "조경",
      "work_type_detail": "[공용55] 106동 경로당 앞 데크·파고라 미시공→113동 작은도서관으로 위치 변경 설계변경. 경로당 앞에 76,882,230원 상당 수목 식재→하자 제외",
      "location_category": "공용부분",
      "location_sub": "106동 경로당 앞",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계변경에 의한 위치 이동→원래 위치에 녹지조성(수목 식재)→하자 아님",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "액체방수_4mm기준적용",
      "work_type_major": "방수",
      "work_type_detail": "[공용76,77,전유40,41] 시멘트 액체방수 상이시공→설계도면·건축시방서에 두께기준 미명기, 2013년 표준시방서 4mm 기준 적용. 공용76·전유40·41은 4mm 충족→제외. 공용77(지하PIT바닥)만 10,024,960원 인정",
      "location_category": "공용+전유",
      "location_sub": "지하PIT·욕실·발코니",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계도면·시방서에 두께기준 미명기→2013년 표준시방서 4mm 최소기준 적용. 대부분 충족→제외, 지하PIT바닥만 미달",
        "secondary_causes": ["1999년 표준시방서 개정으로 두께규정 삭제→성능기준 변경"],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "호스걸이_미시공제외",
      "work_type_major": "기계",
      "work_type_detail": "[공용70] 옥내소화전 호스걸이 미시공→설계도면·시방서에 시공지시 없음. 호스수납장치 규정(2017.12.28 삭제). 기능상·안전상 지장 단정 어려움→하자 제외",
      "location_category": "공용부분",
      "location_sub": "각 부위 옥내소화전",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도서 미지시+관련 규정 삭제→기능상·안전상 지장 단정 불가→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "뿜칠두께_설계미명기제외",
      "work_type_major": "마감",
      "work_type_detail": "[공용73] 지하주차장 천정 뿜칠 두께 상이시공→설계도면에 두께기준 미표기. 건축기술지침(10mm)은 건설감정실무상 감정기준 설계도서에 미포함. 흡음 성능 미달 자료 없음→하자 제외",
      "location_category": "공용부분",
      "location_sub": "지하주차장 천정",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도면 두께기준 미표기. 건축기술지침≠감정기준 설계도서. 성능 미달 입증 없음→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "벽타일뒤채움_70%특기시방서",
      "work_type_major": "마감",
      "work_type_detail": "[전유39] 욕실 벽타일·아트월 뒤채움 몰탈 부족→특기시방서에 70% 기준 명시. 건설감정실무(2016): 중요하지 않은 하자→공사시방서(특기시방서) 우선. 70% 충족→하자 제외. P033(100% 인정)·P032(80% 기준 적용)와 달리 특기시방서 70% 기준 적용",
      "location_category": "전유부분",
      "location_sub": "세대 욕실·거실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "특기시방서>표준시방서(중요하지 않은 하자). 특기시방서 70% 기준 충족→하자 아님. 판결간 기준 차이 주목(P033=100%, P032=80%, P035=70%)",
        "secondary_causes": ["건설감정실무(2016): 중대한 기능·성능·안전상 하자가 아니면 공사시방서 우선"],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "층간균열_충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공통] 0.3mm 미만 층간균열→충전식 보수 인정. 건설감정실무(2016) 발코니 확장으로 외기유입·누수·결로·단열저하·녹물→충전식 필요. 발코니 확장부위 한정 불가→전체 층간균열에 충전식 적용",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "미세균열도 장기 방치→빗물침투→철근부식→내구력감소. 표면처리=내부처리 불가→재발 위험. 발코니 확장→외기유입·누수→충전식 필수",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "대피공간방화문_도어체크",
      "work_type_major": "마감",
      "work_type_detail": "[전유32] 대피공간 방화문 도어체크 미시공→설계도면에 미지시이나, 건축법시행령§46④②: 대피공간=방화구획, 갑종방화문=항시 닫힌 상태 유지 의무→도어체크 없으면 연기유입→대피기능 미달→하자 인정",
      "location_category": "전유부분",
      "location_sub": "세대 대피공간",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축법시행령§46④②+방화구조규칙§14②①: 갑종방화문=항시 닫힌 상태 의무. 도어체크 미시공→연기유입→대피기능 미달→법규 위반 하자",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "싱크대하부_미시공하자",
      "work_type_major": "마감",
      "work_type_detail": "[전유37] 싱크대 하부 마감 미시공→설계도면에 '고정형 가구 설치 곳 최종 마감재 미설치' 표기되어 있으나, 건설감정실무: 시멘트 모르타르 노출→분진·미관상 지장→하자 인정",
      "location_category": "전유부분",
      "location_sub": "세대 주방",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계도면 제외 표기에도 불구, 시멘트 노출→분진·미관상 지장→건설감정실무 기준 하자 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "서울보증보험", "bond_amount": 457262300, "coverage_period": "1년차", "judgment_amount": 155927901, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "서울보증보험", "bond_amount": 1143155740, "coverage_period": "2년차", "judgment_amount": 186233198, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "서울보증보험", "bond_amount": 914524590, "coverage_period": "3년차", "judgment_amount": 10874755, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(4년)", "issuer": "서울보증보험", "bond_amount": 685893440, "coverage_period": "4년차", "judgment_amount": 685893440, "status": "인용(보증한도=하자보수비)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "서울보증보험", "bond_amount": 685893440, "coverage_period": "5년차", "judgment_amount": 56038723, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "서울보증보험", "bond_amount": 685893440, "coverage_period": "10년차", "judgment_amount": 121829361, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "대우건설(분양자+시공사)",
      "area_type": "전체(채권양도 92.85% 기준)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1657125584,
      "repair_cost_adjusted": 1408556746,
      "joint_liability_amount": None,
      "final_liability_amount": 1408556746
    },
    {
      "responsible_party": "서울보증보험",
      "area_type": "보증계약(사용검사 후 하자, 보증한도 이내)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 1216797378,
      "joint_liability_amount": 1150360752,
      "final_liability_amount": 1216797378
    }
  ],
  "metadata": {
    "total_defect_items_found": 10,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분), 별지2(전유부분), 별지3(채권양도세대 전유부분 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)책임제한 85%(높은 편, 사용검사~감정 약 3년). (2)액체방수: 설계도면·시방서 두께 미명기→2013 표준시방서 4mm 적용(P033 건축시방서 기준과 대비). (3)벽타일 뒤채움: 특기시방서 70%>표준시방서 80~100%→비중요 하자=특기시방서 우선(P033 100%, P032 80%와 대비). (4)대피공간 방화문 도어체크: 설계도면 미지시이나 건축법상 갑종방화문 항시 닫힌 상태 의무→법규 하자. (5)싱크대 하부: 설계도면 제외 표기에도 분진·미관상→하자 인정. (6)채권양도 철회 무효(양수인 동의 없음, 대법원 92다4178). (7)보증보험과 시공사 중첩관계(대법원 2012다107662). 감정인 김준영."
  }
}

outpath = os.path.join('structured_v2', 'P035_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p035, f, ensure_ascii=False, indent=2)
print(f'P035 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
