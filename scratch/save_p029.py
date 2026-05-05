import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p029 = {
  "project": {
    "project_id": "P029",
    "case_no": "2017가합561969",
    "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "다대푸르지오아파트",
    "location": "부산 사하구 윤공단로 123(다대동)",
    "total_units": 972,
    "total_buildings": 15,
    "use_approval_date": "2012-09-28",
    "lawsuit_date": "2017-09-14",
    "judgment_date": "2019-07-10",
    "court_name": "서울중앙지방법원",
    "court_division": "제23민사부"
  },
  "parties": [
    {
      "party_name": "다대푸르지오아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "강상문",
      "law_firm": "변호사 김남식, 천수이, 신민경",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9335
    },
    {
      "party_name": "다대1주공아파트 재건축정비사업조합",
      "party_role": "분양자(조합, 청산완료)",
      "representative": None,
      "law_firm": None,
      "construction_scope": "분양사업주체(2014.6.2. 청산종결등기 완료, 무자력 추정)",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 대우건설",
      "party_role": "피고_시공사(채권자대위)",
      "representative": "송문선",
      "law_firm": "법무법인 화인",
      "construction_scope": "시공사(수급인). 채권자대위→조합 무자력 인정→보전필요성 충족",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증공사",
      "representative": "김선덕",
      "law_firm": "법무법인 화인",
      "construction_scope": "하자보수보증(1~10년차)",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "욕실거울부식변색",
      "work_type_major": "마감",
      "work_type_detail": "[전유9.01] 세대 욕실 거울 부식/변색 → 습기·세정제 환경 전제 제작의무. 몰딩은 임시방편→교체시공 전제 하자보수비 인정",
      "location_category": "전유부분",
      "location_sub": "세대 욕실",
      "defect_type": "부실시공",
      "warranty_year": "1년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "습기·세정제 상시 노출 환경→이에 적합한 제품 시공의무. 부식은 제품 하자. 관리상 잘못 가능성→책임제한에서 고려",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "옥상도막방수두께부족",
      "work_type_major": "방수",
      "work_type_detail": "[공용11-05] 옥상·옥탑 바닥 시트+도막 복합방수 두께부족(평균2.35mm) → 2013년 시방서 시공두께 규정(4.5mm)은 사용검사일(2012.9.28) 이후 기준→하자 불인정",
      "location_category": "공용부분",
      "location_sub": "각동 옥상/옥탑",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "2013년 시방서 시공두께 기준은 사용검사일(2012.9.28) 이후→소급적용 불가. 설계도면·공사시방서에 두께규정 없음",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "액체방수두께부족",
      "work_type_major": "방수",
      "work_type_detail": "[전유11.01~08/공용11.07~12] 액체방수 누락 및 축소시공 → 1999년 두께기준 폐지되었으나, 정상자재량 시공시 일정두께 확보 불가피. 2013년 4mm=부착강도 측정최소두께. 노무비 포함 인정",
      "location_category": "공용+전유",
      "location_sub": "욕실/지하/옥상",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축표준시방서(1994/1999/2006) 자재소요량 불변. 정상시공시 일정두께 확보 불가피. 현저히 부족→기능상 하자",
        "secondary_causes": ["2013년 4mm=부착강도 측정 최소두께에 불과"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "욕실벽타일뒤채움부족",
      "work_type_major": "타일",
      "work_type_detail": "[전유11.04] 욕실 벽타일 뒤채움 부족(평균64%) → 건축기술지침 80%는 최소기준. 공극 발생시 모르타르 보충의무. 들뜸·탈락 우려→하자 인정",
      "location_category": "전유부분",
      "location_sub": "세대 욕실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축기술지침 80%=최소기준. 공극 불허. 평균64%→구조안전성 저하. 들뜸·탈락 우려",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "층간균열충전식보수",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1.01] 각 동 외벽 층간균열 → 0.3mm미만 포함 충전식 보수. 표면처리=내부처리 불가+재발위험. 서울중앙지법 건설감정실무(2016) 기준 적용",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "구조체 중요 하자. 미세균열도 온도변화→폭 증가→빗물유입→철근부식. 건설감정실무: 층간균열 폭 불문 충전식",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "수목고사조경미식재",
      "work_type_major": "조경",
      "work_type_detail": "[공용8.10/10.09] 수목 고사 60주+조경 미식재 → 고사부분(57,491,253원) 50%감액(28,745,627원), 미식재부분(124,189,047원) 전액인정. 복합원인 인정",
      "location_category": "공용부분",
      "location_sub": "단지 조경",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "고사: 시공잘못+환경요인+관리부주의 복합원인→50%감액. 미식재: 미시공하자→전액인정",
        "secondary_causes": ["고사목 57,491,253원→50%인 28,745,627원으로 제한"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "다채무늬도료상도미시공",
      "work_type_major": "마감",
      "work_type_detail": "[공용10.01] 계단실/EV홀 다채무늬도료 상도코팅 미시공 → 건축표준시방서 코팅제 시공 명시. 하자 인정, 다만 뿜칠공법(저렴)으로 감액(65,741,953원)",
      "location_category": "공용부분",
      "location_sub": "각동 계단실/EV홀",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "표준시방서: 코팅제 시공 명시. 미시공→내구성 저하. 다만 뿜칠공법으로 보수 가능→로울러칠 대비 감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "대피공간도어체크미시공",
      "work_type_major": "방화",
      "work_type_detail": "[전유10.03] 세대 대피공간 방화문 도어체크 미시공 → 설계도면 지시 없음+국토부 2008년까지 미설치 운영+2018.4.17이후 적용→2012년 사용검사 아파트 미적용. 하자 제외",
      "location_category": "전유부분",
      "location_sub": "세대 대피공간",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "설계도면 미지시+국토부 2008년까지 미설치 운영. 2018.4.17 지침(건축정책과-2214)은 2018.1.23이후 건축허가부터 적용→소급불가",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "부가가치세공제",
      "work_type_major": "기타",
      "work_type_detail": "조합=부가가치세 과세사업자. 85㎡ 초과 세대→매입세액 공제/환급 가능→하자보수비에서 VAT 공제. 1,956,753,937원×100/110=1,778,867,215원",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "조합=과세사업자. 85㎡초과→국민주택규모 불해당→VAT 매입세액 공제 가능→손해배상에서 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "피보전채권초과부분각하",
      "work_type_major": "기타",
      "work_type_detail": "채권자대위소송: 피보전채권(1,283,838,289원) 초과 청구(917,710,339원)→당사자적격 없음→각하",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "DISMISSED",
      "cause_profile": {
        "primary_cause": "대위소송: 피보전채권액(공용93.35%+전유 채권양도세대×70%) 초과분→당사자적격 없음→각하",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [
    {"bond_no": "제01212012-201-0005501호", "period": "2012.9.28~2013.9.27(1년)", "amount": 817114656, "year": "1년차"},
    {"bond_no": "제01212012-201-0005502호", "period": "2012.9.28~2014.9.27(2년)", "amount": 817114656, "year": "2년차"},
    {"bond_no": "제01212012-201-0005503호", "period": "2012.9.28~2015.9.27(3년)", "amount": 1225671984, "year": "3년차"},
    {"bond_no": "제01212012-201-0005504호", "period": "2012.9.28~2017.9.27(5년)", "amount": 612835992, "year": "5년차"},
    {"bond_no": "제01212012-201-0005505호", "period": "2012.9.28~2022.9.27(10년)", "amount": 612835992, "year": "10년차"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "대우건설(시공사, 채권자대위)",
      "area_type": "채권자대위: 조합(무자력)→시공사 직접청구. 공용(93.35%)+전유(908세대). VAT공제후×70%",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1778867215,
      "repair_cost_adjusted": 1245207050,
      "joint_liability_amount": None,
      "final_liability_amount": 1245207050
    },
    {
      "responsible_party": "조합(분양자, 피보전채권)",
      "area_type": "피보전채권한도. 공용(93.35%)+전유(채권양도세대)×70%",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1834054699,
      "repair_cost_adjusted": 1283838289,
      "joint_liability_amount": None,
      "final_liability_amount": 1283838289
    },
    {
      "responsible_party": "주택도시보증공사(공동+단독)",
      "area_type": "보증보험. 사용검사후 1~10년차(4년차→5년차 포함). 공동619,713,672원 + 단독38,520,755원",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 658234427,
      "joint_liability_amount": 619713672,
      "final_liability_amount": 658234427
    }
  ],
  "metadata": {
    "total_defect_items_found": 10,
    "has_appendix_table": True,
    "appendix_pages": "별지1~3(공용부분 하자목록, 전유부분 하자목록, 채권미양도세대 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)재건축조합=분양자(2014.6.2.청산종결)→무자력→채권자대위 보전필요성 인정. 청산종결등기 후에도 잔존채무 있으면 당사자능력 유지(대법원 67다2528). (2)건설산업기본법§28 하자담보책임기간=제척기간 아닌 '하자발생기간'(대법원 2005다25632). 4년차 이하 제척기간 도과 주장 배척. (3)VAT 전액공제: 조합=과세사업자+85㎡초과→매입세액 공제 가능→전액(100/110) 공제. (4)4년차 보증계약 미제출이나, 보증기간 5년 계약이 4년차 하자 포함(대법원 2008다76020). (5)피보전채권(1,283,838,289원) 초과 청구(917,710,339원)→당사자적격 없음→각하. 책임제한70%. 감정인 문영조. 지연이자: 판결선고일까지 상법§54연6%, 이후 소촉법 연15%."
  }
}

outpath = os.path.join('structured_v2', 'P029_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p029, f, ensure_ascii=False, indent=2)
print(f'P029 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
