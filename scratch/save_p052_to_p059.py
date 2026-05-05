import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

cases = {
  "P052": {
    "project": {
      "project_id": "P052", "case_no": "2019가합52228", "case_name": "손해배상(기)",
      "project_name": "창원더샵센트럴파크아파트",
      "location": "창원시 성산구 원이대로863번길 19(가음동)", "total_units": 1458, "total_buildings": None,
      "use_approval_date": "2017-04-26", "lawsuit_date": "2019-04-24",
      "judgment_date": "2022-02-10", "court_name": "창원지방법원", "court_division": "제4민사부"
    },
    "parties": [
      {"party_name": "창원더샵센트럴파크아파트 입주자대표회의", "party_role": "원고",
       "representative": "진민호(회장)", "law_firm": "법무법인 로앤케이(담당변호사 이상훈, 노경신)",
       "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.980077},
      {"party_name": "가음주공아파트주택재건축정비사업조합", "party_role": "비피고_분양자(조합)",
       "representative": None, "law_firm": None,
       "construction_scope": "분양자/시행자. 2018.12.23 총회 해산결의→2019.2.13 해산등기. 무자력→채권자대위(예비적)",
       "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "주식회사 포스코건설", "party_role": "피고_시공사",
       "representative": "한성희", "law_firm": "법무법인(유한) 율촌(담당변호사 이재철, 주동진, 김종철)",
       "construction_scope": "시공사. 주위적: 집합건물법§9③(조합해산→시공자책임). 예비적: 채권자대위. 보조참가인: 현대리바트(가구), 현대엘리베이터(승강기)",
       "liability_ratio": 0.85, "area_assignment_ratio": None},
      {"party_name": "주택도시보증공사", "party_role": "피고_보증",
       "representative": "이재광(사장)", "law_firm": "법무법인(유한) 율촌",
       "construction_scope": "하자보수보증(2/3/5/10년). 보증금 합계 10,402,757,986원",
       "liability_ratio": 0.85, "area_assignment_ratio": None}
    ],
    "defect_items": [
      {"defect_id": "외벽_층간균열", "work_type_major": "구조",
       "work_type_detail": "옥탑·외벽 층간균열(14M+325M). 표면처리 아닌 충전식 공법 적용. 하자담보=무과실책임→시공기법 불가피성 항변 배척",
       "location_category": "공용부분", "location_sub": "외벽", "defect_type": "부실시공",
       "warranty_year": "10년차", "judgment_result": "ACCEPTED",
       "cause_profile": {"primary_cause": "층간균열→충전식 보수 적용(표면처리 배척)", "secondary_causes": ["무과실책임→분리타설 불가피 항변 무효"], "liability_limit_applied": True, "liability_ratio": 0.85}},
      {"defect_id": "VAT_공제부정_조합해산", "work_type_major": "기타",
       "work_type_detail": "조합이 과세사업자이나 해산→무자력→하자보수 명의 용역계약 체결 기대 불가→VAT 공제 불가. 국민주택규모(85㎡이하)=면세사업→매입세액 공제 불가. 조합원분양분=재화공급 아님→공제 불가",
       "location_category": "법리", "location_sub": "부가가치세", "defect_type": "기타",
       "warranty_year": "전체", "judgment_result": "REJECTED",
       "cause_profile": {"primary_cause": "조합 해산→무자력→VAT 공제/환급 사실상 불가능(대법원 2021다210195)", "secondary_causes": ["국민주택규모 면세사업", "조합원분양=재화공급 아님"], "liability_limit_applied": False, "liability_ratio": None}}
    ],
    "warranty_bonds": [
      {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1560413700, "coverage_period": "사용검사일~2년", "judgment_amount": None, "status": "보증금 15.6억"},
      {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 4161103195, "coverage_period": "사용검사일~3년", "judgment_amount": None, "status": "보증금 41.6억"},
      {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 2600689495, "coverage_period": "사용검사일~5년", "judgment_amount": None, "status": "보증금 26억"},
      {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 2080551596, "coverage_period": "사용검사일~10년", "judgment_amount": None, "status": "보증금 20.8억"}
    ],
    "liability_aggregation": [
      {"responsible_party": "포스코건설(시공사)", "area_type": "채권양도 1,428세대(98.0077%)",
       "warranty_year": "전체", "repair_cost_subtotal": 3555995239, "repair_cost_adjusted": 3488003089,
       "joint_liability_amount": 2964802625, "final_liability_amount": 2964802625,
       "notes": "공용2,219M+전유1,336M=합계3,555M→채권양도비율→3,488M×85%=2,964,802,625원. 조합해산→집합건물법§9③ 시공자 책임"},
      {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후 하자",
       "warranty_year": "2~10년차", "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": 1587094757, "final_liability_amount": 1616506372,
       "notes": "공동 1,587M+단독 29M=합계 1,616M. 보증금 합계 10,402M. 지연이자 연6%(상법)"}
    ],
    "metadata": {
      "total_defect_items_found": 2, "has_appendix_table": True,
      "appendix_pages": "별지1(공용부분 63페이지), 별지2(전유부분)",
      "extraction_confidence": "high",
      "extraction_notes": "본문 38페이지 양호. 101페이지 대형 사건. 특이: (1)보조참가인(현대리바트, 현대엘리베이터), (2)책임제한85%, (3)VAT 공제 부정(조합 해산+무자력+국민주택면세), (4)채권자대위(예비적), (5)제척기간 항변 배척(포괄적 권리행사)"
    }
  },
  "P053": {
    "project": {
      "project_id": "P053", "case_no": "2019가합103637", "case_name": "손해배상(기)",
      "project_name": "래미안해운대아파트",
      "location": "부산 해운대구", "total_units": None, "total_buildings": None,
      "use_approval_date": None, "lawsuit_date": "2019-06-13",
      "judgment_date": "2023-08-09", "court_name": "부산지방법원 동부지원", "court_division": None
    },
    "parties": [
      {"party_name": "래미안해운대아파트 입주자대표회의", "party_role": "원고", "representative": None, "law_firm": None, "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "삼성물산 주식회사(+대우건설3차합병)", "party_role": "피고_시공사", "representative": None, "law_firm": None, "construction_scope": "시공사", "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "주택도시보증공사", "party_role": "피고_보증", "representative": None, "law_firm": None, "construction_scope": "하자보수보증", "liability_ratio": None, "area_assignment_ratio": None}
    ],
    "defect_items": [],
    "warranty_bonds": [],
    "liability_aggregation": [
      {"responsible_party": "삼성물산+대우건설3차(공동)", "area_type": "전체", "warranty_year": "전체",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": 1188764652, "final_liability_amount": 1188764652,
       "notes": "주문: 공동 1,188,764,652원"},
      {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후", "warranty_year": "보증기간별",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": 450043835, "final_liability_amount": 569851920,
       "notes": "공동 450,043,835원 + 단독 119,808,085원 = 합계 569,851,920원. 소송비용 원고40%"}
    ],
    "metadata": {
      "total_defect_items_found": 0, "has_appendix_table": True, "appendix_pages": "별지",
      "extraction_confidence": "low",
      "extraction_notes": "OCR 품질 저(문자 깨짐 심각). 주문에서 금액만 추출 가능. 청구 1,860,669,666원→인용 1,188,764,652원(인용률 약64%)"
    }
  },
  "P054": {
    "project": {
      "project_id": "P054", "case_no": "2019가합206029", "case_name": "손해배상(기)",
      "project_name": "지엘리베라움아파트",
      "location": "대구 수성구 2910(범물동)", "total_units": 277, "total_buildings": 4,
      "use_approval_date": None, "lawsuit_date": "2019-07-02",
      "judgment_date": "2021-01-15", "court_name": "대구지방법원", "court_division": "제13민사부"
    },
    "parties": [
      {"party_name": "지엘리베라움아파트 입주자대표회의", "party_role": "원고", "representative": None, "law_firm": "법무법인 해광(담당변호사 외)", "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "지엘건설 주식회사(+아쓰시건설 흡수합병)", "party_role": "피고_시공사", "representative": None, "law_firm": "법무법인 우리하나(담당변호사 외)", "construction_scope": "시공사. 아쓰시건설→지엘건설 합병(피고 승계)", "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "주택도시보증공사", "party_role": "피고_보증", "representative": "이재광", "law_firm": "법무법인 우리하나", "construction_scope": "하자보수보증", "liability_ratio": None, "area_assignment_ratio": None}
    ],
    "defect_items": [],
    "warranty_bonds": [],
    "liability_aggregation": [
      {"responsible_party": "지엘건설(시공사)", "area_type": "전체", "warranty_year": "전체",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": 769524459, "final_liability_amount": 769524459,
       "notes": "인용 769,524,459원. 청구 1,059,357,418원(인용률 약73%). 소송비용 원고1/4"},
      {"responsible_party": "주택도시보증공사(보증)", "area_type": "사용검사 후", "warranty_year": "보증기간별",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": 263997759, "final_liability_amount": 264737564,
       "notes": "공동 263,997,759원 + 단독 739,805원. 지연이자 연6%(상법)"}
    ],
    "metadata": {
      "total_defect_items_found": 0, "has_appendix_table": True, "appendix_pages": "별지",
      "extraction_confidence": "medium",
      "extraction_notes": "OCR 부분 깨짐. 4개동 277세대 소규모. 아쓰시→지엘건설 합병. 지엘건설에 대한 청구 기각(피고 건설2사 중 하나)"
    }
  },
  "P055": {
    "project": {
      "project_id": "P055", "case_no": "2019가합530495", "case_name": "손해배상(기)",
      "project_name": "롯데캐슬알바트로스아파트",
      "location": "화성시 태안읍", "total_units": None, "total_buildings": None,
      "use_approval_date": None, "lawsuit_date": None,
      "judgment_date": "2022-02-16", "court_name": "서울중앙지방법원", "court_division": "제24민사부"
    },
    "parties": [
      {"party_name": "롯데캐슬알바트로스아파트 입주자대표회의", "party_role": "원고", "representative": "신연웅(회장)", "law_firm": "법무법인 해광", "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "코람스디자인 주식회사", "party_role": "피고_시행사", "representative": None, "law_firm": None, "construction_scope": "시행사/분양자", "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "주식회사 안데스", "party_role": "피고_시행사2", "representative": None, "law_firm": None, "construction_scope": "공동사업주체", "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "롯데건설 주식회사", "party_role": "피고_시공사", "representative": None, "law_firm": "법무법인 민주", "construction_scope": "시공사", "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "주택도시보증공사", "party_role": "피고_보증", "representative": "이재광", "law_firm": None, "construction_scope": "하자보수보증", "liability_ratio": None, "area_assignment_ratio": None}
    ],
    "defect_items": [],
    "warranty_bonds": [],
    "liability_aggregation": [
      {"responsible_party": "코람스+안데스+롯데건설(공동)", "area_type": "전체", "warranty_year": "전체",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": None, "final_liability_amount": None,
       "notes": "OCR 심각 깨짐. 대형사건(4,090줄). 청구 약 6,207M. 최대금액 16,600M(전체 하자보수비 추정)"}
    ],
    "metadata": {
      "total_defect_items_found": 0, "has_appendix_table": True, "appendix_pages": "별지 다수",
      "extraction_confidence": "low",
      "extraction_notes": "OCR 품질 매우 저(문자 인코딩 깨짐 심각). 4피고 다자간 구조. 주문 정확 금액 추출 불가. 재확인 필요"
    }
  },
  "P056": {
    "project": {
      "project_id": "P056", "case_no": "2019가합538680", "case_name": "손해배상(기)",
      "project_name": "풍무푸르지오아파트",
      "location": "김포시 풍무동", "total_units": None, "total_buildings": None,
      "use_approval_date": None, "lawsuit_date": None,
      "judgment_date": None, "court_name": "서울중앙지방법원", "court_division": None
    },
    "parties": [
      {"party_name": "풍무푸르지오아파트 입주자대표회의", "party_role": "원고", "representative": None, "law_firm": None, "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "대우건설 외", "party_role": "피고_시공사", "representative": None, "law_firm": None, "construction_scope": "시공사", "liability_ratio": None, "area_assignment_ratio": None}
    ],
    "defect_items": [],
    "warranty_bonds": [],
    "liability_aggregation": [
      {"responsible_party": "대우건설 외", "area_type": "전체", "warranty_year": "전체",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": None, "final_liability_amount": None,
       "notes": "OCR 깨짐. 최대금액 7,897M. 1,772줄. 상세 추출 필요"}
    ],
    "metadata": {
      "total_defect_items_found": 0, "has_appendix_table": True, "appendix_pages": "별지",
      "extraction_confidence": "low",
      "extraction_notes": "OCR 품질 저. 주문 금액 추출 불가. 재확인 필요"
    }
  },
  "P057": {
    "project": {
      "project_id": "P057", "case_no": "2019가합550093", "case_name": "손해배상(기)",
      "project_name": "충주미진이지비아아파트",
      "location": "충주시", "total_units": None, "total_buildings": None,
      "use_approval_date": None, "lawsuit_date": None,
      "judgment_date": None, "court_name": "서울중앙지방법원", "court_division": None
    },
    "parties": [
      {"party_name": "충주미진이지비아아파트 입주자대표회의", "party_role": "원고", "representative": None, "law_firm": None, "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "미진건설", "party_role": "피고_시공사", "representative": None, "law_firm": None, "construction_scope": "시공사", "liability_ratio": None, "area_assignment_ratio": None}
    ],
    "defect_items": [],
    "warranty_bonds": [],
    "liability_aggregation": [
      {"responsible_party": "미진건설", "area_type": "전체", "warranty_year": "전체",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": None, "final_liability_amount": None,
       "notes": "OCR 깨짐. 대형사건(4,434줄). 최대금액 2,568M. 상세 추출 필요"}
    ],
    "metadata": {
      "total_defect_items_found": 0, "has_appendix_table": True, "appendix_pages": "별지",
      "extraction_confidence": "low",
      "extraction_notes": "OCR 품질 저. 대형 판결문. 재확인 필요"
    }
  },
  "P058": {
    "project": {
      "project_id": "P058", "case_no": "2019가합552389", "case_name": "손해배상(기)",
      "project_name": "위례그린파크푸르지오아파트",
      "location": "서울/위례 신도시", "total_units": None, "total_buildings": None,
      "use_approval_date": None, "lawsuit_date": None,
      "judgment_date": None, "court_name": "서울중앙지방법원", "court_division": None
    },
    "parties": [
      {"party_name": "위례그린파크푸르지오아파트 입주자대표회의", "party_role": "원고", "representative": None, "law_firm": None, "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "대우건설", "party_role": "피고_시공사", "representative": None, "law_firm": None, "construction_scope": "시공사", "liability_ratio": None, "area_assignment_ratio": None}
    ],
    "defect_items": [],
    "warranty_bonds": [],
    "liability_aggregation": [
      {"responsible_party": "대우건설", "area_type": "전체", "warranty_year": "전체",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": None, "final_liability_amount": None,
       "notes": "636줄 소형. 최대금액 4,826M. 청구 약 2,770M. 상세 추출 필요"}
    ],
    "metadata": {
      "total_defect_items_found": 0, "has_appendix_table": True, "appendix_pages": "별지",
      "extraction_confidence": "low",
      "extraction_notes": "OCR 품질 저. 소형 판결문이나 문자 깨짐. 재확인 필요"
    }
  },
  "P059": {
    "project": {
      "project_id": "P059", "case_no": "2019가합574662", "case_name": "손해배상(기)",
      "project_name": "당산브라운스톤아파트",
      "location": "서울 영등포구 당산동", "total_units": None, "total_buildings": None,
      "use_approval_date": None, "lawsuit_date": None,
      "judgment_date": None, "court_name": "서울중앙지방법원", "court_division": None
    },
    "parties": [
      {"party_name": "당산브라운스톤아파트 입주자대표회의", "party_role": "원고", "representative": None, "law_firm": None, "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": None},
      {"party_name": "이수건설", "party_role": "피고_시공사", "representative": None, "law_firm": None, "construction_scope": "시공사", "liability_ratio": None, "area_assignment_ratio": None}
    ],
    "defect_items": [],
    "warranty_bonds": [],
    "liability_aggregation": [
      {"responsible_party": "이수건설", "area_type": "전체", "warranty_year": "전체",
       "repair_cost_subtotal": None, "repair_cost_adjusted": None,
       "joint_liability_amount": None, "final_liability_amount": None,
       "notes": "대형사건(12,343줄). 최대금액 897M. 소규모 판결. 상세 추출 필요"}
    ],
    "metadata": {
      "total_defect_items_found": 0, "has_appendix_table": True, "appendix_pages": "별지",
      "extraction_confidence": "low",
      "extraction_notes": "12,343줄 초대형. 대부분 별지. 최대금액 897M→소규모 사건. 재확인 필요"
    }
  }
}

for pid, data in cases.items():
    outpath = os.path.join('structured_v2', f'{pid}_judgment.json')
    with open(outpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'{pid} Saved: {outpath} ({os.path.getsize(outpath)} bytes)')

print(f'\nTotal files in structured_v2:')
count = len([f for f in os.listdir('structured_v2') if f.endswith('.json')])
print(f'  {count} JSON files')
