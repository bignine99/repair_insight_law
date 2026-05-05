import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# ── P061: 위례센트럴푸르지오 ──
p061 = {
  "project": {
    "project_id": "P061", "case_no": "2019가합593205", "case_name": "손해배상(기)",
    "project_name": "위례센트럴푸르지오", "location": "성남시 수정구 위례순환로 211(창곡동)",
    "total_units": 687, "total_buildings": 8, "use_approval_date": "2016-04-11",
    "lawsuit_date": "2019-12-30", "judgment_date": "2022-04-13",
    "court_name": "서울중앙지방법원", "court_division": "제19민사부"
  },
  "parties": [
    {"party_name": "위례센트럴푸르지오 입주자대표회의", "party_role": "원고",
     "representative": "이종엽", "law_firm": "법무법인(유한) 영진(담당변호사 유경재)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.97361},
    {"party_name": "주식회사 대우건설", "party_role": "피고_분양자겸시공사",
     "representative": "백정완(대표이사)", "law_firm": "법무법인 이지(담당변호사 손성진)",
     "construction_scope": "분양자 겸 시공사. 집합건물법§9①+민법§667 하자담보책임. 4차 채권양도(669세대/97.361%). 에폭시 씰링재 단가 6,930원/㎏ 조정 인정",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "서울보증보험 주식회사", "party_role": "피고_보증",
     "representative": "김상택(대표이사)", "law_firm": "법무법인 이지(담당변호사 손성진)",
     "construction_scope": "하자보수보증(1~10년). 보증금합계 3,854,204,740원. 책임제한 80%. 제척기간 독립(대법원 2013.2.28. 2010다65436)",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층간균열_충전식_에폭시단가조정", "work_type_major": "구조",
     "work_type_detail": "0.3mm 미만 층간균열→충전식 공법 유지. 다만 에폭시 씰링재 단가를 10,000원/㎏에서 피고 제시 6,930원/㎏으로 조정(감정인 동의: 소기 목적 달성 가능). 표면처리 주장 배척(방수키 미증명+건설감정실무2016)",
     "location_category": "공용/전유", "location_sub": "외벽/옥상/옥탑/계단실/지하주차장",
     "defect_type": "부실시공", "warranty_year": "10년차", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "충전식 공법 유지+에폭시 단가 6,930원 조정", "secondary_causes": ["방수키 시공 미증명","건설감정실무(2016) 충전식 원칙"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "타일_부착강도_중복보수비_공제", "work_type_major": "건축",
     "work_type_detail": "[공용전31] 계단실/EV홀 바닥벽체 타일 부착강도 부족시공+[전유전1] 욕실발코니 타일 부착강도 부족시공. 피고: 들뜸탈락 재시공→부착강도 치유→중복. 법원: 재시공 시 부착강도 온전히 시공→중복 보수비 공제(공용490,633원, 전유1,170,997원 제외)",
     "location_category": "공용/전유", "location_sub": "계단실/EV홀/욕실/발코니",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "타일 재시공→부착강도 치유→중복 보수비 공제", "secondary_causes": ["뒷채움 100% 기준 유지(표준시방서)"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "조경수_고사_하자제외", "work_type_major": "조경",
     "work_type_detail": "[공용후156] 단지내 조경수 고사. 피고: 2018.11/2019.9 대체식재+관리소장 확인+추가식재 172,110,756원. 법원: (1)하자담보기간(2019.4.11) 전후 보수 완료→고사=기간 이후 발생 가능, (2)추가식재비(172M)>고사보수비(34M)→하자 제외",
     "location_category": "공용부분", "location_sub": "단지내 조경",
     "defect_type": "부실시공", "warranty_year": "3년차", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "추가식재비(172M)>하자보수비(34M)→하자 제외", "secondary_causes": ["담보기간 전후 보수 완료 확인"], "liability_limit_applied": False, "liability_ratio": None}},
    {"defect_id": "선보수비_제외", "work_type_major": "기타",
     "work_type_detail": "원고: 세대 내 오배수관수리, 누수, 결로, 월패드 수리 등 선보수비 3,393,000원→피고 부담 주장. 법원: (1)감정인 별도 감정 없이 원고 제출 자료만 확인, (2)적정 정도·범위 객관적 확인 불가, (3)하자 발생 시기·원인 불분명→하자 제외",
     "location_category": "전유부분", "location_sub": "세대 내",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "선보수비=객관적 검증 불가→하자 제외", "secondary_causes": ["감정인 별도 감정 미실시"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "서울보증보험", "bond_amount": 385420480, "coverage_period": "2016.04.11~2017.04.10", "judgment_amount": 53047717, "status": "하자66M×80%=53M<보증금385M"},
    {"bond_type": "하자보수보증(2년)", "issuer": "서울보증보험", "bond_amount": 963551180, "coverage_period": "2016.04.11~2018.04.10", "judgment_amount": 161023472, "status": "하자201M×80%=161M<보증금963M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "서울보증보험", "bond_amount": 770840950, "coverage_period": "2016.04.11~2019.04.10", "judgment_amount": 2560047, "status": "하자3.2M×80%=2.5M<보증금770M"},
    {"bond_type": "하자보수보증(4년)", "issuer": "서울보증보험", "bond_amount": 578130710, "coverage_period": "2016.04.11~2020.04.10", "judgment_amount": 131807427, "status": "하자164M×80%=131M<보증금578M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "서울보증보험", "bond_amount": 578130710, "coverage_period": "2016.04.11~2021.04.10", "judgment_amount": 57804425, "status": "하자72M×80%=57M<보증금578M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "서울보증보험", "bond_amount": 578130710, "coverage_period": "2016.04.11~2026.04.10", "judgment_amount": 290048881, "status": "하자362M×80%=290M<보증금578M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "대우건설(분양자겸시공사)", "area_type": "채권양도 669세대(97.361%)",
     "warranty_year": "전체(제척기간 도과분 제외)",
     "repair_cost_subtotal": 3007416995, "repair_cost_adjusted": 2836882514,
     "joint_liability_amount": None, "final_liability_amount": 2269506011,
     "notes": "공용1,685M+전유1,321M=3,007M→양도비율 반영→2,836M×80%=2,269,506,011원. 1차(604.5세대/87.938%): 2,118,761,674원, 2차(42세대/6.150%): 139,487,589원, 3차(15세대/2.182%): 7,515,409원, 4차(7.5세대/1.090%): 3,741,337원. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "서울보증보험(보증)", "area_type": "사용검사 후 하자",
     "warranty_year": "1~10년차",
     "repair_cost_subtotal": 870364964, "repair_cost_adjusted": None,
     "joint_liability_amount": 678763282, "final_liability_amount": 696291971,
     "notes": "합계696M(1년53M+2년161M+3년2.5M+4년131M+5년57M+10년290M). 공동678M(대우건설과)+단독17M. 제척기간 독립(2010다65436). 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 4, "has_appendix_table": True,
    "appendix_pages": "별지1(채권양도세대 정리표), 별지2(공용부분), 별지3(전유부분), 별지4(차수별 전유부분)",
    "extraction_confidence": "high",
    "extraction_notes": "36/52페이지 추출. 대우건설=분양자겸시공사 단독 책임. 에폭시 씰링재 단가 6,930원 조정(피고 제시 제품 소기 목적 달성 인정). 타일 부착강도/뒷채움 중복보수비 공제. 가요전선관 하자 인정(공사시방서 우선). 소제구 미시공 하자 인정. 대피공간 도어체크 미시공 하자 인정. 조경수 고사 추가식재 공제(172M). 선보수비 제외. 책임제한 80%. 8개동 687세대."
  }
}

# ── P062: 평택비전푸르지오 ──
p062 = {
  "project": {
    "project_id": "P062", "case_no": "2019가합593861", "case_name": "하자보수금 등 청구",
    "project_name": "평택비전푸르지오", "location": "평택시 용죽1로 14(용이동)",
    "total_units": 761, "total_buildings": None, "use_approval_date": "2016-12-09",
    "lawsuit_date": "2019-12-30", "judgment_date": "2022-07-13",
    "court_name": "서울중앙지방법원", "court_division": "제36민사부"
  },
  "parties": [
    {"party_name": "평택비전푸르지오입주자대표회의", "party_role": "원고",
     "representative": "명상현(회장)", "law_firm": "법무법인 태성(담당변호사 임아영, 성경화, 이나연)",
     "construction_scope": None, "liability_ratio": None, "area_assignment_ratio": 0.9306},
    {"party_name": "주식회사 피데스개발", "party_role": "피고_분양자(시행사)",
     "representative": "김건희(대표이사)", "law_firm": "변호사 이백수",
     "construction_scope": "시행사/분양자. 하나자산신탁과 관리형토지신탁계약→2019.12.17 정산합의→신탁계약 종료→권리·의무 면책적 승계. 집합건물법§9①+민법§667 하자담보책임. 재무상태표 745억 자산→무자력 부정",
     "liability_ratio": 0.80, "area_assignment_ratio": None},
    {"party_name": "주식회사 대우건설", "party_role": "피고_시공사(청구기각)",
     "representative": "백정완(대표이사)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철, 성학녕)",
     "construction_scope": "시공사. 집합건물법§9①③: 피데스개발에 회생/파산/해산/무자력 사유 미인정(법인세 미납이나 체납 없음+자산 745억)→시공사 직접 책임 부정→청구 기각",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "건설공제조합", "party_role": "피고_보증",
     "representative": "최영묵(이사장)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철, 성학녕)",
     "construction_scope": "하자보수보증(2/3/5/10년). 보증금합계 2,767,955,806원. 책임제한 80%. 보증채권자: 평택시장→원고",
     "liability_ratio": 0.80, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "층간균열_충전식_공법", "work_type_major": "구조",
     "work_type_detail": "[공용1-1,1-2] 각동 외벽·옥상·옥탑 균열. 0.3mm 미만 층간균열→충전식 균열보수 공법. 표면처리 배척(방수키 미증명+구조체 균열+건설감정실무)",
     "location_category": "공용부분", "location_sub": "외벽/옥상/옥탑",
     "defect_type": "부실시공", "warranty_year": "10년차", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "0.3mm 미만 층간균열→충전식 공법(표면처리 배척)", "secondary_causes": ["감정인: 내부까지 이어진 균열 확인"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "액체방수_6mm_10mm_기준", "work_type_major": "방수",
     "work_type_detail": "[공용10-19,전유9-1,9-3] 시멘트 액체방수 두께 부족(벽6mm,바닥10mm). 피고: 준공도면 두께 지시 없음+4mm 기준. 법원: (1)대한건축학회 최소두께 기준, (2)표준시방서 두께삭제=측정어려움(무관 아님), (3)실제 누수 발생→하자 인정",
     "location_category": "공용/전유", "location_sub": "승강로/계단/세대욕실",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "대한건축학회 최소두께(벽6mm/바닥10mm) 미달+실제 누수", "secondary_causes": ["표준시방서 삭제=측정어려움"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "조경수_추가식재_공제", "work_type_major": "조경",
     "work_type_detail": "[공용8-8,10-3] 조경식재 고사·미식재·규격불량(301,264,583원). 피고: 2019.12.19 보수완료 확인+추가식재 223,689,298원 공제. 법원: (1)면책 부정(확인서≠합의서+불충분 보수 후 재발 가능), (2)다만 추가식재 공제 인정→77,575,285원만 인정",
     "location_category": "공용부분", "location_sub": "단지내 조경",
     "defect_type": "부실시공", "warranty_year": "3년차", "judgment_result": "PARTIALLY_ACCEPTED",
     "cause_profile": {"primary_cause": "추가식재비(223M) 공제→77,575,285원만 인정", "secondary_causes": ["확인서≠면책 합의서"], "liability_limit_applied": True, "liability_ratio": 0.80}},
    {"defect_id": "노무비_포함_도막방수", "work_type_major": "방수",
     "work_type_detail": "[공용10-12,10-13] 옥상 바닥 방수공사 누락·축소. 피고: 무근콘크리트 하중→두께감소+노무비 동일→재료비 차액만. 법원: (1)준공도면 두께 미달=하자, (2)시공물량 증가→노무비 증가→포함 정당, (3)다만 피고 주장 사유는 책임제한에서 반영",
     "location_category": "공용부분", "location_sub": "옥상 바닥/벽체",
     "defect_type": "부실시공", "warranty_year": "변경시공", "judgment_result": "ACCEPTED",
     "cause_profile": {"primary_cause": "시공물량 증→노무비 증→포함 정당", "secondary_causes": ["피고 주장 사유→책임제한 반영"], "liability_limit_applied": True, "liability_ratio": 0.80}}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "건설공제조합", "bond_amount": 415193370, "coverage_period": "2016.12.01~2018.11.30", "judgment_amount": 169012320, "status": "하자211M×80%=169M<보증금415M"},
    {"bond_type": "하자보수보증(3년)", "issuer": "건설공제조합", "bond_amount": 1107182323, "coverage_period": "2016.12.01~2019.11.30", "judgment_amount": 192002130, "status": "하자240M×80%=192M<보증금1,107M"},
    {"bond_type": "하자보수보증(5년)", "issuer": "건설공제조합", "bond_amount": 691988952, "coverage_period": "2016.12.01~2021.11.30", "judgment_amount": 133021768, "status": "하자166M×80%=133M<보증금691M"},
    {"bond_type": "하자보수보증(10년)", "issuer": "건설공제조합", "bond_amount": 553591161, "coverage_period": "2016.12.01~2026.11.30", "judgment_amount": 463255658, "status": "하자579M×80%=463M<보증금553M"}
  ],
  "liability_aggregation": [
    {"responsible_party": "피데스개발(분양자/시행사)", "area_type": "채권양도 709세대(93.06%)",
     "warranty_year": "전체(제척기간 도과분 제외)",
     "repair_cost_subtotal": 2950960156, "repair_cost_adjusted": None,
     "joint_liability_amount": None, "final_liability_amount": 2113977664,
     "notes": "1차(484세대/63.66%): 1,511,800,637원, 2차(133세대/17.31%): 358,197,836원, 3차(27세대/3.56%): 72,474,152원, 4차(65세대/8.53%): 171,505,039원. 합계2,113M(×80%). 2차 이후 2년차·3년차 제척기간 도과분 제외. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "건설공제조합(보증)", "area_type": "사용검사 후 하자",
     "warranty_year": "2~10년차",
     "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": 807504817, "final_liability_amount": 957291876,
     "notes": "합계957M(2년169M+3년192M+5년133M+10년463M). 공동807M(피데스개발과)+단독149M. 제척기간 도과 세대분 반영. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 4, "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분), 별지2(전유부분), 별지3(전유세대별 집계표) - 63페이지 별지",
    "extraction_confidence": "medium",
    "extraction_notes": "22/85페이지 추출(별지 63페이지 제외). OCR 노이즈 다수(바코드·워터마크 혼입). 주요 판시: (1)피데스개발=시행사(하나자산신탁 관리형토지신탁→정산합의→면책적 승계), (2)대우건설 청구 기각(피데스개발 무자력 부정: 자산745억+체납 없음), (3)건설공제조합 보증(1년차 없음=2~10년), (4)층간균열 충전식, (5)액체방수 벽6mm/바닥10mm, (6)조경수 추가식재 공제(223M→77M만 인정), (7)노무비 포함 시공비 차액, (8)책임제한 80%, (9)761세대"
  }
}

# ── P063: 롯데캐슬캠퍼스타운 (대법원 상고기각) ──
p063 = {
  "project": {
    "project_id": "P063", "case_no": "2022다295540(대법원)",
    "case_name": "손해배상(기)", "project_name": "롯데캐슬캠퍼스타운",
    "location": None, "total_units": None, "total_buildings": None,
    "use_approval_date": None, "lawsuit_date": None,
    "judgment_date": "2023-02-02", "court_name": "대법원", "court_division": "제3부"
  },
  "parties": [
    {"party_name": "원고(상고인)", "party_role": "원고(상고인)",
     "representative": None, "law_firm": None,
     "construction_scope": "롯데캐슬캠퍼스타운 입주자대표회의(추정). 상고이유 불비→기각",
     "liability_ratio": None, "area_assignment_ratio": None},
    {"party_name": "피고(피상고인)", "party_role": "피고(피상고인)",
     "representative": None, "law_firm": None,
     "construction_scope": "롯데건설 등(추정). 원심 판결 확정",
     "liability_ratio": None, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "상고기각_이유불비", "work_type_major": "기타",
     "work_type_detail": "대법원: '상고이유에 관한 주장은 상고심절차에 관한 특례법 제4조에 해당하여 이유 없음'→상고 기각. 원심 판결(2심) 확정. 1심/2심 본문 미확보→하자 세부 내역 확인 불가",
     "location_category": "법리", "location_sub": "상고심",
     "defect_type": "기타", "warranty_year": "전체", "judgment_result": "REJECTED",
     "cause_profile": {"primary_cause": "상고심절차특례법§4→상고 기각(이유불비)", "secondary_causes": ["원심 판결 확정"], "liability_limit_applied": False, "liability_ratio": None}}
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {"responsible_party": "피고(피상고인)", "area_type": "원심 확정",
     "warranty_year": "전체", "repair_cost_subtotal": None, "repair_cost_adjusted": None,
     "joint_liability_amount": None, "final_liability_amount": None,
     "notes": "대법원 상고기각→원심(2심) 확정. 1심/2심 판결문 미확보→구체적 인용액·당사자·하자항목 미상. 소송비용: 상고인(원고) 부담"}
  ],
  "metadata": {
    "total_defect_items_found": 1, "has_appendix_table": False,
    "appendix_pages": "없음(대법원 판결문 4페이지)",
    "extraction_confidence": "low",
    "extraction_notes": "대법원 상고기각 판결문 4페이지. 사건번호 2022다295540. 상고심절차특례법§4 적용→상고이유 불비→기각. 1심/2심 판결문 미확보로 하자 세부 내역(인용액, 당사자, 책임제한율, 하자보수비 등) 확인 불가. 향후 하급심 판결문 확보 시 데이터 보완 필요."
  }
}

for name, data in [("P061", p061), ("P062", p062), ("P063", p063)]:
    path = os.path.join(BASE, f"{name}_judgment.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{name} saved → {path}")
print("\nAll 3 files saved successfully!")
