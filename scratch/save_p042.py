import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p042 = {
  "project": {
    "project_id": "P042",
    "case_no": "2018가합539877",
    "case_name": "손해배상(기)",
    "project_name": "갈매더샵나인힐스아파트",
    "location": "구리시 갈매순환로 10 (갈매동)",
    "total_units": 857,
    "total_buildings": 9,
    "use_approval_date": "2016-06-15",
    "lawsuit_date": "2018-06-00",
    "judgment_date": "2022-01-26",
    "court_name": "서울중앙지방법원",
    "court_division": "제45민사부"
  },
  "parties": [
    {
      "party_name": "갈매더샵나인힐스 입주자대표회의",
      "party_role": "원고",
      "representative": "이재혁(회장)",
      "law_firm": "법무법인 황해",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.99517
    },
    {
      "party_name": "주식회사 태릉피에프브이",
      "party_role": "피고_시행사(분양자)_무자력",
      "representative": "진재근",
      "law_firm": "법무법인(유한) 세종",
      "construction_scope": "시행사(분양자). 집합건물법§9①→하자담보책임. 2020.1~2021.5 법인세 부과내역 無, 2018년 이후 감사보고서 無→실질적 변제능력 없음→무자력",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 포스코건설",
      "party_role": "피고_시공사(집합건물법§9③ 직접청구)",
      "representative": "한성희",
      "law_firm": "법무법인 예헌",
      "construction_scope": "시공사. 집합건물법§9③→분양자 무자력시 시공자 직접 청구 가능. 보조참가인: 현대엘리베이터(승강기), 현대리바트(가구)",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증",
      "representative": "이재광",
      "law_firm": "법무법인 예헌",
      "construction_scope": "하자보수보증계약(1~10년). 보증채권자: 구리시장→입주자대표회의로 변경",
      "liability_ratio": 0.85,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "외벽_층간균열_충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공1-1] 외벽 층간균열→피고: 콘크리트 분리타설 필연적, 표면처리 충분. 법원: 미세균열도 빗물침투→철근부식→균열확산→충전식공법 타당. 서울중앙지법 건설감정실무 기준 인용",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층간균열=외부균열→빗물침투→철근부식→내구력 감소→충전식 필수",
        "secondary_causes": ["서울중앙지법 건설감정실무: 외벽 층간균열=충전식 적용"],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "피로티벽체_미장두께부족_제외",
      "work_type_major": "마감",
      "work_type_detail": "[공10-2] 피로티 벽체 시멘트몰탈 두께부족→준공내역서 T=24 표기, 감정인 파취 부분에서 미장 미시공 확인. 그러나 석재뿜칠/미장 위치 불일치, 파취 부분=미장 부분 증거 없음, 현장재조사시 위치 특정 불가→제외",
      "location_category": "공용부분",
      "location_sub": "피로티 벽체",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "준공내역서 위치 불일치+파취 부분 증명 부족→하자 인정 부족",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "발코니_결로곰팡이",
      "work_type_major": "단열",
      "work_type_detail": "[전2-1] 발코니·세탁실·대피공간 결로+곰팡이→피고: 설계도서 단열공사 미지시+비단열공간 유지관리 문제. 법원: 샷시 설치→실내공간 사용→단열재 미시공=시공상 하자. 다만 관리상 잘못 기여 가능→책임제한 사유",
      "location_category": "전유부분",
      "location_sub": "발코니·세탁실·대피공간",
      "defect_type": "단열",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "샷시 설치→실내공간 전환→단열재 미시공=시공상 하자. 시공사 보완 시공 의무",
        "secondary_causes": ["입주자 관리상 잘못 기여 가능→책임제한 사유로 고려"],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "액체방수_두께부족",
      "work_type_major": "방수",
      "work_type_detail": "[전9-1~3] 욕실벽·바닥, 발코니 액체방수 두께부족→피고: 4mm 기준(2013 시방서). 법원: 4mm=부착성능 평가 최소기준일 뿐, 하자보수비 산정 기준 아님. 1994 시방서(벽 6~9mm, 바닥 10~15mm)+1999 시방서(방수모르타르 바름)→벽 6.5mm, 바닥 10mm 기준 산정 타당",
      "location_category": "전유부분",
      "location_sub": "욕실·발코니",
      "defect_type": "방수",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "4mm=최소기준, 방수모르타르 미시공→벽 6.5mm/바닥 10mm 기준 적용",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "타일접착강도_제외",
      "work_type_major": "마감",
      "work_type_detail": "[공10-30]+[전9-8] 타일 부착강도 부족→한국공인시험연구원 시험→공용·전유 모두 기준치 이상. 1개 시험체 탈락=뒷채움 부족(별도 항목으로 인정). 부착강도 자체는 정상→제외",
      "location_category": "공용+전유",
      "location_sub": "욕실·공용 벽체",
      "defect_type": "마감",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "공인시험기관 부착강도 시험 결과 기준치 이상→하자 아님",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "준공내역서_하자판정기준",
      "work_type_major": "기타",
      "work_type_detail": "피고: 준공내역서는 하자 판정 기준 아님(준공도면만 기준). 법원: 준공내역서=설계변경 반영+최종 설계도서 포함. 준공도면 누락/미기재 사항도 준공내역서 기재시 하자 판단 가능→13개 항목 모두 인정",
      "location_category": "공용+전유",
      "location_sub": "다수 항목",
      "defect_type": "기타",
      "warranty_year": "다수",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "준공내역서=최종 설계도서 포함+준공도면 보충 해석 기준→하자 판단 가능",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    },
    {
      "defect_id": "고사목_굴취비_감액",
      "work_type_major": "조경",
      "work_type_detail": "[공8-8-1] 고사목·관목·잔디 고사→피고: 식재품에 터파기 포함→별도 굴취비 중복. 법원: 인용(감액). 감정인 재검토→재식재시 터파기로 대체→굴취비 별도 미산정",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "조경",
      "warranty_year": "2년차",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "고사목 굴취비=재식재 터파기에 포함→별도 산정 불가→감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.85
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 595654847, "coverage_period": "1년차", "judgment_amount": 64034832, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1489137120, "coverage_period": "2년차", "judgment_amount": 281811504, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1191309700, "coverage_period": "3년차", "judgment_amount": 20095674, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 893482280, "coverage_period": "4년차", "judgment_amount": 9691629, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 893482280, "coverage_period": "5년차", "judgment_amount": 33181685, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 893482280, "coverage_period": "10년차", "judgment_amount": 332822607, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "태릉PFV(시행사)+포스코건설(시공사) 공동",
      "area_type": "전체(3차 채권양도, 99.517%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2236214813,
      "repair_cost_adjusted": 1900782591,
      "joint_liability_amount": None,
      "final_liability_amount": 1900782591,
      "notes": "공용 1,327M(99.517%)+전유 908M=2,236M→85%=1,900M. 시행사 무자력→집합건물법§9③→시공사 직접 청구 인정. 공동 책임"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별, 85% 제한)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 872515213,
      "repair_cost_adjusted": 741637931,
      "joint_liability_amount": 738147089,
      "final_liability_amount": 741637931,
      "notes": "공동: 738,147,089원(채권양도세대 사용검사후 하자 868M×85%). 단독: 3,490,842원"
    }
  ],
  "metadata": {
    "total_defect_items_found": 7,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분), 별지2(전유부분), 별지3(차수별 채권양도세대 전유부분 하자보수비)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)집합건물법§9③ 직접청구: 분양자 무자력(법인세 미부과+감사보고서 미작성+유일 부동산=아파트 대지)→시공사 직접 책임. (2)준공내역서 하자판정기준: 준공내역서=최종설계도서 포함, 준공도면 보충해석→13개 항목 인정. (3)부가가치세 공제 불가: 채권양도인=구분소유자(사업자 아님)→VAT 공제 대상 아님. 소송신탁 주장도 배척. (4)제척기간: 사용검사일 2년 내 소 제기+하자진단업체 조사→포괄적 권리행사 인정. (5)발코니 결로: 샷시설치→실내전환→단열재미시공=시공상하자(관리상 잘못=책임제한사유). (6)보조참가인 현대리바트(가구): 하자담보기간 내 발생 추인→제외 불가. 감정인 이호일."
  }
}

outpath = os.path.join('structured_v2', 'P042_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p042, f, ensure_ascii=False, indent=2)
print(f'P042 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
