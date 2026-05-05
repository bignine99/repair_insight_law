import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p037 = {
  "project": {
    "project_id": "P037",
    "case_no": "2018가합500138",
    "case_name": "하자보수보증금 등",
    "project_name": "이시아폴리스 더샵2차 아파트",
    "location": "대구 동구 팔공로 274 (봉무동)",
    "total_units": 750,
    "total_buildings": 11,
    "use_approval_date": "2013-06-05",
    "lawsuit_date": "2018-01-02",
    "judgment_date": "2020-07-08",
    "court_name": "서울중앙지방법원",
    "court_division": "제19민사부"
  },
  "parties": [
    {
      "party_name": "이시아폴리스 더샵2차 입주자대표회의",
      "party_role": "원고",
      "representative": "조창석",
      "law_firm": "법무법인 청맥",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.9001
    },
    {
      "party_name": "주식회사 이시아폴리스",
      "party_role": "피고_사업주체(분양자)",
      "representative": "신철수",
      "law_firm": "법무법인(유한) 한결",
      "construction_scope": "사업주체(분양자). 구 집합건물법§9①+민법§667~671 하자담보책임. 콘크리트 구조물→민법§671①단서→제척기간 10년",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 포스코건설",
      "party_role": "피고_시공사(수급인)_소각하",
      "representative": "한성희",
      "law_firm": "법무법인(유한) 한결",
      "construction_scope": "시공사(수급인). 채권자대위→분양자(이시아폴리스) 무자력 미증명(자산 272억, 정상영업)→소 각하",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증공사",
      "representative": "이재광",
      "law_firm": "법무법인(유한) 한결",
      "construction_scope": "하자보수보증계약. 주택법시행령§60② 근거. 시공사 무자력 미증명→소 각하이나 보증사고 발생→보증금 지급 의무 존속",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주식회사 현대리바트",
      "party_role": "피고들의 보조참가인",
      "representative": "윤기철",
      "law_firm": None,
      "construction_scope": "빌트인 가구/가전 납품업체",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "티센크루프엘리베이터코리아 주식회사",
      "party_role": "피고 포스코건설의 보조참가인",
      "representative": "서득현",
      "law_firm": None,
      "construction_scope": "엘리베이터 설치업체",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "방화문_내화성능불량",
      "work_type_major": "마감",
      "work_type_detail": "방화문 내화성능 하자(443,312,836원). 8개 시험체(4세트) 중 4개 NG. 계단실=100% 불량(1세트 중 1세트), 현관=50%(2세트 중 1세트), 대피공간=100%(1세트 중 1세트). 문짝만 교체(문틀 하자 없음). 고철대금 23,143,061원 손익상계. 시험체와 동일 종류·규격만 적용(EV기계실·전기실 등 제외)",
      "location_category": "공용+전유",
      "location_sub": "계단실(342개)+현관(375개)+대피공간(750개)=1,467개",
      "defect_type": "부실시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "KCL 실화재 시험→내화성능 NG. 차연성 OK. 문짝 자체 결함. 불량률: 세트당(계단실100%, 현관50%, 대피100%), 문개당 50%→계단실·대피=100% 적용(양면 모두 충족 필요)",
        "secondary_causes": ["KSF2268-1: 미는면+당기는면 모두 시험→양면 내화성능 필수"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "층간균열_충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1-3, 2-3] 외벽·옥상·EV기계실 층간균열→피고: 시공조인트(불가피)→하자 아님 주장. 법원: 층이음 부위 중 균열 미발생 부분 존재→시공상 잘못 배제 불가. 표면처리→재발 위험. 건설감정실무(2016)=충전식 보수 규정. 하자 인정",
      "location_category": "공용부분",
      "location_sub": "각동 외벽·옥상·옥탑",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층이음 부위 중 균열 미발생 부분→시공상 잘못 존재. 표면처리→재발 위험. 충전식 필수",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "무늬코트상도_감정결과유지",
      "work_type_major": "마감",
      "work_type_detail": "[공용131] 계단실·EV홀 무늬코트 상도 미시공→피고: 뿜칠 공법 주장. 법원: 감정인이 적절한 보수방법 선택 가능→저렴한 방법 존재만으로 불합리 판단 불가→감정결과 유지",
      "location_category": "공용부분",
      "location_sub": "계단실·EV홀",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "감정인 재량으로 보수방법 선택 가능. 저렴 공법 존재≠감정 불합리",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "수목고사_종결합의후",
      "work_type_major": "조경",
      "work_type_detail": "[공용105, 140] 수목 고사·활착불량·수형변경→하자종결합의서(2015.12.9, 하도급업체 대왕조경). 하자담보책임기간(2년) 경과 후 보수 완료→현시점 고사=유지관리상 잘못→하자 제외",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "기타",
      "warranty_year": "2년차",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "하자종결합의서(2015.12.9)+기존 하자 보수 완료→현시점 고사=유지관리상 잘못. 감정 시점=사용승인 후 5년 경과→고사 시점·원인 불명확",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "소화전함_배수구미시공",
      "work_type_major": "기계",
      "work_type_detail": "[공용147] 소화전함 내 바닥 배수구 미시공→피고: 준공도면 미기재+규정 제정 전(2015.3.23) 건축 주장. 법원: 구 기술기준§3①④=배수구 의무. 입주민 안전 직결→거래관념상 통상 품질 미달→하자 인정. P035(호스걸이 미시공→제외)와 대비",
      "location_category": "공용부분",
      "location_sub": "각동·지하주차장 소화전함",
      "defect_type": "미시공",
      "warranty_year": "미시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "구 소화전함 기술기준=바닥 배수구 의무→안전상 지장. P035(호스걸이)와 달리 배수구=안전 직결→하자 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "FSD점검구_양면철판감액",
      "work_type_major": "마감",
      "work_type_detail": "[공용184] EPS/TPS FSD 점검구 변경시공→양면철판 중량차이(0.0102ton)만 반영→27,087,530원으로 감액 인정",
      "location_category": "공용부분",
      "location_sub": "일부동 EPS/TPS",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "잡철물 제작설치비=중량 기준→양면/단면 중량차이만 반영→감액",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "퇴직공제부금_포함",
      "work_type_major": "기타(비용)",
      "work_type_detail": "퇴직공제부금→피고: 의무가입대상 공사 아님 주장. 법원: P036과 동일 논리→포함 인정. 건설산업기본법+건설근로자고용개선법 취지, 조달청 원가계산 제비율, 제도 확산 정책",
      "location_category": "공통",
      "location_sub": "보수비 산정",
      "defect_type": "비용산정",
      "warranty_year": "전체",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "퇴직공제부금=적정 공사비용→손해배상액 포함(P036과 동일)",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 381444900, "coverage_period": "1년차", "judgment_amount": 46993888, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 953612250, "coverage_period": "2년차", "judgment_amount": 268142263, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 762889800, "coverage_period": "3년차", "judgment_amount": 1937586, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 572167350, "coverage_period": "4년차", "judgment_amount": 76857562, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 572167350, "coverage_period": "5년차", "judgment_amount": 261122045, "status": "인용(보증한도 이내)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 572167350, "coverage_period": "10년차", "judgment_amount": 26764783, "status": "인용(보증한도 이내)"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "이시아폴리스(분양자)",
      "area_type": "전체(채권양도 90.01%, 3차 분할양도)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1501787343,
      "repair_cost_adjusted": 1126261624,
      "joint_liability_amount": None,
      "final_liability_amount": 1126261624,
      "notes": "일반하자 1,102,248,412원+방화문 399,433,755원=1,501,682,167원→75%=1,126,261,624원"
    },
    {
      "responsible_party": "포스코건설(시공사)",
      "area_type": "채권자대위→소 각하(무자력 미증명)",
      "warranty_year": "해당없음",
      "repair_cost_subtotal": 0,
      "repair_cost_adjusted": 0,
      "joint_liability_amount": 0,
      "final_liability_amount": 0,
      "notes": "분양자 자산 272억원→무자력 미증명→보전의 필요성 없음→소 각하"
    },
    {
      "responsible_party": "주택도시보증공사",
      "area_type": "보증계약(사용검사 후 하자, 보증한도 이내, 75% 제한)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": 681818127,
      "joint_liability_amount": 622126011,
      "final_liability_amount": 681818127
    }
  ],
  "metadata": {
    "total_defect_items_found": 7,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분), 별지2(전유부분), 별지3(세대별 전유부분 집계표)→본문 내 포함(별지 미감지)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)방화문 내화성능 하자 443M→KCL 실화재 시험 8개(4세트). 문짝만 교체(문틀 하자 없음). 시험체와 동일 종류·규격만 적용. 불량률: 계단실·대피=100%(미는면+당기는면 모두 합격 필요→양면 시험 취지), 현관=50%. (2)채권자대위 각하: 분양자 이시아폴리스 자산 272억→무자력 미증명→소 각하. P036(분양자 무자력 인정)과 대비. (3)제척기간: 구 집합건물법 적용(개정법 시행일 2013.6.19 이전 분양)→민법§671①단서 콘크리트=인도 후 10년→적법. (4)하자담보책임기간 내 발생 추정: 건축 문외한인 원고→간접사실에 의한 추정 허용. (5)조경 하자종결합의(하도급업체 대왕조경, 2015.12.9)→이후 고사=유지관리 책임. (6)퇴직공제부금 포함(P036 동일). (7)보조참가인: 현대리바트(빌트인), 티센크루프(EV). 감정인 이종서."
  }
}

outpath = os.path.join('structured_v2', 'P037_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p037, f, ensure_ascii=False, indent=2)
print(f'P037 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
