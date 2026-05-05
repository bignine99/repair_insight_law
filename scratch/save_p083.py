import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"
data = {
  "project": {
    "project_id": "P083", "case_no": "2021가합24558", "case_name": "하자보수금 등 청구",
    "project_name": "래미안아트리치", "location": "서울 성북구 돌곶이로8길 22(석관동)",
    "total_units": 1091, "total_buildings": 14, "use_approval_date": "2019-02-28",
    "lawsuit_date": "2021-06-29", "judgment_date": "2025-06-12",
    "court_name": "서울북부지방법원", "court_division": "제11민사부"
  },
  "parties": [
    {"party_name": "래미안아트리치 입주자대표회의", "party_role": "원고",
     "representative": "노한준(회장)", "law_firm": "법무법인 태성(담당변호사 박규훈)",
     "liability_ratio": None, "area_assignment_ratio": 0.9553},
    {"party_name": "석관제2구역주택재개발정비사업조합", "party_role": "피고_분양자(해산→자백간주→85%적용)",
     "representative": "김재영(청산인)", "law_firm": None,
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "삼성물산 주식회사", "party_role": "피고_시공사(§9③ 조합해산→직접책임)",
     "representative": "고정석(대표이사)", "law_firm": "법무법인(유한) 대륙아주(담당변호사 전재기,문주혜)",
     "liability_ratio": 0.85, "area_assignment_ratio": None},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인(유한) 대륙아주(담당변호사 전재기,문주혜)",
     "liability_ratio": 0.85, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "타일_뒤채움_100%기준_삼성물산", "work_type_major": "건축/타일",
     "work_type_detail": "[공용14-08,전유11-02] 100%=2006 표준시방서. 평균59%. 노무비 포함. 공용5-03/전유4-01 철거재시공과 중복분 공제(-448K). 욕실장배면 미시공면적3,385㎡ 공제(-25.4M)→최종167.5M",
     "location_category": "공용/전유", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "PARTIAL"},
    {"defect_id": "준공내역서_보충기준_삼성물산", "work_type_major": "법리",
     "work_type_detail": "[공용전15] 창호주위 충진재→준공내역서 보충 인정+표준시방서 모르타르 충전→하자 인정. [공용전17/전유전14] 조적벽 초벌미장→건축시방서11.1.2 우선(두께 미적용)→하자 제외. [전유전13] 욕실 보호몰탈→준공내역서 보충 인정",
     "location_category": "공용/전유", "location_sub": "준공도면/내역서",
     "warranty_year": "변경시공", "judgment_result": "PARTIAL"},
    {"defect_id": "액체방수_두께부족_삼성물산", "work_type_major": "방수",
     "work_type_detail": "[공용14-14,14-19,전42,전유11-01] 바닥10mm/벽6mm. 1994→1999→2006 두께기준 삭제이나 품셈상 자재소요량 불변→두께 고려 필요. 4mm=부착강도 최소기준. 자재시방서≠특기시방서. 노무비 포함",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "도막방수_두께부족", "work_type_major": "방수",
     "work_type_detail": "[공용14-04,14-11,14-14,14-17,전59,전유11-01] 벽2mm/바닥3mm=2013표준시방서 참고. 2006시방서: 바닥3.5kg>2013 3.0kg→더 많은 자재 요구→일정 두께 확보 전제. 제품설명서≠특기시방서",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "도막방수_보강포_미시공", "work_type_major": "방수",
     "work_type_detail": "[공용14-12,전32,전60,전유전15] 준공도면/건축시방서 미지시이나 2006표준시방서 도막방수 보강포 시공 지시→표준시방서=보충적 기준. 제품설명서≠특기시방서",
     "location_category": "공용/전유", "location_sub": "방수",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조경수목_고사_인정", "work_type_major": "조경",
     "work_type_detail": "[공용11-04] 부실식재→서서히 고사=시공상 과실 추정. 담보책임기간내 발생 추인. 하자보수요청 이력 있음. 고사목 굴취/폐기물비용=별도 불포함(국토부고시 하자판정기준§88단서). 고사원인 복합→책임제한에서 참작",
     "location_category": "공용부분", "location_sub": "조경",
     "warranty_year": "3년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일_부착강도_부족", "work_type_major": "건축/타일",
     "work_type_detail": "[전유전12] 0.39N/mm²=2006표준시방서. 벽/바닥 구분 없음. 신축시 품질검사에 한정 아님→하자담보책임기간 내 유지 기준. KS L 1592/1593=타일시멘트/접착제 기준→타일 부착강도와 무관. 평균값 기준 배척",
     "location_category": "전유부분", "location_sub": "타일",
     "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "비단열부위_결로_인정", "work_type_major": "건축/단열",
     "work_type_detail": "[공용2-01,추가5,전유2-01] 비단열공간이라도=거래관념상 품질 미충족→하자. 국토부 하자판정기준§15③=유지관리 잘못 있을 경우 한정 배제(모든 비단열 배제 아님). 건설감정실무도 비단열 구분 없음",
     "location_category": "공용/전유", "location_sub": "단열/결로",
     "warranty_year": "사용검사후", "judgment_result": "ACCEPTED"},
    {"defect_id": "싱크대바닥_마감미시공", "work_type_major": "건축/마감",
     "work_type_detail": "[공용13-24,전유10-03] 준공도면 '가구로 가려지는 부분=최종마감재 미설치'→감정인 하자 제외. BUT 건설감정실무: 싱크대 하부 바닥=시멘트몰탈 노출=분진+미관→하자. 원고 주장 인용",
     "location_category": "공용/전유", "location_sub": "마감",
     "warranty_year": "미시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "대피공간_표시_미시공_배제", "work_type_major": "건축/설계",
     "work_type_detail": "[전유10-05] 사업허가시점(2008.5.30) 발코니구조변경기준=대피공간 표지판 규정 없음. 2010개정 후 시행이나 부칙→기존 건축허가 적용 배제. NFSC301=피난기구에 해당 안 됨",
     "location_category": "전유부분", "location_sub": "대피공간",
     "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "보증금액_전용_5→10년차", "work_type_major": "법리",
     "work_type_detail": "보증대상=공종별 특정(2,3,5년차 상호배타). BUT 10년차=부위기준→5년차 공종과 중복 가능. 내력구조부 하자=5년차+10년차 동시 해당→5년차 잔여→10년차 전용 허용. 3년차→불가(공종 불일치)",
     "location_category": "법리", "location_sub": "보증금 전용",
     "warranty_year": "5~10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "층간균열_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용1-1-2,1-2-4] 건설감정실무=층간균열 폭 무관 충전식. 방수키 시공이어도 적절 설치/우수방지 미확인→표면처리 불충분. 재료비/노무비=건설감정실무 일위대가 적용",
     "location_category": "공용부분", "location_sub": "외벽",
     "warranty_year": "10년차", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 112194168, "judgment_amount": 112194168, "status": "85%적용(보증금<책임제한액→보증금 한도)"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 299184446, "judgment_amount": 185669525, "status": "85%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 186990278, "judgment_amount": 64001000, "status": "85%적용(잔여=5년차→10년차 전용)"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 149592223, "judgment_amount": 272581632, "status": "85%적용(10년차초과→5년차 전용분 122.9M 포함)"}
  ],
  "liability_aggregation": [
    {"responsible_party": "조합(분양자)+삼성물산(시공사, 공동)",
     "area_type": "채권양도1,046세대(95.53%)",
     "final_liability_amount": 3510704533,
     "notes": "조합 단독: 3,510,704,533원(=4,130M×85%). 조합 해산(2020.7.15)→자백간주. 삼성물산: 3,433,152,682원(=4,039M×85%, 제척기간 반영). §9③. 4차 분할. 민법 연5%→판결선고일 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 634446325,
     "notes": "공동(삼성물산/조합과)=634M. 85%적용. 2년차 보증금초과→3년차 전용 불가(공종 배타). 5년차 잔여→10년차 전용 가능(내력구조부 중복). 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 12, "has_appendix_table": True,
    "appendix_pages": "별지1~4(별도 미표기)",
    "extraction_confidence": "high",
    "extraction_notes": "72페이지 전체 추출. 서울북부지방법원(특수 관할). 보조참가인: 다우산업개발(설계)+TK엘리베이터코리아(승강기). 재개발정비사업조합 해산(2020.7.15)→§9③→삼성물산 직접책임. 조합=자백간주(불출석). 2025.6.12 선고(최신 판결). 주요 판시 12건: (1)타일100%(중복공제/욕실장면적 공제), (2)준공내역서 보충기준(부분 인정/배척), (3)액체방수 10/6mm, (4)도막방수 3/2mm, (5)보강포 미시공, (6)조경고사=시공과실 추정, (7)타일부착강도 0.39N/mm², (8)비단열결로=하자, (9)싱크대바닥=하자, (10)대피공간표시=미적용, (11)보증금전용(5→10년차), (12)층간균열 충전식"
  }
}
path = os.path.join(BASE, "P083_judgment.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"P083 saved -> {path}")
