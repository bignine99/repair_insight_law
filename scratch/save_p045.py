import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p045 = {
  "project": {
    "project_id": "P045",
    "case_no": "2018가합546677, 2018가합567070(병합)",
    "case_name": "하자보수보증금 등 / 하자보수금(방화문) 등",
    "project_name": "불광롯데캐슬 아파트",
    "location": "서울 은평구 불광로 64(불광동)",
    "total_units": 488,
    "total_buildings": 8,
    "use_approval_date": "2013-09-30",
    "lawsuit_date": "2018-07-20",
    "judgment_date": "2022-07-08",
    "court_name": "서울중앙지방법원",
    "court_division": "제34민사부"
  },
  "parties": [
    {
      "party_name": "불광롯데캐슬 아파트입주자대표회의",
      "party_role": "원고",
      "representative": "김양근(대표자)",
      "law_firm": "법무법인 청맥(담당변호사 박영규)",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.976647
    },
    {
      "party_name": "롯데건설 주식회사",
      "party_role": "피고_시공사(채권자대위)",
      "representative": "하석주",
      "law_firm": "법무법인 진명(담당변호사 성승용)",
      "construction_scope": "시공사. 조합으로부터 도급→민법§667 하자담보. 원고→조합 대위→시공사 청구. 피보전채권 한도=1,384M. 피대위채권=1,977M×70%=1,384M(일치→전액행사 가능). 초과부분 645M 각하",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "불광제4구역 주택재개발정비사업 조합",
      "party_role": "피고_분양자(청산인)",
      "representative": "강혜성(청산인)",
      "law_firm": "법무법인(유한) 한별(담당변호사 변선보)",
      "construction_scope": "분양자/시행자. 구 집합건물법§9①→하자담보책임. 조합 2021.5.21 정기총회에서 해산 결의→무자력. 롯데건설과 부진정연대",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    },
    {
      "party_name": "주택도시보증공사",
      "party_role": "피고_보증",
      "representative": "권형택(사장)",
      "law_firm": "법무법인 진명(담당변호사 성승용)",
      "construction_scope": "하자보수보증계약(1~10년). 보증채권자=입주자대표회의(보증증권 자동 변경). 보증금액 합계 3,618,025,896원",
      "liability_ratio": 0.70,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "욕실벽타일_뒤채움_중복제외",
      "work_type_major": "마감",
      "work_type_detail": "[전유1-3] 욕실 벽타일 뒤채움 부실시공(11,167,876원). 피고: [추가1] 부착강도 보수비(에폭시 주입)와 중복. 법원: ①국토부 고시 §18/§99→뒤채움 부족시 접착재료 주입으로 보수 가능, ②[추가1]의 에폭시 주입으로 뒤채움 보수 동시 해결→중복 인정→제외",
      "location_category": "전유부분",
      "location_sub": "욕실 벽체",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "에폭시 주입 공법으로 뒤채움 보수 동시 가능→중복 제외",
        "secondary_causes": ["국토교통부 고시 제2021-1262호 §18, §99 적용"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "대피소방화문_도어체크_중복제외",
      "work_type_major": "마감",
      "work_type_detail": "[전유1-4] 대피소 방화문 도어체크 미설치(42,202,320원). 피고: [전유1] 방화문 재시공비 401,677,808원 중 대피공간 방화문짝 168,975,301원과 중복. 법원: 감정인도 방화문 비용 인정시 도어체크는 제외해야 한다는 의견→중복 인정→제외",
      "location_category": "전유부분",
      "location_sub": "세대 대피공간",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "방화문 재시공 비용에 도어체크 포함→중복 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "바닥타일_부착강도_인정",
      "work_type_major": "마감",
      "work_type_detail": "[전유추가11] 욕실 바닥타일 부착강도 부족(10,876,219원) + [공용추가1] 공용부 비타일 부착강도 부족(63,752,198원). 피고: 부착강도 기준=벽체 타일에만 적용, 바닥 타일은 탈락 가능성 없음. 법원: ①표준시방서 3.6.3 접착력 시험→벽체/바닥 구분 없이 적용, ②바닥 타일도 들뜸·파손 발생 가능, ③욕실 바닥 6개소 중 3개소 불합격→인정",
      "location_category": "전유+공용",
      "location_sub": "욕실 바닥/공용부",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "표준시방서 접착력 시험(3.6.3)→벽체/바닥 구분 없이 0.39MPa 기준 적용→바닥도 하자 인정",
        "secondary_causes": ["6개소 중 3개소 불합격→통계적 유의"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "골프클럽_식탁의자_HID레이어",
      "work_type_major": "마감",
      "work_type_detail": "[공용2-36] 주민공동시설 골프클럽 식탁·의자 미시공(272,403원). 피고: CAD 파일 레이어 'HID2'(=HIDDEN)→예시 가구일 뿐. 법원: 피고 주장 인용→제외. CAD 레이어 구분 기준에 의한 정밀 판단",
      "location_category": "공용부분",
      "location_sub": "주민공동시설 골프클럽",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "CAD 레이어 HID2=예시 가구→설치 의무 없음",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "콘크리트박스_커버_미시공제외",
      "work_type_major": "전기",
      "work_type_detail": "[공용2-62] E/V홀 조명기구 전원선로 후렉시블전선관 Box커버·커넥터 미시공(8,080,844원). 피고: 콘크리트박스에는 덮개 설치 규정 없음. 법원: ①감정인도 콘크리트박스 인정, ②2009년 건축전기설비공사 표준시방서→콘크리트 매입시 덮개 불요, ③대한전기협회 의견 동일→제외",
      "location_category": "공용부분",
      "location_sub": "각 동 E/V홀",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "콘크리트박스→표준시방서·전기협회 의견→덮개 설치 의무 없음",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    },
    {
      "defect_id": "조경수_추가식재_공제",
      "work_type_major": "조경",
      "work_type_detail": "[공용2-115] 조경 미식재·규격부족(241,768,576원) + [공용10-7-1] 조경수목 고사(27,281,419원). 피고 롯데건설: 교목 308주 추가식재(아세아환경조경, 2014.4~11) 163,831,256원 공제 요구. 법원: ①고사목 제거 후 추가식재→전체 조경 위한 비용, ②아파트 조경 하자 보수 비용으로 볼 수 있음→공제 인정(163,831,256원)",
      "location_category": "공용부분",
      "location_sub": "단지 내 조경",
      "defect_type": "부실시공",
      "warranty_year": "사용검사전",
      "judgment_result": "PARTIALLY_ACCEPTED",
      "cause_profile": {
        "primary_cause": "추가식재 비용 163,831,256원→하자보수비에서 공제 인정",
        "secondary_causes": ["교목 308주 추가→전체 조경 고려한 보수"],
        "liability_limit_applied": True,
        "liability_ratio": 0.70
      }
    },
    {
      "defect_id": "가전제품_시공하자_부정",
      "work_type_major": "기타",
      "work_type_detail": "[전유5-5-3] 주방 가스렌지/쿡탑/전기오븐/TV/라디오 불량(6,176,866원). 법원: ①가스렌지 29건(5.81%)/라디오 13건(2.6%)→발생비율 미미→공통 하자 아님, ②사용승인 후 6년11개월 경과 후 조사→시공하자 단정 불가, ③내구기간 경과+사용과실 경합→제외",
      "location_category": "전유부분",
      "location_sub": "주방 가전",
      "defect_type": "기타",
      "warranty_year": "사용검사전",
      "judgment_result": "REJECTED",
      "cause_profile": {
        "primary_cause": "발생비율 미미(5.81%/2.6%)+6년11개월 경과→시공하자로 단정 불가",
        "secondary_causes": ["내구기간 경과+사용과실 경합"],
        "liability_limit_applied": False,
        "liability_ratio": None
      }
    }
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(1년)", "issuer": "주택도시보증공사", "bond_amount": 361802589, "coverage_period": "2013.9.30~2014.9.29", "judgment_amount": 97773230, "status": "하자보수비 139,676,043×70%=97,773,230원 < 보증금액→책임제한 금액 전액 인정"},
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 904506474, "coverage_period": "2013.9.30~2015.9.29", "judgment_amount": 285294982, "status": "하자보수비 407,564,261×70%=285,294,982원 < 보증금액→책임제한 금액 전액 인정"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 723605181, "coverage_period": "2013.9.30~2016.9.29", "judgment_amount": 4694519, "status": "하자보수비 6,706,457×70%=4,694,519원 < 보증금액→책임제한 금액 전액 인정"},
    {"bond_type": "하자보수보증(4년)", "issuer": "주택도시보증공사", "bond_amount": 542703884, "coverage_period": "2013.9.30~2017.9.29", "judgment_amount": 11320775, "status": "하자보수비 16,172,536×70%=11,320,775원 < 보증금액→책임제한 금액 전액 인정"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 542703884, "coverage_period": "2013.9.30~2018.9.29", "judgment_amount": 60665908, "status": "하자보수비 86,665,584×70%=60,665,908원 < 보증금액→책임제한 금액 전액 인정"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 542703884, "coverage_period": "2013.9.30~2023.9.29", "judgment_amount": 147062620, "status": "하자보수비 210,089,458×70%=147,062,620원 < 보증금액→책임제한 금액 전액 인정"}
  ],
  "liability_aggregation": [
    {
      "responsible_party": "조합(분양자) + 롯데건설(시공사) 부진정연대",
      "area_type": "채권양도세대(97.6647%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 1977386206,
      "repair_cost_adjusted": 1384170344,
      "joint_liability_amount": 1384170344,
      "final_liability_amount": 1384170344,
      "notes": "공용(1,127M×97.6647%=1,101M)+전유(876M)=1,977M→70%=1,384M. 조합 무자력→원고 채권자대위→롯데건설 청구. 피보전채권=피대위채권(1,384M)→전액행사 가능. 초과부분 645M 각하(당사자적격 부존재)"
    },
    {
      "responsible_party": "주택도시보증공사(보증)",
      "area_type": "사용검사 후 하자(보증기간별)",
      "warranty_year": "1~10년차",
      "repair_cost_subtotal": 866873339,
      "repair_cost_adjusted": 606812034,
      "joint_liability_amount": 595361180,
      "final_liability_amount": 606812034,
      "notes": "보증금 합계 606,812,034원. 그 중 채권양도세대 관련=595,361,180원(조합/롯데건설과 공동부담)+단독부담=11,450,854원. 공동부담=공용사용검사후 587M×97.6647%×70%=401M + 전유사용검사후(279M-미양도2.6M)×70%=193M=595M"
    }
  ],
  "metadata": {
    "total_defect_items_found": 7,
    "has_appendix_table": True,
    "appendix_pages": "별지1(공용부분 항목별 하자보수비 집계표), 별지2(전유부분 항목별 하자보수비 집계표), 별지3(채권양도세대별 전유부분 하자보수비 집계표 876,110,775원)",
    "extraction_confidence": "high",
    "extraction_notes": "OCR 품질 우수. 핵심쟁점: (1)책임제한 70%: 사용승인~감정 약6년3개월, 자연노화+관리잘못+개별항목 제외분 참작. (2)채권자대위: 피보전채권=피대위채권(1,384M) 일치→전액행사, 초과분 645M 각하(당사자적격 부존재). (3)부진정연대: 조합(분양자)+롯데건설(시공사)→동일 하자 보수 목적→부진정연대. (4)보증공사: 부진정연대 아닌 '공동부담' 관계→채권양도세대 관련 595M(공동)+11M(단독)=606M. (5)개별하자: 바닥타일 부착강도 인정(표준시방서 3.6.3 벽·바닥 무차별), 뒤채움/도어체크 중복제외, 골프클럽 HID2 레이어 제외, 콘크리트박스 덮개 불요, 가전제품 시공하자 부정(발생비율 미미), 조경수 추가식재 163M 공제. (6)방화문: 병합사건(2018가합567070)→별도 방화문 하자보수비 포함. 총 하자보수비 2,021,512,547원(공용1,127M+전유893M+방화문 포함)."
  }
}

outpath = os.path.join('structured_v2', 'P045_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p045, f, ensure_ascii=False, indent=2)
print(f'P045 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
