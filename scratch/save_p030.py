import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p030 = {
  "project": {
    "project_id": "P030",
    "case_no": "2017가합575944",
    "case_name": "손해배상(기)",
    "project_name": "e편한세상광교아파트",
    "location": "수원시 영통구 센트럴타운로 76(이의동)",
    "total_units": 1970,
    "total_buildings": 22,
    "use_approval_date": "2012-12-06",
    "lawsuit_date": "2017-11-06",
    "judgment_date": "2021-02-10",
    "court_name": "서울중앙지방법원",
    "court_division": "제23민사부"
  },
  "parties": [
    {
      "party_name": "e편한세상광교 입주자대표회의",
      "party_role": "원고",
      "representative": "봉성재",
      "law_firm": "변호사 김남식, 추효정",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9175
    },
    {
      "party_name": "광교럭키세븐 주식회사",
      "party_role": "피고_분양자(청산완료)",
      "representative": "이우재(청산인)",
      "law_firm": None,
      "construction_scope": "분양자(2013.12.23. 주주총회결의 청산종결, 무자력)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "대림산업 주식회사",
      "party_role": "피고_시공사(채권자대위)",
      "representative": "김재율, 강영국",
      "law_firm": "법무법인 양헌",
      "construction_scope": "시공사(수급인). 채권자대위→분양자(광교럭키세븐) 무자력→보전필요성 충족",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증공사",
      "representative": "김선덕",
      "law_firm": "법무법인 양헌",
      "construction_scope": "하자보수보증(1~10년차, 4년차 포함)",
      "liability_ratio": 0.80,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "외벽균열일위대가감액",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1-1~1-11] 각동 외벽·옥상·계단실·지하층 균열 → 감정인 일위대가 중 일부 자재 물가자료 대비 과다→감액. 외벽 0.3mm미만 층간균열→표면처리 보수공법 적용(누수 미확인)",
      "location_category": "공용부분",
      "location_sub": "외벽/옥상/계단실/지하층",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 인정 물가자료 단가 적용. 층간 0.3mm미만: 누수 미확인→표면처리공법(충전식 아님). 기타 층간균열: 충전식 유지",
        "secondary_causes": ["건설감정실무(2016) 균열 일위대가 기준"],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "벽타일뒤채움부족_70기준",
      "work_type_major": "타일",
      "work_type_detail": "[공용11-3/전유11-4] 벽타일 뒤채움 부족 → 사용승인도면에 '떠붙이기 뒷채움 70~80%' 표기→70%기준 적용(100%→70%로 감액). 일부 보수시 규준틀 불필요→추가 감액",
      "location_category": "공용+전유",
      "location_sub": "욕실/부대복리시설",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "사용승인도면 마감표 '뒷채움70~80%' 명시→70% 기준으로 하자 판단. 감정인 100%기준 과다→감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "액체방수두께부족_4mm기준",
      "work_type_major": "방수",
      "work_type_detail": "[전유11-2/11-3] 세대 욕실 벽체 액체방수 → 감정보완: 4mm이상이면 방수성능 만족→4mm 기준 부족분만 하자. 발코니/대피공간은 0원(부족 미인정)",
      "location_category": "전유부분",
      "location_sub": "세대 욕실/발코니",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정보완: 4mm이상→방수성능 만족. 4mm 기준 부족분만 하자보수비 인정. 기존 7~8mm기준→4mm로 감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "우레탄방수두께부족_옥상",
      "work_type_major": "방수",
      "work_type_detail": "[공용11-7/11-9] 옥상 노출우레탄 치켜올림/두께부족 → 방수높이는 허용오차 이내→두께부족분만 인정. 마감코팅·프라이머는 기완료→제외",
      "location_category": "공용부분",
      "location_sub": "각동 옥상/옥탑",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정보완: 방수높이=허용오차 이내→높이부족 미인정. 두께부족만 인정. 마감코팅·프라이머 기완료→제외",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "무늬코트상도코팅미시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용10-1] 각동 EV홀 무늬코트 상도 코팅 미시공 → 설계도면 마감표=수성페인트. 피고가 상향시공(무늬코트)→미시공이 하자 아님. 0원",
      "location_category": "공용부분",
      "location_sub": "각동 EV홀",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도면=수성페인트. 피고가 상향시공으로 무늬코트 시공→코팅 미시공은 하자 아님",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "조적벽체몰탈두께불인정",
      "work_type_major": "마감",
      "work_type_detail": "[공용11-1/전유11-6] EV홀·계단실·세대 조적벽체 몰탈바르기 두께부족 → 3회바름 명기 미확인→2회바름 가능, 기준11mm→피고13mm이상 시공→하자 불인정. 0원",
      "location_category": "공용+전유",
      "location_sub": "EV홀/계단실/세대",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도면에 3회바름 미명기→2회바름 가능(기준11mm). 피고 13mm이상 시공→기준 충족→하자 불인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "소화전함호스걸이불인정",
      "work_type_major": "소방",
      "work_type_detail": "[공용10-22] 소화전함 내 호스걸이 미시공 → 설치의무규정 없음+미설치해도 사용·유지관리 문제없음→하자 불인정. 0원",
      "location_category": "공용부분",
      "location_sub": "각동/지하주차장",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "호스걸이 설치의무규정 없음. 미설치해도 소화전함 기능·유지관리 문제없음→하자 불인정",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "싱크대하부마감미시공",
      "work_type_major": "마감",
      "work_type_detail": "[전유10-1] 세대 싱크대 하부 벽체·바닥 마감 미시공 → 실내재료마감표 비고란 '씽크대 하부 및 벽체 등 은폐부위 제외' 명시→하자 불인정. 0원",
      "location_category": "전유부분",
      "location_sub": "세대 주방",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "실내재료마감표에 '은폐부위 제외' 명시→설계의도상 미시공 적법",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "거울부식변색_몰딩감액",
      "work_type_major": "마감",
      "work_type_detail": "[전유9-1] 세대 욕실 거울 부식/변색 → 하자 인정하되, 거울교체→몰딩설치로 보수방법 변경→감액. 사용상·관리상 하자 병합→책임제한에서 고려",
      "location_category": "전유부분",
      "location_sub": "세대 욕실",
      "defect_type": "부실시공",
      "warranty_year": "1년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "거울 교체 대신 몰딩설치로 보수 가능→감액. 사용상·관리상 하자 병합 가능성→책임제한 고려",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.80
      }
    },
    {
      "defect_id": "피보전채권초과각하",
      "work_type_major": "기타",
      "work_type_detail": "채권자대위소송: 피보전채권(2,178,113,790원) 초과 청구(4,295,139,971원)→당사자적격 없음→각하",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "DISMISSED",
      "cause_profile": {
        "primary_cause": "대위소송: 피보전채권액(공용91.75%+전유 채권양도세대×80%) 초과분→당사자적격 없음→각하",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "제01212012-201-0007101호", "period": "사용검사일~1년", "amount": 1713655500, "year": "1년차"},
    {"bond_no": "제01212012-201-0007102호", "period": "사용검사일~2년", "amount": 4284138750, "year": "2년차"},
    {"bond_no": "제01212012-201-0007103호", "period": "사용검사일~3년", "amount": 3427311000, "year": "3년차"},
    {"bond_no": "제01212012-201-0007104호", "period": "사용검사일~4년", "amount": 2570483250, "year": "4년차"},
    {"bond_no": "제01212012-201-0007105호", "period": "사용검사일~5년", "amount": 2570483250, "year": "5년차"},
    {"bond_no": "제01212012-201-0007106호", "period": "사용검사일~10년", "amount": 2570483250, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "광교럭키세븐(분양자)+대림산업(시공사) 공동",
      "area_type": "분양자-시공사 공동책임. 공용(91.75%)+전유(1,806세대). 채권자대위: 분양자 무자력→시공사 직접청구",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2722642238,
      "repair_cost_adjusted": 2178113790,
      "joint_liability_amount": None,
      "final_liability_amount": 2178113790
    },
    {
      "responsible_party": "주택도시보증공사(공동+단독)",
      "area_type": "보증보험. 사용검사후 1~10년차(4년차 보증 포함). 공동1,164,865,677원 + 단독98,080,918원",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 1262946595,
      "joint_liability_amount": 1164865677,
      "final_liability_amount": 1262946595
    }
  ],
  "metadata": {
    "total_defect_items_found": 10,
    "has_appendix_table": True,
    "appendix_pages": "별지1~4(공용부분 하자목록, 전유부분 하자목록, 채권양도세대 목록, 미양도세대 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)분양자(광교럭키세븐) 2013.12.23 청산종결→무자력→채권자대위 보전필요성 인정. (2)시공사(대림산업)=수급인, 분양자와 공동책임(민법§667~671). (3)층간균열: 누수 미확인시 0.3mm미만→표면처리(P028·P029와 달리 충전식 불적용). (4)벽타일 뒤채움: 사용승인도면 '70~80%' 명기→70% 기준(100%→70%로 감액). (5)액체방수: 4mm기준으로 부족분만 인정(P028·P029 7~8mm기준과 상이). (6)무늬코트: 설계=수성페인트→상향시공(무늬코트)→미시공 하자 불인정. (7)싱크대하부: 설계마감표 '은폐부위제외'→미시공 적법. (8)거울: 교체→몰딩으로 감액. (9)4년차 보증계약 별도 존재. (10)퇴직공제부금·환경보전비·이윤15%→감정결과 존중(책임제한에서 고려). 책임제한80%. 감정인 백관엽. 지연이자: 판결선고일까지 민법/상법 연5~6%, 이후 소촉법 연12%."
  }
}

outpath = os.path.join('structured_v2', 'P030_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p030, f, ensure_ascii=False, indent=2)
print(f'P030 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
