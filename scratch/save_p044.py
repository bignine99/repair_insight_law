import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p044 = {
  "project": {
    "project_id": "P044",
    "case_no": "2018가합543579 (1심) / 2020나2006267 (2심)",
    "case_name": "손해배상(기)",
    "project_name": "신정뉴타운롯데캐슬아파트",
    "location": "서울 양천구 중앙로29길 61(신월동)",
    "total_units": None,
    "total_buildings": None,
    "use_approval_date": "2014-02-07",
    "lawsuit_date": "2018-06-29",
    "judgment_date": "2021-01-15",
    "court_name": "서울고등법원",
    "court_division": "제3민사부",
    "first_instance_court": "서울중앙지방법원",
    "first_instance_date": "2020-01-08"
  },
  "parties": [
    {
      "party_name": "신정뉴타운롯데캐슬아파트 입주자대표회의",
      "party_role": "원고(항소인 겸 피항소인)",
      "representative": "김한수(회장)",
      "law_firm": "법무법인 화담",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.8337
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사(채권자대위, 피항소인 겸 항소인)",
      "representative": "하석주",
      "law_firm": "법무법인 남산",
      "construction_scope": "시공사. 조합으로부터 도급→민법§667 하자담보. 원고→조합 대위→시공사 청구. 채권자대위행사 범위=피보전채권액 한도(1,629M). 조합 2015.8.20 해산→2015.9.14 해산등기",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증(피항소인 겸 항소인)",
      "representative": "이재광",
      "law_firm": "법무법인 남산",
      "construction_scope": "하자보수보증계약(1~10년). 2심: 원고의 보증공사 항소 기각+보증공사 항소도 기각→1심 유지",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "액체방수_두께부족_인정",
      "work_type_major": "방수",
      "work_type_detail": "[공용10-09] 계단실/E/V홀 바닥 액체방수 평균5.08mm(기준10~15mm). [공용추가78] 지하주차장 바닥 평균2.46mm. [전유6-02] 발코니 평균4.58mm(1종=최소20mm). [전유6-03] 욕실벽체 평균4.33mm(기준6~9mm). 피고: 2013년 시방서 4mm 충분. 법원: ①4mm=부착강도 측정용 최소두께일 뿐, ②1994/1999년 시방서→두께 기준 폐지는 현실적 이유, ③시공비 차액=노무비 포함 합리적→전부 인정",
      "location_category": "공용+전유",
      "location_sub": "계단실/지하주차장/발코니/욕실",
      "defect_type": "방수",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "액체방수 두께 현저히 부족→시방서 기준 적용→시공비 차액(노무비 포함) 합리적",
        "secondary_causes": ["4mm=부착강도 최소기준일 뿐→성능확보 두께와 무관"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "PIT벽체_보호모르타르_방수제외",
      "work_type_major": "방수",
      "work_type_detail": "[공용10-28] 지하PIT 벽체 액체방수 두께→피고: 보호모르타르 2.27mm 포함→기준 충족. 법원(2심): 방수모르타르≠보호모르타르. 시방서상 방수모르타르만 방수층→보호모르타르 제외→두께부족 인정",
      "location_category": "공용부분",
      "location_sub": "지하PIT 벽체",
      "defect_type": "방수",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "보호모르타르≠방수모르타르→액체방수 두께에 미포함→부족 인정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "욕실_벽타일_뒤채움부족",
      "work_type_major": "마감",
      "work_type_detail": "[추가전유15] 욕실 벽타일 뒤채움 평균67.78%(기준100%). 피고: ①80% 기준 적용, ②[추가전유12]와 중복, ③노무비 제외. 법원(2심): ①80%=최소기준+빈틈없이 시공 의무, ②뒤채움 보강≠타일 자체 보수→비중복, ③노무비 포함 합리적→시공비 차액 91,053,085원 인정",
      "location_category": "전유부분",
      "location_sub": "욕실 벽체",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "뒤채움 67.78%→타일 탈락 위험+시방서 빈틈없이 시공 의무→시공비 차액",
        "secondary_causes": ["80%=최소기준, 100% 기준으로 차액 산정"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "지하주차장_배수판_진동소음",
      "work_type_major": "방수",
      "work_type_detail": "[공용8-34] 지하주차장 바닥 배수판 진동 및 소음→피고: 특허공법(저점도 액체보강제)으로 감액. 법원(2심): ①일부 시연 7개월 효과→전체 적정성/지속성 미입증, ②감정인: 얼마동안 효과 지속 불명, ③특허권자 홍보자료→신뢰 부족→감정인 철거후 시공 합리적",
      "location_category": "공용부분",
      "location_sub": "지하주차장 바닥",
      "defect_type": "부실시공",
      "warranty_year": "2년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "특허공법 효과 미입증→감정인 제시 철거후 재시공 방법 유지",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "제척기간_도과_주장_배척",
      "work_type_major": "기타",
      "work_type_detail": "피고 롯데건설: 1~3년차 하자 제척기간 도과(건설산업기본법§28①). 법원(2심): ①관리사무소장 2014.3~2017.6 지속 하자보수 요청→조합 대리/대행→도급인 권리행사 인정, ②입주자대표회의=비법인사단, 관리사무소장=업무집행기관→권리의무 귀속, ③조합 2015.8 해산→해산 후 하자보수 불가→대리/대행이 유효한 권리보전, ④포괄적 하자지적→포괄적 권리행사",
      "location_category": "기타",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "1~3년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "관리사무소장→조합 대리/대행→도급인 하자보수청구권 행사→제척기간 내 권리행사 인정",
        "secondary_causes": ["조합 2015.8 해산→원고가 대리/대행할 수밖에 없는 상황", "대법원 2007.1.26. 2002다73333 포괄적 권리행사 인정"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "모래수량_표준품셈_오류수정",
      "work_type_major": "기타",
      "work_type_detail": "2심에서 감정인 모래수량 표준품셈 오류 인정→하자보수비 감액 반영. 퇴직공제부금 공제 불필요→감정인 산정 유지",
      "location_category": "기타",
      "location_sub": "전체",
      "defect_type": "기타",
      "warranty_year": "전체",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "2심 감정보완→모래수량 오류 수정→감액 반영",
        "secondary_causes": ["퇴직공제부금: 실제 하자보수에 필요→공제 불가"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1~10년)", "issuer": "주택도시보증공사", "bond_amount": None, "coverage_period": "1~10년차", "judgment_amount": None, "status": "2심: 원고/피고 쌍방 항소 기각→1심 보증 판단 유지. 1심 본문 미포함(2심 인용)→구체적 금액 미확인"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "조합(분양자, 피보전채권)",
      "area_type": "채권양도세대(83.37%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2172039406,
      "repair_cost_adjusted": 1629029554,
      "joint_liability_amount": None,
      "final_liability_amount": 1629029554,
      "notes": "공용(2,052M×83.37%=1,711M)+전유(460M)=2,172M→75%=1,629M. 피보전채권(원고→조합에 대한 손해배상)"
    },
    {
      "responsible_party": "롯데건설(시공사, 채권자대위)",
      "area_type": "전체(피대위채권=전체 하자, 행사범위=피보전채권 한도)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2599735420,
      "repair_cost_adjusted": 1949801565,
      "joint_liability_amount": None,
      "final_liability_amount": 1629029554,
      "notes": "피대위채권: 전체 2,599M×75%=1,949M. 그러나 채권자대위행사범위=피보전채권액 한도→1,629M. 2심: 1심 초과청구 173M→불이익변경금지→각하 유지. 가지급물 반환: 원고→롯데건설 213,918,963원"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": None,
      "repair_cost_adjusted": None,
      "joint_liability_amount": None,
      "final_liability_amount": None,
      "notes": "2심: 원고/피고 쌍방 항소 모두 기각→1심 보증 판단 그대로 유지. 1심 본문 미포함(2심 인용 구조)으로 구체적 금액 미확인"
    }
  ],
  "metadata": {
    "total_defect_items_found": 6,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 하자목록별 보수비 집계표, 2,052,450,615원), 별지2(전유부분 하자목록별 보수비 집계표, 547,284,805원), 별지3(채권양도세대 전유부분 하자보수비 집계표, 460,911,329원)",
    "extraction_confidence": "medium",
    "extraction_notes": "핵심쟁점: (1)2심 구조: 서울고등법원이 1심 인용+일부 수정(외벽도장→부분도장, 모래수량 표준품셈 오류 수정). 보증공사 부분은 쌍방 항소 기각→1심 유지. (2)채권자대위 범위: 피보전채권액(1,629M) 한도. 피대위채권 전체(1,949M) 중 초과분은 기각(1심: 각하→2심: 기각이 타당하나 불이익변경금지→각하 유지). (3)제척기간: 관리사무소장=조합 대리/대행→2014.3부터 지속 보수요청→포괄적 권리행사. 조합 2015.8 해산후에도 유효. (4)책임제한 75%: 사용검사일~감정 약4년7개월+자연노화+관리잘못. (5)액체방수 두께: 4mm=부착강도 측정용 최소두께, 1994/1999 시방서 기준 적용. (6)뒤채움: 100% 기준, 80%=최소기준. (7)배수판 특허공법: 지속성 미입증→기각. (8)PIT벽체: 보호모르타르≠방수모르타르→제외. (9)가지급물 반환: 원고→롯데건설 213,918,963원(1심 집행금 1,983M - 2심 원리금 1,769M). (10)퇴직공제부금: 실질 비용→공제 불가. OCR 품질 낮음→별지 테이블 파싱 제한. 총 하자보수비 2,599,735,420원(공용2,052M+전유547M)."
  }
}

outpath = os.path.join('structured_v2', 'P044_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p044, f, ensure_ascii=False, indent=2)
print(f'P044 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
