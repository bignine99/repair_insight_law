import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p046 = {
  "project": {
    "project_id": "P046",
    "case_no": "2018가합567926",
    "case_name": "손해배상(기)",
    "project_name": "용인행정타운두산위브1단지 아파트",
    "location": "용인시 처인구 지삼로590번길 24(삼가동)",
    "total_units": 199,
    "total_buildings": 3,
    "use_approval_date": "2013-11-29",
    "lawsuit_date": "2018-09-22",
    "judgment_date": "2020-07-15",
    "court_name": "서울중앙지방법원",
    "court_division": "제19민사부"
  },
  "parties": [
    {
      "party_name": "용인행정타운두산위브1단지 입주자대표회의",
      "party_role": "원고",
      "representative": "김선택(회장)",
      "law_firm": "법무법인 화담(담당변호사 이대규)",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.8793
    },
    {
      "party_name": "주식회사 오피에이",
      "party_role": "피고_분양자(시행사)",
      "representative": "유정일(사내이사)",
      "law_firm": "법무법인 태일(담당변호사 이종순)",
      "construction_scope": "분양자/사업주체. 구 집합건물법§9①→하자담보책임. 부채총액이 자산총액의 약2.5배→무자력. 85㎡ 초과→부가가치세 과세사업자→VAT 매입세액 공제 가능",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "두산중공업 주식회사",
      "party_role": "피고_시공사(채권자대위)",
      "representative": "박지원, 정지택",
      "law_firm": "법무법인 태일(담당변호사 이종순)",
      "construction_scope": "시공사. 오피에이로부터 도급→민법§667 하자담보. 원고→오피에이 대위→두산중공업 청구. 원고 2020.4.8 직접청구 철회→대위청구만 유지. VAT 공제→피대위채권에서 10/11만 인정",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증",
      "representative": "김선덕(사장)",
      "law_firm": "법무법인 태일(담당변호사 이종순)",
      "construction_scope": "하자보수보증계약(1~10년). 보증금액 합계 1,360,007,312원",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "액체방수_두께부족_인정",
      "work_type_major": "방수",
      "work_type_detail": "사용승인도면 '액체방수 2차 및 1종' 표기→감정인: 1999년 시방서 기준 벽체12mm/바닥20mm 적용. 피고: 두께 규정 삭제→4mm 기준. 법원: ①두께 기준 삭제=현실적 이유(측정곤란), ②1994/1999 시방서 세부공정·시공횟수 동일, ③4mm=부착강도 최소두께, ④실제 1~3mm 시공=심각, ⑤노무비 포함 합리적→인정",
      "location_category": "공용+전유",
      "location_sub": "바닥/벽체",
      "defect_type": "방수",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "액체방수 두께 현저히 부족(1~3mm)→1999년 시방서 기준 적용→노무비 포함 합리적",
        "secondary_causes": ["4mm=부착강도 최소두께", "두께 기준 삭제=현실적 이유"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "층간균열_충전식보수_인정",
      "work_type_major": "구조",
      "work_type_detail": "[공용14-1] 층간균열. 피고: 0.3mm 미만→표면처리공법. 법원: ①CO₂·빗물 침투→철근부식·균열확산→구조체 내구력 감소, ②건설감정실무(2016)→균열폭 무관 충전식 규정, ③감정인 동일 의견→인정",
      "location_category": "공용부분",
      "location_sub": "각 동",
      "defect_type": "부실시공",
      "warranty_year": "5년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건설감정실무(2016)→균열폭 무관 충전식 보수→인정",
        "secondary_causes": ["0.3mm 미만도 CO₂/빗물 침투→철근부식 위험"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "조경수목_고사_제외",
      "work_type_major": "조경",
      "work_type_detail": "[공용2-56] 조경수목 규격미달/미식재 + [공용10-91] 고사/수형/활착불량. 피고: 2016.10.11 전수조사 후 보수 완료→이후 발생은 관리소홀. 법원: 피고 주장 인용→감정인도 하자담보기간 내 발생 자료 없음→제외",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "조경",
      "warranty_year": "2년차",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "2016.10 전수조사 후 보수 완료→이후 발생 시점 입증 불가→제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "벽타일_뒷채움_80기준_인정",
      "work_type_major": "마감",
      "work_type_detail": "[전유1-03] 욕실 벽타일 뒷채움 부실시공. 피고: 떠붙이기 공법→100% 불가→하자 아님. 법원: 뒷채움 부족→타일 들뜸/처짐/탈락→감정인 대한건축학회 기술지침 80% 기준→미달분만 보수비→인정",
      "location_category": "전유부분",
      "location_sub": "욕실 벽체",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "대한건축학회 건축기술지침→80% 기준→미달분 보수비 산정",
        "secondary_causes": ["떠붙이기 공법 감안하여 80% 적정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "할인분양_하자포기_무효",
      "work_type_major": "기타",
      "work_type_detail": "피고: 할인분양 세대 특약§13④⑦→하자 이의 포기. 법원: ①매수인 전문지식 없음→개별 하자 확인 불가, ②할인=분양 저조 원인→하자 반영 아님, ③집합건물법§9④→강행규정→수분양자 불리 특약 무효→배척",
      "location_category": "기타",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "집합건물법§9④ 강행규정→수분양자 불리 특약 무효",
        "secondary_causes": ["할인분양=분양 저조 원인→하자 반영 아님"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "VAT_공제_인정",
      "work_type_major": "기타",
      "work_type_detail": "피고 두산중공업: 하자보수비 중 VAT 공제 요구. 법원: ①오피에이=85㎡ 초과 분양→부가가치세 과세사업자, ②하자보수비=사업 용역→매입세액 공제/환급 가능→실질적 부담 없음, ③따라서 피대위채권에서 VAT 공제(×10/11)→718,756,489원",
      "location_category": "기타",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "도급인(오피에이)=과세사업자→하자보수비 VAT 매입세액 공제 가능→손해 없음",
        "secondary_causes": ["대법원 2004다39511→사업자 하자보수비 VAT 공제 법리"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "소멸시효_중단_인정",
      "work_type_major": "기타",
      "work_type_detail": "피고 두산중공업: 사용검사전 하자→5년 상사소멸시효(2013.11.29~2018.11.29) 도과. 법원: ①소 제기=2018.9.22(5년 내), ②채권양도 미완(대항요건 미구비)이라도 재판상 청구=시효중단(대법원 2005다41818), ③일부청구라도 전부 시효중단(대법원 99다72521), ④피보전채권 추가=시효 불영향→시효 중단 인정",
      "location_category": "기타",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "사용검사전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "소 제기(2018.9.22)=5년 내→시효 중단",
        "secondary_causes": ["채권양도 대항요건 미구비라도 재판상 청구=시효중단", "일부청구→전부 시효중단"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 136000734, "coverage_period": "2013.11.29~2014.11.28", "judgment_amount": 51398244, "status": "68,530,993×75%=51,398,244 < 136M→전액 인정"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 340001828, "coverage_period": "2013.11.29~2015.11.28", "judgment_amount": 106962390, "status": "142,616,521×75%=106,962,390 < 340M→전액 인정"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 272001462, "coverage_period": "2013.11.29~2016.11.28", "judgment_amount": 4050296, "status": "5,400,395×75%=4,050,296 < 272M→전액 인정"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 204001096, "coverage_period": "2013.11.29~2017.11.28", "judgment_amount": 86243488, "status": "114,991,318×75%=86,243,488 < 204M→전액 인정"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 204001096, "coverage_period": "2013.11.29~2018.11.28", "judgment_amount": 34511606, "status": "46,015,474×75%=34,511,606 < 204M→전액 인정"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 204001096, "coverage_period": "2013.11.29~2023.11.28", "judgment_amount": 91489684, "status": "121,986,247×75%=91,489,684 < 204M→전액 인정"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "오피에이(분양자)",
      "area_type": "채권양도세대(87.93%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 698759452,
      "repair_cost_adjusted": 524069589,
      "joint_liability_amount": 524069589,
      "final_liability_amount": 524069589,
      "notes": "공용(642M×87.93%=564M)+전유(133M)=698M→75%=524M. 두산중공업과 부진정연대(공동하여 지급)"
    },
    {
      "responsible_party": "두산중공업(시공사, 채권자대위)",
      "area_type": "전체(VAT 공제→10/11)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 790632144,
      "repair_cost_adjusted": 539067367,
      "joint_liability_amount": None,
      "final_liability_amount": 524069589,
      "notes": "전체 790M×10/11(VAT공제)=718M→75%=539M. 그러나 피보전채권=524M→524M 한도. 초과 130M 각하. 원고 직접청구 2020.4.8 철회→대위만"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 499540948,
      "repair_cost_adjusted": 374655708,
      "joint_liability_amount": 329434767,
      "final_liability_amount": 374655708,
      "notes": "보증금 합계 374,655,708원. 공동부담=329,434,767원(사용검사후 499M×87.93%×75%), 단독부담=45,220,941원"
    }
  ],
  "metadata": {
    "total_defect_items_found": 7,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 642,361,464원), 별지2(전유부분 148,270,674원), 별지3(채권양도세대 전유부분 133,931,017원)",
    "extraction_confidence": "high",
    "extraction_notes": "OCR 품질 매우 우수(깨끗한 텍스트). 핵심쟁점: (1)책임제한 75%: 사용검사~감정 약5년3개월, 자연노화+관리잘못. (2)할인분양 하자포기 특약→집합건물법§9④ 강행규정→무효. (3)할인분양 세대 하자담보추급권: 하자담보기간=하자발생기간(제척기간 아님)→분양계약 후에도 사용승인일 기준 기간 내 발생 하자 청구 가능. (4)VAT 공제: 오피에이=85㎡초과 과세사업자→하자보수비 VAT 매입세액 공제→피대위채권에서 10/11만 인정(718M). (5)소멸시효: 소 제기 2018.9.22=5년 내→중단. 채권양도 대항요건 미구비라도 재판상 청구=시효중단. (6)액체방수: P043/P044/P045와 동일 논리. (7)층간균열: 건설감정실무(2016)→균열폭 무관 충전식. (8)조경수목: 2016.10 전수조사 완료→이후 관리소홀→제외. (9)원고 직접청구 2020.4.8 철회→대위만. 총 하자보수비 790,632,144원(공용642M+전유148M)."
  }
}

outpath = os.path.join('structured_v2', 'P046_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p046, f, ensure_ascii=False, indent=2)
print(f'P046 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
