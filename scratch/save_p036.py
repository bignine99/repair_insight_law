import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p036 = {
  "project": {
    "project_id": "P036",
    "case_no": "2018가합54247",
    "case_name": "손해배상(기)등",
    "project_name": "송도더샵하버뷰2아파트",
    "location": "인천 연수구 아트센터대로97번길 56 (송도동)",
    "total_units": 548,
    "total_buildings": 8,
    "use_approval_date": "2012-04-23",
    "lawsuit_date": "2018-04-20",
    "judgment_date": "2020-02-11",
    "court_name": "인천지방법원",
    "court_division": "제16민사부"
  },
  "parties": [
    {
      "party_name": "송도더샵하버뷰2 입주자대표회의",
      "party_role": "원고",
      "representative": "김창호",
      "law_firm": "법무법인 일신",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.8585
    },
    {
      "party_name": "송도국제도시개발 유한회사",
      "party_role": "피고_사업주체(분양자)",
      "representative": "신문식",
      "law_firm": "법무법인 명문",
      "construction_scope": "사업주체(분양자). 구 집합건물법§9① 하자담보책임. 무자력(2018년 이후 손실, 법인세 미과세)",
      "liability_ratio": 0.65,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 포스코건설",
      "party_role": "피고_시공사(수급인)",
      "representative": "이영훈",
      "law_firm": "법무법인 남산",
      "construction_scope": "시공사(수급인). 채권자대위 대상. 사용검사 전 하자=5년 상사소멸시효 도과→소멸. 1~5년차 하자=제척기간 도과→소멸. 10년차 하자만 잔존(44,026,175원). VAT 80% 세대 공제→40,824,272원. 책임65%=26,535,776원",
      "liability_ratio": 0.65,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증공사",
      "representative": "이재광",
      "law_firm": "법무법인 남산",
      "construction_scope": "하자보수보증계약. 보증채권자=원고(입주자대표회의). 보증금액 범위 내 사용검사 후 하자 지급",
      "liability_ratio": 0.65,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "무늬코트상도_롤러칠유지",
      "work_type_major": "마감",
      "work_type_detail": "[공용전3] EV홀·계단실 무늬코트 상도 미시공→피고: 뿜칠 공법 주장. 법원: 건설공사 표준품셈=롤러칠 명시, 수용성=뿜칠 동일 단정 불가→감정결과(롤러칠) 유지. P034(뿜칠 감액)와 대비",
      "location_category": "공용부분",
      "location_sub": "EV홀·계단실",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "표준품셈=롤러칠 공법 명시→뿜칠 대체 불가. P034(뿜칠 감액)와 달리 롤러칠 기준 유지",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "옥상보호몰탈_24mm기준",
      "work_type_major": "방수",
      "work_type_detail": "[공용전14] 옥상·옥외공간·지하주차장 상부 바닥 보호몰탈 미시공→설계도면에 두께 미표기. 법원: 건축공사 표준시방서 '콘크리트면 바닥 바름 두께 24mm' 적용. 6mm 주장 배척(외기+차량출입→균열·파손→방수훼손 우려). 초벌바름 노무품≠보호몰탈 시공",
      "location_category": "공용부분",
      "location_sub": "옥상·옥외공간·지하주차장 상부",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "설계도면 두께 미표기→표준시방서 24mm 적용. 6mm 주장=균열·파손 우려로 배척",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "조경_하자보수종결합의",
      "work_type_major": "조경",
      "work_type_detail": "[공용후94] 수목고사·미식재→하자보수종결합의(2017.4.20, 입주민 4/5 동의). 141,570,000원 투입→추가식재 완료→하자보수종료확인서 발급. 이후 고사=하자담보책임기간(2년) 도과 후 발생→하자 제외",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "기타",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "하자보수종결합의(입주민 4/5 동의)+종료확인서 발급→합의 대상 미식재 보수 완료. 이후 고사=2년 도과",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "석재물먹음_시공상하자",
      "work_type_major": "마감",
      "work_type_detail": "[공용후69,70,74] 필로티·주출입구·부대시설 석재 오염·파손·백화→피고: 설계대로 시공, 물먹음=자연현상 또는 설계 하자 주장. 법원: '거래관념상 통상 갖추어야 할 품질' 미달→하자. 일부 석재에만 발생→재료상·시공상 과실. 설계 하자 주장 배척",
      "location_category": "공용부분",
      "location_sub": "필로티·주출입구·부대시설",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "일부 석재에만 물먹음 발생→전체 자연현상 아닌 재료상·시공상 과실. 거래관념상 통상 품질 미달=하자",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "층간균열_충전식_내벽포함",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용후128-2] 계단실·EV홀 벽체균열 중 층간균열→피고: 내벽은 표면처리 주장. 법원: 표면처리=미관상 보수만, 기능상·안전상 보수 불확실. 균열폭 증가+이물질 유입→철근부식·내구성 저하. 충전식 보수 인정",
      "location_category": "공용부분",
      "location_sub": "계단실·EV홀",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층간균열=중요 하자(건물 안전 직결). 표면처리→균열 진행·재발 위험. 충전식 필수",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "배관관통부_메꿈미시공",
      "work_type_major": "기계",
      "work_type_detail": "[전유전3] 욕실 천장 내 배관 관통부 메꿈 미시공→피고: 윗세대 바닥 시공으로 메꿈 완료 주장. 법원: '방화구획 관통→내화충전재 메꿈' 규정. 소음·악취·해충·화재확대·유독가스 우려→윗세대 메꿈만으로 완전 차단 불가→하자 인정",
      "location_category": "전유부분",
      "location_sub": "세대 욕실 천장",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "방화구획 관통부 내화충전재 미시공→방화·위생·안전상 위험→하자. 윗세대 메꿈은 완전 차단 불가",
        "secondary_causes": ["건축물의 피난·방화구조 등의 기준에 관한 규칙"],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "마이너찬넬_미시공하자",
      "work_type_major": "마감",
      "work_type_detail": "[공용전56, 전유전11] 천장 경량철골 천정틀 마이너찬넬 미시공→피고: 시방서=선택 조합 주장. 법원: 시방서=M BAR+캐링찬넬+마이너찬넬+달대 구성 명시→선택 시공 해석 불가. 미시공→좌굴·처짐→구조적 안전성 저하 위험→하자",
      "location_category": "공용+전유",
      "location_sub": "부대시설·세대 천장",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "건축공사 시방서=마이너찬넬 포함 구성 명시→선택 시공 불가. 미시공→천정 좌굴·처짐 위험→하자",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    },
    {
      "defect_id": "퇴직공제부금_포함인정",
      "work_type_major": "기타(비용)",
      "work_type_detail": "퇴직공제부금→피고: 하자보수공사≠의무가입대상→제외 주장. 법원: 건설산업기본법+건설근로자고용개선법의 취지(건설근로자 복지). 조달청 원가계산 제비율=퇴직공제부금 포함. 임의가입 폭넓게 인정. 제외 시 퇴직공제제도 가입업체 참여 구조적 제한→포함 인정",
      "location_category": "공통",
      "location_sub": "보수비 산정",
      "defect_type": "비용산정",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "하자보수비=객관적으로 인정되는 적정 공사비용→퇴직공제부금 포함. 제외 시 제도 약화",
        "secondary_causes": ["조달청 원가계산 제비율 적용기준"],
        "liability_limit_applied": True,
        "liability_ratio": 0.65
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 610586028, "coverage_period": "1년차", "judgment_amount": 28071973, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 1526465070, "coverage_period": "2년차", "judgment_amount": 108584482, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1221172056, "coverage_period": "3년차", "judgment_amount": 21329661, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 915879042, "coverage_period": "4년차", "judgment_amount": 38052282, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 915879042, "coverage_period": "5년차", "judgment_amount": 144965535, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 915879042, "coverage_period": "10년차", "judgment_amount": 28617013, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "송도국제도시개발(분양자, 무자력)",
      "area_type": "전체(채권양도 85.85% 기준, 4차 분할양도)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1365345430,
      "repair_cost_adjusted": 887474529,
      "joint_liability_amount": None,
      "final_liability_amount": 887474529
    },
    {
      "responsible_party": "포스코건설(시공사, 채권자대위)",
      "area_type": "10년차 하자만(사용검사전=소멸시효 도과, 1~5년차=제척기간 도과)",
      "warranty_year": "10년차만",
      "repair_cost_subtotal": 44026175,
      "repair_cost_adjusted": 26535776,
      "joint_liability_amount": 26535776,
      "final_liability_amount": 26535776,
      "notes": "VAT 80% 세대 공제(국민주택규모 초과분)→40,824,272원→65%=26,535,776원"
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "보증계약(사용검사 후 하자, 보증한도 이내, 65% 제한)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 369620946,
      "joint_liability_amount": 26535776,
      "final_liability_amount": 369620946
    }
  ],
  "metadata": {
    "total_defect_items_found": 8,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분), 별지2(전유부분), 별지3(세대별 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)책임제한 65%(감정~사용검사 약 7년 경과→노화 기여 높음). (2)채권자대위: 송도국제도시개발 무자력→원고가 분양자 대위→시공사 포스코건설 청구. (3)5년 상사소멸시효: 사용검사 전 하자→사용검사일(2012.4.23) 기산→2017.4.23 만료→2018.4.20 제소→소멸. (4)제척기간: 건설산업기본법§28①→1~5년차 하자=사용검사일 기준 제척기간 도과→소멸. 10년차 하자만 잔존. (5)VAT 공제: 국민주택규모(85㎡이하)=면세→VAT 손해배상 가능. 초과세대(80%)=과세→VAT 매입세액 공제 가능→손해배상액에서 공제. (6)퇴직공제부금 포함 인정(건설산업기본법 취지). (7)무늬코트: P034(뿜칠 감액)와 달리 표준품셈=롤러칠→유지. (8)조경 하자보수종결합의(4/5 동의)→이후 고사=2년 도과→제외. (9)채권양도 4차 분할(44.46%+38.63%+0.19%+2.57%=85.85%). (10)상계 항변 배척(채권자대위→원고에 대한 채권≠분양자에 대한 채권). 감정인 문호성."
  }
}

outpath = os.path.join('structured_v2', 'P036_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p036, f, ensure_ascii=False, indent=2)
print(f'P036 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
