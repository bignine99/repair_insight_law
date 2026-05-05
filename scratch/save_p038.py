import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p038 = {
  "project": {
    "project_id": "P038",
    "case_no": "2021나2031789 (1심: 2018가합501520)",
    "case_name": "손해배상(기)",
    "project_name": "캐슬앤칸타빌아파트",
    "location": "파주시 한빛로 70 (야당동)",
    "total_units": None,
    "total_buildings": None,
    "use_approval_date": "2012-07-30",
    "lawsuit_date": "2018-01-02",
    "judgment_date": "2022-10-13",
    "court_name": "서울고등법원 (2심)",
    "court_division": "제21민사부",
    "first_instance_court": "서울중앙지방법원",
    "first_instance_date": "2021-07-14"
  },
  "parties": [
    {
      "party_name": "캐슬앤칸타빌아파트입주자대표회의",
      "party_role": "원고(피항소인)",
      "representative": "김영국",
      "law_firm": "법무법인(유한) 영진",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9836
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고(항소인)_시공사",
      "representative": "하석주",
      "law_firm": "법무법인 남산",
      "construction_scope": "시공사. 롯데공구 담당. 공용3,723,729,851원+전유623,369,328원=4,347,099,179원. 구 집합건물법§9① 하자담보책임(분양자+시공사 공동)",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 대원",
      "party_role": "피고(항소인)_시공사",
      "representative": "전응식",
      "law_firm": "법무법인 남산",
      "construction_scope": "시공사. 대원공구 담당. 공용3,584,135,057원+전유992,008,135원=4,576,143,192원",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고(항소인)_보증공사",
      "representative": "김선덕",
      "law_firm": "법무법인 남산",
      "construction_scope": "하자보수보증계약. 보증금액 합계 14,009,019,910원",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "조경수미식재_추가식재공제",
      "work_type_major": "조경",
      "work_type_detail": "[공용121] 단지 내 조경수 미식재→감정결과: 미식재 389주(롯데338+대원51)=304,105,344원. 2심 변경: 시공사 추가 식재 528주(롯데304+대원224)=185,542,043원 공제. 고사 vs 미식재 구분 불가(감정=사용승인 후 6년 경과). 추가식재가 고사+미식재 모두 포함→공제 타당. 결과: 롯데=133,164,801원, 대원=0원",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "2심 변경: 추가식재 비용 공제. 사용승인 후 6년 경과→고사/미식재 구분 불가. 추가식재 수량(528주)>고사수량→미식재 보수 포함 추정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "에폭시페인트_두께부족",
      "work_type_major": "마감",
      "work_type_detail": "[공용10,46,78] EV기계실·지하주차장·발전기실 바닥 에폭시 코팅/라이닝 두께 부족→코팅: 표준품셈 0.3mm 기준, 실측 0.15~0.26mm. 라이닝: 표준시방서+제조사 사양 3mm 기준, 실측 0.74~0.84mm→시공비 차액 인정",
      "location_category": "공용부분",
      "location_sub": "지하주차장·기계실·발전기실",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "표준품셈(코팅0.3mm)+표준시방서·제조사사양(라이닝3mm)→실측 대비 현저한 부족→광범위한 들뜸·탈락 발생",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "바닥타일_부착강도부족",
      "work_type_major": "마감",
      "work_type_detail": "[공용17] 계단실·EV홀 벽체·바닥타일 부착강도 부족→표준시방서 기준 0.39N/mm²이상, 실측 0.22N/mm²(7/8개소). 피고 선별 타일 대상으로도 부족→부착강도 부족부분 보수비만 인정",
      "location_category": "공용부분",
      "location_sub": "계단실·EV홀",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "표준시방서 기준 0.39N/mm²→실측 0.22N/mm²→들뜸·탈락 위험→하자",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "무근콘크리트_두께부족",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용45,77] 지하주차장·부속실 바닥 무근콘크리트 두께 부족→사용승인도면 '배수판THK30+무근콘크리트THK150' 별도 표기. 피고: 배수판 포함 150mm 주장. 법원: 평·단면도=배수판30mm+무근콘크리트150mm 별도 표기→각각 시공 의무. 설계자 사후 의견(포함)→사용승인도면 객관적 표기와 불합치→신뢰 불가",
      "location_category": "공용부분",
      "location_sub": "지하주차장·발전기실·저수조·펌프실",
      "defect_type": "부실시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "사용승인도면 평·단면도: 배수판30mm+무근콘크리트150mm→별도 시공 의무. 실측: 롯데109mm, 대원140mm→부족. 설계자 사후의견=객관적 표기 불합치→배척",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "외벽층간균열_충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용344] 옥상·옥탑·외벽 층간균열→0.3mm 미만 미세균열도 포함. 표면처리→재발 위험. 충전식 공법 적용 인정. 구조체 중요 하자→기능·안전·미관 지장",
      "location_category": "공용부분",
      "location_sub": "옥상·옥탑·외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "0.3mm 미만도 온도차·빗물→수축팽창→균열 확대→내구성 저하. 표면처리=재발 위험→충전식 필수",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "방화문_내화성능(1심유지)",
      "work_type_major": "마감",
      "work_type_detail": "방화문 하자보수비 2,042,743,530원(1심 인정 유지). 2심에서 별도 변경 없음",
      "location_category": "공용+전유",
      "location_sub": "방화문",
      "defect_type": "부실시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "1심 인정 유지(2심 변경 없음). 방화문 내화성능 하자 2,042,743,530원",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 1400901990, "coverage_period": "1년차", "judgment_amount": 199675004, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 3502254976, "coverage_period": "2년차", "judgment_amount": 450137204, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 2801803986, "coverage_period": "3년차", "judgment_amount": 94611794, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 2101352986, "coverage_period": "4년차", "judgment_amount": 726094332, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 2101352986, "coverage_period": "5년차", "judgment_amount": 59829171, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 2101352986, "coverage_period": "10년차", "judgment_amount": 546809935, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "롯데건설+대원(시공사, 공동책임)",
      "area_type": "전체(채권양도 98.36%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 10823717081,
      "repair_cost_adjusted": 6494230248,
      "joint_liability_amount": None,
      "final_liability_amount": 6494230248,
      "notes": "2심: 1심 65%→60%로 변경. 조경수 미식재 추가식재비 공제(185,542,043원). 방화문 2,042,743,530원 포함. 가지급물 반환: 852,671,801원"
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "보증계약(사용검사 후 하자, 보증한도 이내, 60% 제한)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 2077157440,
      "joint_liability_amount": 2046022650,
      "final_liability_amount": 2077157440
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분), 별지2-1(전유·롯데공구), 별지2-2(전유·대원공구), 별지3-1(채권양도세대·롯데), 별지3-2(채권양도세대·대원)→총 88페이지 별지",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점(2심 변경): (1)책임제한 1심65%→2심60%로 하향(사용승인 약 10년 경과, 자연노화+관리 과실 기여). (2)조경수 미식재: 추가식재528주>고사219주→미식재 포함 보수 추정→추가식재비 185,542,043원 공제(대원공구=전액 상쇄). (3)에폭시 코팅/라이닝: 표준시방서+제조사 사양→코팅0.3mm, 라이닝3mm 기준 적용. (4)바닥타일 부착강도: 표준시방서 0.39N/mm²→실측0.22N/mm²→하자. (5)무근콘크리트: 배수판+무근콘크리트=별도 시공 의무(설계자 사후의견 배척). (6)외벽층간균열: 0.3mm미만도 충전식. (7)2공구 시공(롯데+대원): 하자보수비 공구별 별도 산정. (8)가지급물반환: 1심 가집행금 8,237,153,853원 중 초과분 852,671,801원 반환. (9)1심 판결 대부분 인용(민소법§420). 감정인 이종서(1심)."
  }
}

outpath = os.path.join('structured_v2', 'P038_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p038, f, ensure_ascii=False, indent=2)
print(f'P038 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
