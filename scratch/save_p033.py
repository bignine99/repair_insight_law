import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p033 = {
  "project": {
    "project_id": "P033",
    "case_no": "2017가합580380",
    "case_name": "하자보수금 등 청구의 소",
    "project_name": "엑스포힐스테이트1단지아파트",
    "location": "여수시 박람회길 61 (덕충동)",
    "total_units": 1080,
    "total_buildings": 19,
    "use_approval_date": "2012-11-21",
    "lawsuit_date": "2017-12-11",
    "judgment_date": "2020-09-09",
    "court_name": "서울중앙지방법원",
    "court_division": "제45민사부"
  },
  "parties": [
    {
      "party_name": "엑스포힐스테이트1단지 입주자대표회의",
      "party_role": "원고",
      "representative": "차영옥",
      "law_firm": "법무법인 로원",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9861
    },
    {
      "party_name": "한국토지주택공사",
      "party_role": "피고_사업주체(분양자)",
      "representative": "변창흠",
      "law_firm": "변호사 김준엽",
      "construction_scope": "사업주체=건축하여 분양. 집합건물법§9 및 민법§667 하자담보책임",
      "liability_ratio": 0.60,
      "area_assignment_ratio": None
    },
    {
      "party_name": "현대건설 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "박동욱",
      "law_firm": "법무법인(유한) 신원",
      "construction_scope": "시공사(수급인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "동부건설 주식회사",
      "party_role": "피고보조참가인_시공사",
      "representative": "이중길",
      "law_firm": "법무법인(유한) 신원",
      "construction_scope": "시공사(수급인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 태영건설",
      "party_role": "피고보조참가인_시공사",
      "representative": "이재규, 윤석민",
      "law_firm": "법무법인(유한) 신원",
      "construction_scope": "시공사(수급인)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "스프링클러_전면재시공",
      "work_type_major": "기계",
      "work_type_detail": "스프링클러 배관 전면 철거 후 재시공(5,997,487,133원). 누수세대 354세대(2020.7 기준), 비누수세대에서도 산화보호막 미형성+산화유기물 관찰→부식 진행 추정. 에어샌딩 갱생공법 부적정(핀홀 복구 불가, 에폭시 탈락→헤더 막힘 가능)",
      "location_category": "전유부분",
      "location_sub": "전 세대 스프링클러 배관",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "동관 배관 산소농담전지작용+염소 가속→공식(pitting corrosion)→핀홀→누수. 동일재질·동일시공 전 세대 공통 하자. 화재 진압 직결→중요 하자",
        "secondary_causes": ["에어샌딩 갱생공법 부적정(감정인 2020.2.20 회신)", "다른 LH 아파트에서도 동일 누수 발생→관리과실 아님"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "층간균열_충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1-1] 각동 외벽 층간균열→0.3mm 미만도 충전식 공법 적용. 표면처리=표면 은폐, 균열진행·재발위험. 건설감정실무(2016)에 충전식 명시",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층간균열=구조체 균열→중요 하자. 0.3mm 미만도 향후 빗물침투→철근부식→내구력 감소. 표면처리 불충분",
        "secondary_causes": ["건설감정실무(2016) 충전식 명시"],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "트렌치구배불량_인정",
      "work_type_major": "마감",
      "work_type_detail": "[공용6-3,6-4,6-8] 지하주차장·PIT·커뮤니티동 트렌치 구배불량/물고임 → P032와 달리 현장에서 실제 배수불량·물고임 확인→하자 인정(건설감정실무2016: 치핑+방수모르타르 보수)",
      "location_category": "공용부분",
      "location_sub": "지하주차장·PIT·커뮤니티동",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "현장조사 시 실제 물고임·배수불량 확인→위생상·미관상 문제→통상 품질 미달",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "조경수목고사_인정",
      "work_type_major": "조경",
      "work_type_detail": "[공용7-10] 단지 내 조경수목 고사·활착불량·수형불량·규격불량 → 부실시공 아니면 대규모 고사 미발생이 일반적. 관리소홀 근거 없음→하자 인정",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 현장조사→부실시공 아니면 고사 불발생. 관리소홀 근거 없음. 보수식재 완료 확인만으로 전체 보수 완료 단정 불가",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "선보수비용_제외",
      "work_type_major": "기타",
      "work_type_detail": "[공용8-25, 전유8-4] 선보수비용 → 하자발생시기 미특정, 감정인 미확인. 스프링클러 누수 선보수=이중산정. 지출비용 적정성 미인증→하자 제외",
      "location_category": "공용+전유",
      "location_sub": "선보수 항목",
      "defect_type": "기타",
      "warranty_year": "해당없음",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "감정인 현황 미확인, 하자발생시기 미특정. 스프링클러 선보수→별도 산정으로 이중산정→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "EV기계실_상향시공제외",
      "work_type_major": "마감",
      "work_type_detail": "[공용9-12] EV기계실 바닥·걸레받이 마감 일부 미시공이나, 벽체 수성페인트 상향시공(19,891,546원)>하자보수비(5,809,098원)→상향시공 공제→하자 제외",
      "location_category": "공용부분",
      "location_sub": "EV기계실",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "동일 공간 내 상향시공비용>하향시공비용→종합적으로 하향시공 아님→하자 불인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "조경수미식재_추가대체식재공제",
      "work_type_major": "조경",
      "work_type_detail": "[공용9-25] 조경수 미식재 → 추가식재(32,034,245원)+대체식재(13,517,771원)=45,552,016원 > 하자보수비 27,604,910원→공제 후 0원→하자 제외",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "피고가 추가·대체식재한 비용이 미식재 하자보수비 초과→공제 후 잔액 없음→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "액체방수두께_인정",
      "work_type_major": "방수",
      "work_type_detail": "[공용10-8, 전유10-4] 액체방수 상이시공 → 두께 기준 삭제는 측정 어려움 때문이지 두께 무관 아님. 최소 바름두께 필요. 노무비 포함 산정→인정",
      "location_category": "공용+전유",
      "location_sub": "지하PIT 외벽·세대 욕실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "1999 표준시방서 두께규정 삭제=현실적 이유(측정 어려움), 두께와 성능 무관 아님. 최소 바름두께 지켜야 통상적 방수성능 충족. 노무비 포함 정당",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "벽타일뒤채움_100%인정",
      "work_type_major": "마감",
      "work_type_detail": "[전유10-2] 욕실 벽타일 뒤채움 부족 → 건축기술지침 80%는 최소기준, 공극 발생 시 보충 의무. 100% 기준 인정. 공사비 차액=노무비 포함 정당",
      "location_category": "전유부분",
      "location_sub": "세대 욕실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축기술지침: 뒷채움 공극 없이→불가피 시 80% 최소기준→100% 산정 타당. 노무비 포함=시공물량 증가→총 공사비 증가",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    },
    {
      "defect_id": "빌트인기기작동불량_제외",
      "work_type_major": "전기",
      "work_type_detail": "[전유2-1,2-2,2-9] 홈오토·초인종·전자도어락·후드·TV라디오·환풍기 등 → 1,080세대 중 소수(95~99개소)→다수세대 공통 하자 아님. 사용과실 경합→시공 하자 단정 불가→제외",
      "location_category": "전유부분",
      "location_sub": "세대 내 빌트인 기기",
      "defect_type": "기타",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "1,080세대 중 극히 일부(95~99개소)에서만 확인→공통 하자 아님. 제품 내구성+사용과실 경합 가능→시공 하자 단정 불가",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "양변기균열_공통하자인정",
      "work_type_major": "기계",
      "work_type_detail": "[전유2-4] 세대 내 세면기·양변기·욕조 불량 → 총 423개소(양변기 408개소)=비교적 다수 세대 공통→하자 인정. 감정인: 사용검사 후 2년 이내 발생시기 표기",
      "location_category": "전유부분",
      "location_sub": "세대 욕실",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "1,080세대 중 423개소(양변기 408개소)→비교적 다수 공통 하자→시공 하자 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.60
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "한국토지주택공사(사업주체)",
      "area_type": "분양자. 집합건물법§9+민법§667. 피고보조참가인(현대·동부·태영건설)=시공사(수급인)→분양자에게 담보책임",
      "warranty_year": "전체",
      "repair_cost_subtotal": 7913512675,
      "repair_cost_adjusted": 4748107602,
      "joint_liability_amount": None,
      "final_liability_amount": 4748107602
    }
  ],
  "metadata": {
    "total_defect_items_found": 11,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 하자보수비 집계표), 별지2(전유부분 하자보수비 집계표), 별지3(채권양도세대 전유부분 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)스프링클러 배관 전면 재시공 5,997,487,133원(전체 하자보수비의 약75%)→전 세대 공통 하자(동관 산소농담전지작용+공식+핀홀). (2)에어샌딩 갱생공법 부적정(핀홀 복구 불가, 에폭시 탈락→헤더 막힘). (3)피고보조참가인(현대건설·동부건설·태영건설)은 시공사→분양자(LH) 보조참가. (4)책임제한 60%(통상 75~80%보다 낮음: 스프링클러 배관 관리과실 기여 가능성). (5)벽타일 뒤채움 100%, 층간균열 충전식, 액체방수 두께 인정. (6)트렌치 구배불량: P032에서는 불인정이었으나 P033에서는 실제 물고임 확인→인정(판결간 차이). (7)빌트인 기기 작동불량: 소수세대(95~99개소/1080세대)→공통 하자 아님→제외. (8)5차 채권양도(9+1007+3+25+21=1065세대). 감정인 김기홍. 보증공사 피고 아님(LH 단독 피고)."
  }
}

outpath = os.path.join('structured_v2', 'P033_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p033, f, ensure_ascii=False, indent=2)
print(f'P033 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
