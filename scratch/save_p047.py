import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p047 = {
  "project": {
    "project_id": "P047",
    "case_no": "2018가합571376",
    "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "센트라스아파트",
    "location": "서울 성동구 왕십리로 410(하왕십리동)",
    "total_units": 2529,
    "total_buildings": 30,
    "unit_breakdown": "분양 2,097세대 + 임대 432세대",
    "use_approval_date": "2016-11-29",
    "lawsuit_date": "2018-11-19",
    "judgment_date": "2022-05-18",
    "court_name": "서울중앙지방법원",
    "court_division": "민사부"
  },
  "parties": [
    {
      "party_name": "센트라스아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "류효정(회장)",
      "law_firm": "변호사 추효정",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.614347
    },
    {
      "party_name": "왕십리뉴타운제3구역주택재개발정비사업조합",
      "party_role": "피고_분양자(조합)",
      "representative": "나진균(조합장)",
      "law_firm": "법무법인 로원(담당변호사 최영동)",
      "construction_scope": "분양자/시행자. 시공사3사와 공동하여 하자보수에 갈음하는 손해배상책임",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "현대건설 주식회사",
      "party_role": "피고_시공사(1공구)",
      "representative": "윤영준",
      "law_firm": "법무법인(유한) 율촌(담당변호사 김남호, 최관수)",
      "construction_scope": "1공구 시공사. 조합과 공동하여 손해배상. 보조참가인: 현대리바트(가구), 현대엘리베이터",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "에스케이에코플랜트 주식회사",
      "party_role": "피고_시공사(2공구)",
      "representative": "박경일",
      "law_firm": "법무법인(유한) 율촌(담당변호사 김남호, 최관수)",
      "construction_scope": "2공구 시공사(구 에스케이건설→2021.5.21 상호 변경). 임대세대 432세대 포함. 조합과 공동하여 손해배상",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 포스코건설",
      "party_role": "피고_시공사(3공구)",
      "representative": "한성희",
      "law_firm": "법무법인(유한) 율촌(담당변호사 김남호, 최관수)",
      "construction_scope": "3공구 시공사. 보조참가인: 현대리바트, 현대엘리베이터, 티센크루프엘리베이터. 조합과 공동하여 손해배상",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증",
      "representative": "이재광(사장)",
      "law_firm": "법무법인(유한) 율촌(담당변호사 김남호, 최관수)",
      "construction_scope": "하자보수보증계약(2년/3년/5년/10년). 보증금액 합계 14,589,695,132원. 지연이자 연6%(상사)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "임대세대_전유_양도불인정",
      "work_type_major": "기타",
      "work_type_detail": "임대 432세대(2공구, 서울특별시 소유)→서울시가 원고에게 양도한 것은 공용부분 하자 손해배상채권만. 전유부분 하자 채권 양도 미인정. 서울주택도시공사 2021.12.7 회신에 의거→임대세대 전유부분 하자보수비 제외",
      "location_category": "전유부분(임대)",
      "location_sub": "2공구 임대 432세대",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "서울시=공용부분 하자 채권만 양도→전유부분 미포함",
        "secondary_causes": ["서울주택도시공사 2021.12.7 회신 근거"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "공용_1공구_균열류",
      "work_type_major": "구조",
      "work_type_detail": "1공구 공용부분: 외벽 균열(0.3mm 미만/이상/습식/층간/망상), 옥상·옥탑 균열, 계단실·E/V홀 균열, 지하PIT 균열, 지하주차장 벽체·천장·바닥 균열, 기계실 균열 등. 별지2-1 집계표에 상세 항목별 금액 기재. 층간균열 206,361,360원이 최대 단일 항목",
      "location_category": "공용부분",
      "location_sub": "1공구 각 동·지하주차장",
      "defect_type": "부실시공",
      "warranty_year": "5년차/10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "시공상 하자로 인한 구조체 균열→별지 집계표 기준 인정",
        "secondary_causes": ["층간균열 206M이 주요 항목"],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "전유_방수_축소시공",
      "work_type_major": "방수",
      "work_type_detail": "전유11-01~03: 욕실 바닥/벽체/발코니·실외기실 액체방수(방수몰탈 공정 누락 등) 누락 및 축소시공. 1공구=85M+250M+118M, 3공구=70M+200M+74M. 전체 약 800M 규모의 대형 방수 하자",
      "location_category": "전유부분",
      "location_sub": "욕실·발코니",
      "defect_type": "방수",
      "warranty_year": "사용검사전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "액체방수 공정 누락·축소시공→대규모 방수 하자",
        "secondary_causes": ["방수몰탈 공정 누락 포함"],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "전유_대피공간_방화문_도어체크",
      "work_type_major": "마감",
      "work_type_detail": "전유10-06: 세대 대피공간 방화문 도어체크 미시공. 1공구=107,603,440원(피고1차감정보완 감액 반영). 3공구=0원(제외됨). 공구별 판단 상이",
      "location_category": "전유부분",
      "location_sub": "세대 대피공간",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "1공구 인정(107M), 3공구 제외",
        "secondary_causes": ["피고 감정보완에 따른 감액"],
        "liability_limit_applied": True,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 2188454270, "coverage_period": "2016.11.29~2018.11.28", "judgment_amount": None, "status": "보증금액 21.8억"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 5835878053, "coverage_period": "2016.11.29~2019.11.28", "judgment_amount": None, "status": "보증금액 58.3억"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 3647423784, "coverage_period": "2016.11.29~2021.11.28", "judgment_amount": None, "status": "보증금액 36.4억"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 2917939025, "coverage_period": "2016.11.29~2026.11.28", "judgment_amount": None, "status": "보증금액 29.1억"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "조합 + 시공사3사(현대건설/SK에코플랜트/포스코건설) 공동",
      "area_type": "채권양도세대(61.4347%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": None,
      "joint_liability_amount": 2633752417,
      "final_liability_amount": 2633752417,
      "notes": "주문: 조합+시공사3사 공동 2,633,752,417원. 그중 201M은 1차(2018.11.21~), 1,916M은 2차분, 511M은 3차(2019.11.6~), 4,845,006원은 4차(2021.10.26~). OCR 본문 누락(페이지9~33)으로 책임제한 비율 미확인→주문금액 기준"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별)",
      "warranty_year": "2~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": None,
      "joint_liability_amount": 1148480120,
      "final_liability_amount": 1946517289,
      "notes": "보증금 합계=1,148,480,120원(공동, 조합+시공사3사와)+798,037,169원(단독)=1,946,517,289원. 공동부분: 201M은 2018.11.13~, 947M은 2018.12.1~. 단독부분: 798M은 2018.12.1~. 보증금 총 14,589,695,132원 대비 실제 인정 1,946M"
    }
  ],
  "metadata": {
    "total_defect_items_found": 4,
    "has_appendix_table": True,
    "appendix_pages": "별지1(차수별 채권양도세대 정리표), 별지2-1(1공구 공용부분 집계표), 별지2-2(2공구 공용부분 집계표), 별지2-3(3공구 공용부분 집계표), 별지3-1(1공구 전유부분 집계표 1,122,700,234원), 별지3-2(2공구 전유부분 집계표), 별지3-3(3공구 전유부분 집계표 775,953,382원)",
    "extraction_confidence": "medium",
    "extraction_notes": "OCR 품질 낮음: 줄바꿈 심각→본문 페이지 9~33이 누락(별지로 분류됨). 115페이지 대형 사건. 핵심쟁점은 주문에서 확인 가능: (1)조합+시공사3사 공동책임 2,633M, (2)보증공사 공동 1,148M+단독 798M=1,946M, (3)채권양도비율 61.4347%(1,649.5세대/2,529세대), (4)4차에 걸친 채권양도(1차799세대→일부철회→최종), (5)임대세대(서울시 소유) 전유부분 채권 양도 미인정(공용부분만), (6)보조참가인: 현대리바트(가구), 현대엘리베이터·티센크루프엘리베이터(승강기), (7)3공구 체제(현대건설/SK에코플랜트/포스코건설), (8)보증계약 4종(2/3/5/10년)→합계 14,589M. 책임제한 비율은 본문 누락으로 미확인(주문금액 기준 역산 필요)."
  }
}

outpath = os.path.join('structured_v2', 'P047_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p047, f, ensure_ascii=False, indent=2)
print(f'P047 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
