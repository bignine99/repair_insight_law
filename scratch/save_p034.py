import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p034 = {
  "project": {
    "project_id": "P034",
    "case_no": "2020나2001071",
    "case_no_1st": "2017가합582096",
    "case_name": "손해배상(기)",
    "project_name": "해솔마을7단지롯데캐슬아파트",
    "location": "파주시 가온로 205 (와동동)",
    "total_units": 1880,
    "total_buildings": None,
    "use_approval_date": "2014-11-29",
    "lawsuit_date": "2017-12-14",
    "judgment_date": "2020-09-24",
    "court_name": "서울고등법원",
    "court_division": "제22민사부",
    "instance": "2심"
  },
  "parties": [
    {
      "party_name": "해솔마을7단지롯데캐슬 입주자대표회의",
      "party_role": "원고_항소인겸피항소인",
      "representative": "이도영",
      "law_firm": "변호사 한성경",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9116
    },
    {
      "party_name": "한국자산신탁 주식회사",
      "party_role": "피고_피항소인겸항소인_분양자(수탁자)",
      "representative": "김규철",
      "law_firm": "법무법인 민주",
      "construction_scope": "분양자(신탁계약 수탁자). 집합건물법§9+민법§667 하자담보책임. 신탁계약 미종료→분양자 지위 유지",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_피항소인_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 민주",
      "construction_scope": "시공사(수급인). 피보전채권 부존재(한국자산신탁 무자력 미증명)→소 각하",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "인창건설 주식회사",
      "party_role": "피고_피항소인_위탁자(시행사)",
      "representative": "한정숙",
      "law_firm": None,
      "construction_scope": "위탁자. 신탁계약 미종료→분양자 지위 없음→청구 기각",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_피항소인겸항소인_보증공사",
      "representative": "이재광",
      "law_firm": "법무법인 민주",
      "construction_scope": "하자보수보증금 지급 의무(보증계약)",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "무늬코트상도_뿜칠공법",
      "work_type_major": "마감",
      "work_type_detail": "[공용10-01] 계단실/EV홀 무늬코트 상도코팅 50%만 시공→미시공 하자 인정. 단, 보수비는 롤러칠(97,632,550원)이 아닌 뿜칠 공법(60,724,597원)으로 감액 인정. 사유: ①설계도서 특정공법 미지시, ②뿜칠=균일도막+작업능률 우수, ③실무적으로 뿜칠 주로 적용, ④당초 뿜칠시공→보수도 동일기준",
      "location_category": "공용부분",
      "location_sub": "각동 계단실/EV홀",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "상도코팅 50%만 시공→물/잉크 흡수→사용승인도면상 도료 미시공 확인. 뿜칠 공법 기준 보수비로 감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "액체방수_건축시방서기준",
      "work_type_major": "방수",
      "work_type_detail": "[공용11-08,11-09,11-12,11-15,11-16,전용11-02,11-03] 지하PIT/주차장/부속실/욕실/발코니 액체방수 누락·축소시공. 건축시방서(벽6~9mm, 바닥10~15mm) 기준 적용→표준시방서보다 우선. 다만 노무비=액체방수 전체 공정의 30%로 제한",
      "location_category": "공용+전유",
      "location_sub": "지하PIT·주차장·욕실·발코니",
      "defect_type": "미시공",
      "warranty_year": "변경시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축시방서 두께기준>표준시방서. 착오 기재 주장 배척. 지하PIT 벽체 누수흔적 확인. 노무비 30% 제한",
        "secondary_causes": ["국토교통부고시 2012-533호: 건축시방서>표준시방서"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "층간균열_내벽충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1-03] 계단실/EV홀 균열→외벽과 내벽 관통 부위→내벽에도 충전식 보수 적용. 건설감정실무(2016) '비고'란 외벽 기재는 내벽 배제 취지 아님. 표면처리만 시 균열 재발생·콘크리트 내구성 저하·철근 부식 우려",
      "location_category": "공용부분",
      "location_sub": "각동 계단실/EV홀",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "외벽·내벽 관통 균열→내벽도 충전식 보수 필요. 표면처리만으로는 균열 재발·구조체 열화 우려",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "옥상복합방수_도막방수제외",
      "work_type_major": "방수",
      "work_type_detail": "[공용11-06,11-20] 옥상 바닥 복합방수 중 도막방수 누락/축소→설계도면에 구체적 재료·규격 미지시. 건축시방서: 아스팔트계 방수만 기재→우레탄 도막방수재 지시 아님. 감정인 2차 보완: '아스팔트 방수 시공으로 검토, 사용승인도면 기재 착오'→하자 제외",
      "location_category": "공용부분",
      "location_sub": "각동·관리동 옥상",
      "defect_type": "미시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도면에 '복합(시트+도막)방수' 기재되나 구체적 재료 미지시. 건축시방서=아스팔트 방수만 기재. 감정인 보완: 사용승인도면 기재 착오→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {
      "bond_type": "하자보수보증(1년차)",
      "issuer": "주택도시보증공사",
      "bond_amount": 1263095497,
      "coverage_period": "1년차",
      "claimed_amount": 182764970,
      "judgment_amount": 182764970,
      "status": "인용(보증한도 이내)"
    },
    {
      "bond_type": "하자보수보증(2년차)",
      "issuer": "주택도시보증공사",
      "bond_amount": 3157738748,
      "coverage_period": "2년차",
      "claimed_amount": 422272756,
      "judgment_amount": 422272756,
      "status": "인용(보증한도 이내)"
    },
    {
      "bond_type": "하자보수보증(3년차)",
      "issuer": "주택도시보증공사",
      "bond_amount": 2526190995,
      "coverage_period": "3년차",
      "claimed_amount": 16503822,
      "judgment_amount": 16503822,
      "status": "인용(보증한도 이내)"
    },
    {
      "bond_type": "하자보수보증(4년차)",
      "issuer": "주택도시보증공사",
      "bond_amount": 1894643246,
      "coverage_period": "4년차",
      "claimed_amount": 199380666,
      "judgment_amount": 199380666,
      "status": "인용(보증한도 이내)"
    },
    {
      "bond_type": "하자보수보증(5년차)",
      "issuer": "주택도시보증공사",
      "bond_amount": 1894643246,
      "coverage_period": "5년차",
      "claimed_amount": 35415519,
      "judgment_amount": 35415519,
      "status": "인용(보증한도 이내)"
    },
    {
      "bond_type": "하자보수보증(10년차)",
      "issuer": "주택도시보증공사",
      "bond_amount": 1894643246,
      "coverage_period": "10년차",
      "claimed_amount": 313054627,
      "judgment_amount": 313054627,
      "status": "인용(보증한도 이내)"
    }
  ],
  "liability_aggregation": [
    {
      "responsible_party": "한국자산신탁(수탁자=분양자)",
      "area_type": "전체(채권양도세대 91.16% 기준 산정)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 3648006029,
      "repair_cost_adjusted": 2736004521,
      "joint_liability_amount": None,
      "final_liability_amount": 2736004521
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "보증계약(사용검사 후 하자, 보증한도 이내)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 1559189814,
      "repair_cost_adjusted": 1169392360,
      "joint_liability_amount": 1081293287,
      "final_liability_amount": 1169392360
    }
  ],
  "metadata": {
    "total_defect_items_found": 4,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분), 별지2(전유부분), 별지3(세대별 채권양도내역 및 전유부분 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)2심 판결(서울고법). 신탁구조→한국자산신탁=수탁자=분양자(신탁계약 미종료), 인창건설=위탁자→분양자 지위 없음→기각. (2)롯데건설=시공사→채권자대위 요건(한국자산신탁 무자력) 미증명→소 각하. (3)보증공사와 분양자 중첩관계: 동일 하자 보수를 위해 존재→어느 한 쪽 이행 시 다른 쪽 소멸(대법원2012다107662). 공동지급 1,081,293,287원 + 단독지급 88,099,073원. (4)무늬코트: 뿜칠 공법 감액(97M→60M). (5)액체방수: 건축시방서>표준시방서, 노무비 30% 제한. (6)옥상 복합방수: 우레탄 도막방수 설계 착오→하자 제외. (7)가지급금 반환: 한국자산신탁 858,986,921원, 보증공사 18,851,034원. (8)1심 대비 감액(무늬코트 뿜칠+옥상방수 제외+노무비 제한). OCR 품질: 중간(바코드 문구·일부 한자 깨짐 있으나 핵심 수치 판독 가능)."
  }
}

outpath = os.path.join('structured_v2', 'P034_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p034, f, ensure_ascii=False, indent=2)
print(f'P034 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
