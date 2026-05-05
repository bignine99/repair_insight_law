import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p026 = {
  "project": {
    "project_id": "P026",
    "case_no": "2020나2017083(원심 2017가합520043)",
    "case_name": "손해배상 등 청구",
    "project_name": "송도캐슬&해모로 아파트",
    "location": "인천 연수구 송도과학로51번길 136(송도동)",
    "total_units": 1439,
    "total_buildings": 13,
    "use_approval_date": "2013-09-30",
    "lawsuit_date": "2017-03-23",
    "judgment_date": "2021-11-18",
    "court_name": "서울고등법원(2심)",
    "court_division": "제21민사부"
  },
  "parties": [
    {
      "party_name": "송도캐슬&해모로 아파트입주자대표회의",
      "party_role": "원고_항소인겸피항소인",
      "representative": "김용철",
      "law_firm": "법무법인(유한) 영진",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9813
    },
    {
      "party_name": "송도국제화복합단지개발 주식회사",
      "party_role": "피고_사업주체(시행사)",
      "representative": "장현근",
      "law_firm": "변호사 이대원",
      "construction_scope": "사업주체(분양자, 집합건물법§9)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사",
      "representative": "하석주",
      "law_firm": "법무법인(유한) 로고스",
      "construction_scope": "시공사(공용+전유 시공 담당분)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 한진중공업",
      "party_role": "피고_시공사",
      "representative": "이윤희",
      "law_firm": "법무법인(유한) 로고스",
      "construction_scope": "시공사(공용+전유 시공 담당분)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증보험",
      "representative": "권형택",
      "law_firm": "법무법인(유한) 로고스",
      "construction_scope": "하자보수보증(1~10년차)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "액체방수두께부족",
      "work_type_major": "방수",
      "work_type_detail": "[공용2.72/2.90/2.114/2.120/2.128/2.143/전유1.25] 지하주차장·PIT·기계실·욕실 액체방수 두께부족시공. 벽7mm·바닥11mm 기준 적용(시방서). 노무비 포함 인정",
      "location_category": "공용+전유",
      "location_sub": "지하주차장/PIT/기계실/욕실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "공사시방서 1회 바름 두께 기준 미달. 2013 표준시방서 4mm는 부착강도 측정용일 뿐 하자기준 아님. 성능기준 변경에도 일정 두께 필요",
        "secondary_causes": ["노무비 증가분 포함 인정(시공물량 증가→작업시간 증가)"],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "에폭시라이닝두께부족",
      "work_type_major": "마감",
      "work_type_detail": "[공용2.89] 지하주차장 바닥 에폭시 라이닝 두께 부족(롯데 0.216mm, 한진 0.220mm → 기준 3mm). 코팅vs라이닝 구별→차액시공비 인정",
      "location_category": "공용부분",
      "location_sub": "지하주차장 통행로",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공도면 마감표에 코팅(주차구획)/라이닝(통행로) 구분 지시. 대한전문건설협회 추천 3mm(±2mm). 실측 0.2mm→현저 부족",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "조경수고사기간후",
      "work_type_major": "조경",
      "work_type_detail": "[공용2.13/2.22/4.77] 조경수 고사목·미식재 → 피고측 보수완료 확인(롯데 2017.4.11, 한진 2016.6.22). 2년 담보기간 후 발생→제외",
      "location_category": "공용부분",
      "location_sub": "옥상/공중정원/단지",
      "defect_type": "미시공",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "하자담보책임기간(2년) 후 발생으로 추정. 피고측 추가식재 비용 44,812,947원 지출 확인→기간 내 하자 인정 불가",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "누름콘크리트준공도면기준",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1.11] 지하주차장 상부 누름콘크리트 두께 축소시공 → 착공도면 기준이나 준공도면 THK100으로 시공→하자제외",
      "location_category": "공용부분",
      "location_sub": "지하주차장",
      "defect_type": "변경시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "대법원 2012다18762: 하자는 준공도면 기준 판단. 착공도면 아닌 준공도면 THK100에 부합→하자 아님",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "욕실시멘트몰탈붙임몰탈",
      "work_type_major": "마감",
      "work_type_detail": "[전유1.26] 세대 욕실 벽체 시멘트몰탈 두께 부족 → 설계자 확인: 붙임몰탈(접착제)에 해당. 18mm 기준 미적용→하자제외",
      "location_category": "전유부분",
      "location_sub": "욕실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "실내마감표 '시멘트몰탈'은 타일붙임몰탈→18mm 기준 적용 불가. 설계자·파취조사 결과 확인→하자 부정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "보호몰탈두께6mm기준",
      "work_type_major": "방수",
      "work_type_detail": "[공용2.80/2.121/2.129] 지하주차장·PIT·기계실 벽체 보호몰탈 두께 부족 → 액체방수 위 보호몰탈은 6mm 기준(대한건축학회: 지나치게 두꺼우면 탈락·균열). 18mm 아닌 6mm 미달분만 인정",
      "location_category": "공용부분",
      "location_sub": "지하주차장/PIT/기계실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계자: 배수판/무마감 부위의 시멘트몰탈=보호몰탈. 대한건축학회: 보호몰탈 6mm 적정. 건축시방서 18mm는 콘크리트면 기준→적용 불가",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "01292013-201-0004101", "period": "2013.10.10~2014.10.9(1년)", "amount": 1289682408, "year": "1년차"},
    {"bond_no": "01292013-201-0004102", "period": "2013.10.10~2015.10.9(2년)", "amount": 3224206023, "year": "2년차"},
    {"bond_no": "01292013-201-0004103", "period": "2013.10.10~2016.10.9(3년)", "amount": 2579364827, "year": "3년차"},
    {"bond_no": "01292013-201-0004104", "period": "2013.10.10~2017.10.9(4년)", "amount": 1934523613, "year": "4년차"},
    {"bond_no": "01292013-201-0004105", "period": "2013.10.10~2018.10.9(5년)", "amount": 1934523613, "year": "5년차"},
    {"bond_no": "01292013-201-0004106", "period": "2013.10.10~2023.10.9(10년)", "amount": 1934523613, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "송도국제화복합단지개발",
      "area_type": "사업주체 단독(전체 하자보수비 기준)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 4170609143,
      "repair_cost_adjusted": 3336487314,
      "joint_liability_amount": None,
      "final_liability_amount": 3336487314
    },
    {
      "responsible_party": "롯데건설+한진중공업(연대, 시행사와 공동)",
      "area_type": "채권자대위(시행사 무자력)→시공사 공동불법행위. VAT 38.77% 과세분 공제 적용",
      "warranty_year": "전체",
      "repair_cost_subtotal": 3218891301,
      "repair_cost_adjusted": 2575113040,
      "joint_liability_amount": None,
      "final_liability_amount": 2575113040
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "하자보수보증금(1~10년차, 사용검사후 하자만)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 553314293,
      "repair_cost_adjusted": 449402101,
      "joint_liability_amount": 442651434,
      "final_liability_amount": 449402101
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "별지1~3(1심판결문 인용)",
    "extraction_confidence": "high",
    "extraction_notes": "2심 판결(서울고법). 핵심법리: (1)하자담보책임기간=하자발생기간이지 제척기간 아님(대법원2020다264508). (2)개정집합건물법§9의2 부칙§3: 시행 전 분양된 건물→구법 적용(인도일로부터 10년 제척). (3)준공도면 기준 하자판정(대법원2012다18762). (4)채권자대위→피보전채권 초과분 각하. (5)부가가치세: 85㎡이하(61.23%) 면세→공제불가, 초과(38.77%) 과세→공제. 책임제한 80%. 시공사 연대+시행사 공동. 보증공사는 사용검사후 하자만(공동442,651,434원+단독6,750,667원). 감정인 김관호."
  }
}

outpath = os.path.join('structured_v2', 'P026_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p026, f, ensure_ascii=False, indent=2)
print(f'P026 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
