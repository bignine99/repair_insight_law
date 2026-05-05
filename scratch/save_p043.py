import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p043 = {
  "project": {
    "project_id": "P043",
    "case_no": "2018가합543432",
    "case_name": "하자보수금 등",
    "project_name": "부천아이파크아파트",
    "location": "부천시 평천로 679(약대동)",
    "total_units": 1613,
    "total_buildings": 23,
    "use_approval_date": "2014-06-30",
    "final_use_approval_date": "2017-07-31",
    "lawsuit_date": "2018-06-28",
    "judgment_date": "2022-01-13",
    "court_name": "서울중앙지방법원",
    "court_division": "제28민사부"
  },
  "parties": [
    {
      "party_name": "부천아이파크아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "안향숙(회장)",
      "law_firm": "법무법인 산하, 법무법인 황해",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.948
    },
    {
      "party_name": "약대주공아파트주택재건축정비사업조합",
      "party_role": "피고_재건축조합(분양자)",
      "representative": "이동혁(조합장)",
      "law_firm": None,
      "construction_scope": "분양자. 2011.8경 수분양자들에게 분양. 구 집합건물법§9→분양자 하자담보책임. 원고의 채권양도(5차례, 1,531세대/1,613세대)에 의한 피보전채권 보유",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "에이치디씨현대산업개발 주식회사",
      "party_role": "피고_시공사(채권자대위)",
      "representative": "김대철, 권순호",
      "law_firm": "법무법인(유한) 한별",
      "construction_scope": "시공사. 조합으로부터 도급→민법§667 하자담보. 원고는 조합의 시공사에 대한 손해배상청구권을 채권자대위하여 행사. 인적분할(2018.5, 구 현대산업개발→HDC+에이치디씨현대산업개발, 건설사업 포괄 승계)",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증",
      "representative": "이재광",
      "law_firm": "법무법인(유한) 한별",
      "construction_scope": "하자보수보증계약(1~10년, 6건). 보증채권자: 부천시장→입주자대표회의로 변경. 보증기간 이전 하자 면책",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "벽타일_뒤채움부족_제외",
      "work_type_major": "마감",
      "work_type_detail": "[전유미시공2] 벽타일 뒤채움 부족→감정인: 20~40% 부착→부착강도 부족으로 탈락 우려. 법원: 공인시험 결과 4kgf/㎠ 이상 적합→탈락 우려 불인정→제외(52,807,022원)",
      "location_category": "전유부분",
      "location_sub": "욕실 벽체",
      "defect_type": "마감",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "공인시험결과 접착력 기준 충족→뒤채움 비율 불문→하자 아님",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "승강기홀_바닥타일_부착강도부족",
      "work_type_major": "마감",
      "work_type_detail": "[공용추가7] 승강기홀/계단실 바닥타일 부착강도 부족→평균 1.6625kgf/㎠(기준 4kgf/㎠). 피고: ①외장타일 규정만 적용, ②표본 부족(8개소), ③준공 3.5년 경과→신축 기준 부적용. 법원: ①시방서09010→타일공사 전반 적용(0.39MPa≈4kgf/㎠), ②양측 합의 표본→합리적, 전 샘플 미달→대표성 인정, ③시일 경과만으로 저하 과학적 근거 없음→604,594,763원 인정",
      "location_category": "공용부분",
      "location_sub": "각동 승강기홀/계단실",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "타일 부착강도 전 샘플 기준 미달(4kgf/㎠ vs 평균1.66)→시공당시부터 부착강도 부족 변경시공 하자",
        "secondary_causes": ["관리사무소 2016.12.15부터 지속 보수작업→시공시 하자 추정 강화"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "지하주차장_액체방수_두께부족",
      "work_type_major": "방수",
      "work_type_detail": "[공용추가27] 지하주차장 지하2층 바닥 액체방수 두께부족+방수층 축소시공→1,112,139,828원. 피고: 재료마감표 vs 단면상세도 상충→배수판+무근콘크리트 정상시공. 법원: 재료마감표가 기본 설계도서, 단면상세도와 양립 가능→액체방수 미시공=시공상 하자. 건축시방서 벽6~9mm/바닥10~15mm→표준시방서(4mm)보다 상위 적용",
      "location_category": "공용부분",
      "location_sub": "지하주차장 지하2층",
      "defect_type": "방수",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "재료마감표 기준 시공 지시 有+건축시방서(특별시방서)>표준시방서→두께 기준 적용",
        "secondary_causes": ["재료마감표=가장 기본적인 설계도서→단면도와 상충 아닌 양립"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "결로곰팡이_시공상하자",
      "work_type_major": "단열",
      "work_type_detail": "[전유8] 결로·곰팡이→피고: 단열재 두께 정상→사용상 과실. 법원: 단열재 정상≠결로 방지, 결로방지페인트·환풍기 등 추가 시공 주의의무→시공상 하자 인정(78,277,337원). 사용상 잘못→책임제한에서 반영",
      "location_category": "전유부분",
      "location_sub": "각 세대",
      "defect_type": "단열",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "단열재 정상시공≠결로방지 완전→시공사 결로방지 추가조치 의무→시공상 하자",
        "secondary_causes": ["사용상 잘못 가능성→책임제한 사유로 고려"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "준공내역서_하자판정기준",
      "work_type_major": "기타",
      "work_type_detail": "[공용추가22] 지하주차장 천장 무기질 뿜칠두께 부족→피고: 준공내역서는 하자판단 기준 아님. 법원: 주택법시행령§23①→수량산출서=설계도서 포함, 준공내역서=설계변경 반영 수량산출서→하자판정 기준 가능(24,126,230원). 계단실 설계착오 상충도 설계착오→시공사 선택시공≠하자",
      "location_category": "공용부분",
      "location_sub": "지하주차장 천장 등",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공내역서=설계도서(수량산출서)→다른 도면 누락시 하자 판정 기준 가능",
        "secondary_causes": ["동일 도면 내 설계착오 상충→시공사 선택시공≠하자(별도 항목)"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "대피공간_도어체크_미시공",
      "work_type_major": "마감",
      "work_type_detail": "[전유미시공6] 대피공간 도어체크 미시공→88,653,400원. 피고: 준공도면·시방서 미지시+2018.1.23 이후 유권해석. 법원: 건축법시행령§46④+방화구획규칙§14②→갑종방화문=닫힌상태 유지 필수→도어체크 필수. 법제처 2018.1.22 해석=참고자료, 규정 자체는 사업계획승인 당시 존재→하자 인정. 1~3층도 설계도면에 대피공간 방화문 설치 지시→포함",
      "location_category": "전유부분",
      "location_sub": "각 세대 대피공간",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "갑종방화문=닫힌상태 필수→도어체크 미시공=시공상 하자. 관련 규정 사업승인 당시 존재",
        "secondary_causes": ["1~3층: 설계도면에 대피공간+방화문 지시→동일 적용"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "수목_고사_미식재",
      "work_type_major": "조경",
      "work_type_detail": "[공용토목/조경12] 수목 고사(296M)+고사절단(72M)+미식재·규격불량(121M)→피고: ①수목자체불량·천재지변, ②절단목 원인미증명, ③추가식재 공제, ④군식기준. 법원: ①단기고사→시공하자 추정(하자보수요청공문 지속), ②고사목 제거 합리적→시공하자 추정, ③임의수종변경 합의없음→공제불가, ④군식 밀도 미달 자료 없음→단식 타당",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "조경",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "일괄관리 수목 중 일부만 고사→시공시 하자 추정. 고사목 절단도 동일 사유",
        "secondary_causes": ["유지관리 잘못 일부 개입 가능→책임제한 사유"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "소멸시효_주장_배척",
      "work_type_major": "기타",
      "work_type_detail": "피고: ①2~5차 채권양도세대 5년 소멸시효 완성, ②추가감정 하자항목 시효완성. 법원: ①소장에서 청구확장 의사표시+단일한 하자보수에 갈음한 손해배상청구권→소 제기일(2018.6.28) 전부 시효중단(대법원 2019다223723). ②동일 논리→추가감정 포함 전부 시효중단",
      "location_category": "기타",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "청구확장 의사표시→단일 채권 전부에 대한 재판상 청구→시효중단",
        "secondary_causes": ["대법원 2020.2.6. 2019다223723 판결 인용"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "부가가치세_공제_배척",
      "work_type_major": "기타",
      "work_type_detail": "피고: 국민주택규모 초과 분양세대 VAT 공제. 법원: 조합→원고(입주자대표회의=사업자 아님) 지급→매출세액 공제/환급 불가+귀책사유 없음→VAT 공제 불가(대법원 2016.3.24. 2014다219279)",
      "location_category": "기타",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "입주자대표회의=사업자 아님→조합의 VAT 공제/환급 불가+귀책사유 없음→불공제",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 914148454, "coverage_period": "1년차", "judgment_amount": 602128569, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 2285371133, "coverage_period": "2년차", "judgment_amount": 1167977292, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1828296906, "coverage_period": "3년차", "judgment_amount": 32118711, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 1371222679, "coverage_period": "4년차", "judgment_amount": 287722989, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 1371222679, "coverage_period": "5년차", "judgment_amount": 37442050, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 1371222679, "coverage_period": "10년차", "judgment_amount": 1028078435, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "재건축조합(분양자, 피고1)",
      "area_type": "채권양도세대(1,531세대, 94.8%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 8872608796,
      "joint_liability_amount": None,
      "final_liability_amount": 8872608796,
      "notes": "조합→원고에 대한 직접 손해배상(분양자 하자담보책임). 별도 책임제한 미적용(판결문: 조합에 대한 청구에는 별도 책임비율 미기재→주문상 전액 인용, 피대위채권의 범위로 기능)"
    },
    {
      "responsible_party": "HDC현대산업개발(시공사, 피고2, 채권자대위)",
      "area_type": "채권양도세대(1,531세대, 94.8%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 7401884432,
      "repair_cost_adjusted": 5181319102,
      "joint_liability_amount": 5181319102,
      "final_liability_amount": 5181319102,
      "notes": "공용(5,756M×채권양도비율)+전유(1,639M)+안전관리비(5.3M)=7,401M→70%=5,181M. 조합과 공동(부진정연대). 원고→조합 대위→시공사 청구"
    },
    {
      "responsible_party": "주택도시보증공사(보증, 피고3)",
      "area_type": "사용승인 후 하자(보증기간별, 70% 제한)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 3160817046,
      "repair_cost_adjusted": 2212571932,
      "joint_liability_amount": 2108647669,
      "final_liability_amount": 2212571932,
      "notes": "공동: 2,108,647,669원(채권양도세대 사용승인후 하자 3,012M×70%). 단독: 103,924,263원(비양도세대 보증분). 합계: 2,212,571,932원"
    }
  ],
  "metadata": {
    "total_defect_items_found": 9,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 하자목록별 보수비 집계표, 6,072,401,677원), 별지2(전유부분 하자목록별 보수비 집계표, 1,713,021,388원), 별지5(채권양도세대 전유부분 하자보수비 일람표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)채권자대위 구조: 원고(입주자대표회의)→조합(분양자)의 시공사에 대한 하자보수청구권 대위행사. 조합 무자력이 아니라 '대위' 방식. (2)책임제한 70%: 임시사용승인일→감정 착수까지 4년9개월~6년4개월 경과+자연노화+관리상 잘못→70% 제한(P042 85%, P040 80% 대비 낮음). (3)타일 부착강도: 시방서09010 접착력시험 0.39MPa≈4kgf/㎠→내장타일에도 적용. 전 샘플 미달(평균 1.66)+관리사무소 2016.12부터 지속보수→시공당시 하자 인정. (4)준공내역서=설계도서: 주택법시행령§23①→수량산출서=설계도서 포함→하자판정 기준 가능. (5)대피공간 도어체크: 갑종방화문 닫힌상태 유지 의무→도어체크 필수(2018.1 유권해석 전 시공이라도). (6)설계착오(재료마감표 vs 평면상세도 상충): 설계착오=시공사 선택시공≠하자→제외. (7)소멸시효: 단일 채권+청구확장 의사→소 제기일 전부 시효중단. (8)VAT 공제불가: 입주자대표회의=비사업자+귀책사유 없음→불공제. (9)어린이시설 곰팡이: 하자담보책임기간(1년) 경과후 추가감정→하자담보기간 내 발생 증거 부족→제외. (10)층간균열 0.3mm 미만: 충전식 보수방법 적용→서울중앙지법 건설감정실무(2016) 인용. 감정인 미상. 총 하자보수비 7,790,772,065원(=공용6,072M+전유1,713M+안전관리비5.3M)."
  }
}

outpath = os.path.join('structured_v2', 'P043_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p043, f, ensure_ascii=False, indent=2)
print(f'P043 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
