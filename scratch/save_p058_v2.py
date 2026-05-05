import json, os

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

p058 = {
    "project": {
        "project_id": "P058",
        "case_no": "2019가합575866",
        "case_name": "손해배상(기)",
        "project_name": "e편한세상금빛그랑메종",
        "location": "부천시 심곡본동",
        "total_units": 972,
        "total_buildings": 10,
        "use_approval_date": "2016-01-28",
        "lawsuit_date": "2019-08-14",
        "judgment_date": "2022-06-09",
        "court_name": "서울중앙지방법원",
        "court_division": "제35민사부"
    },
    "parties": [
        {
            "party_name": "e편한세상금빛그랑메종 입주자대표회의",
            "party_role": "원고",
            "representative": "회장",
            "law_firm": "법무법인 태성",
            "construction_scope": None,
            "liability_ratio": None,
            "area_assignment_ratio": 0.954812
        },
        {
            "party_name": "주식회사 원산업",
            "party_role": "피고_분양자(시행사)",
            "representative": "대표이사",
            "law_firm": "법무법인(유한) 한별",
            "construction_scope": "사업주체/분양자. 집합건물법§9①에 따른 하자담보책임. 자본총계 155~192억원, 당기순이익 38억원→무자력 인정 불가→채권자대위 부적법",
            "liability_ratio": 0.80,
            "area_assignment_ratio": None
        },
        {
            "party_name": "주식회사 대우건설",
            "party_role": "피고_시공사(소각하/기각)",
            "representative": "백정완(대표이사)",
            "law_firm": "법무법인(유한) 한별",
            "construction_scope": "시공사. (1)주택법§46: 내력구조부 중대하자 미인정→손배책임 부정, (2)채권자대위: 피고 원산업 무자력 미증명→소 각하, (3)집합건물법§9③: 원산업 무자력 미인정→직접청구 기각. 모든 청구 각하/기각",
            "liability_ratio": None,
            "area_assignment_ratio": None
        },
        {
            "party_name": "서울보증보험 주식회사",
            "party_role": "피고_보증",
            "representative": "대표이사",
            "law_firm": "법무법인(유한) 한별",
            "construction_scope": "하자보수보증(1/2/3/4/5/10년). 보증금합계 4,826,555,320원. 책임제한 80%. 보증채권자: 부천시장→원고 자동승계",
            "liability_ratio": 0.80,
            "area_assignment_ratio": None
        }
    ],
    "defect_items": [
        {
            "defect_id": "착공도면_vs_준공도면_기준",
            "work_type_major": "공통",
            "work_type_detail": "공용[001]~[006]: 착공도면에만 존재/준공도면에서 삭제·변경된 항목(빗물받이블럭 규격축소, 아스콘포장 규격축소, 볼라드 삭제 등). 총 119,442,523원. 법원: (1)하자판정=준공도면 기준 원칙(대법원 2012다18762), (2)분양 시 착공도면대로 시공 약속 증거 없음, (3)준공검사 적법 완료→준공도면 우선, (4)기능상·미관상·안전상 지장 증거 부족→하자 불인정",
            "location_category": "단지내",
            "location_sub": "단지내 토목·조경",
            "defect_type": "설계변경",
            "warranty_year": "착공도면 항목",
            "judgment_result": "REJECTED",
            "cause_profile": {
                "primary_cause": "준공도면 기준 원칙→착공도면 변경 항목 하자 불인정",
                "secondary_causes": ["대법원 2012다18762", "대법원 2016다28989"],
                "liability_limit_applied": False,
                "liability_ratio": None
            }
        },
        {
            "defect_id": "준공내역서_보충기준_뿜칠두께",
            "work_type_major": "건축",
            "work_type_detail": "공용[098] 지하주차장 천장 뿜칠두께 상이시공. 준공도면·시방서에 두께 지시 없으나 준공내역서 'T10 무기질계' 기재. 법원: (1)시설안전법§9→준공내역서=설계도서 포함(수량산출서 해당), (2)주택 설계도서 작성기준§10②→우선순위: 특별시방서>설계도면>일반시방서>수량산출서>시공도면, (3)준공내역서가 준공도면 보충→10mm 기준 적용. 하자보수비 309,684,495원 인정",
            "location_category": "공용부분",
            "location_sub": "지하주차장 천장",
            "defect_type": "부실시공",
            "warranty_year": "변경시공",
            "judgment_result": "ACCEPTED",
            "cause_profile": {
                "primary_cause": "준공내역서=설계도서(수량산출서)→준공도면 보충 기준→T10 미달 하자",
                "secondary_causes": ["시설안전법§9+시행령§6 별표2", "설계도서 작성기준§10②"],
                "liability_limit_applied": True,
                "liability_ratio": 0.80
            }
        },
        {
            "defect_id": "층간균열_충전식_공법",
            "work_type_major": "구조",
            "work_type_detail": "공용[001-05],[001-10],[002-01-⑤]: 외벽 층간균열. 피고: 방수키 시공→누수 위험 없으므로 0.3mm 미만은 표면처리. 법원: (1)층간균열=구조체 균열→중요 하자, (2)장기 방치→철근부식·내구력 감소, (3)방수키 시공=누수 방지일 뿐 외기유입·결로·단열성능 저하 미차단, (4)건설감정실무(2016): 층간균열→폭 무관 충전식, (5)발코니 확장 합법화(2005.12.2)→외벽 균열 피해 확대→충전식 공법 보수재(물가정보지 단가) 적정",
            "location_category": "공용부분",
            "location_sub": "외벽/옥탑 내력벽·비내력벽",
            "defect_type": "부실시공",
            "warranty_year": "10년차",
            "judgment_result": "ACCEPTED",
            "cause_profile": {
                "primary_cause": "0.3mm 미만 층간균열→충전식 균열보수(표면처리 배척)",
                "secondary_causes": ["건설감정실무(2016) 충전식 원칙", "방수키=누수만 방지, 외기유입 미차단"],
                "liability_limit_applied": True,
                "liability_ratio": 0.80
            }
        },
        {
            "defect_id": "조경수_고사_추가식재_공제",
            "work_type_major": "조경",
            "work_type_detail": "공용[039],[089-1],[089-2]: 조경식재 고사·미식재·상이식재. 피고: 2018.6/11월 하자보수 완료+관리소장 확인서 수령+추가식재 109,310,095원 공제 주장. 법원: (1)조경수 고사=부실식재→서서히 진행(하자담보기간 내 발생 추정), (2)다만 추가식재 210그루(109,310,095원)>하자보수비(54,964,584원)→하자에서 제외. 피고 주장 일부 인용",
            "location_category": "공용부분",
            "location_sub": "단지내 조경",
            "defect_type": "부실시공",
            "warranty_year": "3년차",
            "judgment_result": "PARTIALLY_ACCEPTED",
            "cause_profile": {
                "primary_cause": "추가식재비(109M)>하자보수비(54M)→조경 하자 제외",
                "secondary_causes": ["고사목=부실식재(담보기간 내)", "추가식재 공제 인정"],
                "liability_limit_applied": True,
                "liability_ratio": 0.80
            }
        },
        {
            "defect_id": "창호_사춤_폴리우레탄_인정",
            "work_type_major": "건축",
            "work_type_detail": "공용[073] 계단실 E/V홀 창호 주위 시멘트 모르타르 사춤 미시공(8,856,071원). 피고: 공사시방서→모르타르/폴리우레탄폼 선택 가능→폴리우레탄폼 시공=하자 아님. 법원: (1)공사시방서>표준시방서(원칙), (2)공사시방서에 선택적 시공 명기, (3)폴리우레탄폼=중대한 기능·안전상 지장 없음, (4)보충적 기준 적용 불가→하자 제외",
            "location_category": "공용부분",
            "location_sub": "계단실/E/V홀 창호",
            "defect_type": "미시공",
            "warranty_year": "변경시공",
            "judgment_result": "REJECTED",
            "cause_profile": {
                "primary_cause": "공사시방서 선택적 시공(모르타르/폴리우레탄폼)→하자 불인정",
                "secondary_causes": ["공사시방서 우선 원칙", "중대한 기능·안전 지장 없음"],
                "liability_limit_applied": False,
                "liability_ratio": None
            }
        },
        {
            "defect_id": "무늬코트_상도_미시공_인정",
            "work_type_major": "건축",
            "work_type_detail": "공용[141] 계단실/E/V홀 벽체·천정 무늬코트 상도 미시공. 피고: KCC 납품확인서→상도재 납품 완료, 현장조사 시점 도막 유실 가능. 법원: (1)감정인: 수성싸인펜 자국 미지워짐→상도재 미시공, (2)납품확인서만으로 실제 시공 입증 부족(품질시험검사성적서 미제출), (3)조사방법(싸인펜 테스트) 불합리 아님→하자 인정",
            "location_category": "공용부분",
            "location_sub": "계단실/E/V홀",
            "defect_type": "미시공",
            "warranty_year": "변경시공",
            "judgment_result": "ACCEPTED",
            "cause_profile": {
                "primary_cause": "싸인펜 테스트→상도재 미시공 확인+납품확인서≠시공 증명",
                "secondary_causes": ["품질시험검사성적서 미제출", "감정인 조사방법 합리적"],
                "liability_limit_applied": True,
                "liability_ratio": 0.80
            }
        },
        {
            "defect_id": "노무비_포함_시공비차액",
            "work_type_major": "기타",
            "work_type_detail": "공용[100]/전유[033],[034]: 액체방수 두께·시공방법 상이시공, 보호 모르타르 두께 상이시공. 피고: 바름 횟수 동일→노무비 차이 없음→재료비 차액만. 법원: (1)시공비 차액=노무비 포함 개념, (2)두께 증가→운반·배합·비빔·바름 등 작업량 증가→노무비 증가 불가피, (3)감정인 판단 합리적→감액 배척",
            "location_category": "공용/전유",
            "location_sub": "지하PIT/욕실/발코니",
            "defect_type": "부실시공",
            "warranty_year": "변경시공",
            "judgment_result": "ACCEPTED",
            "cause_profile": {
                "primary_cause": "시공물량 증가→노무비 증가→시공비 차액(노무비 포함) 정당",
                "secondary_causes": ["시공비 차액=노무비 포함 개념"],
                "liability_limit_applied": True,
                "liability_ratio": 0.80
            }
        }
    ],
    "warranty_bonds": [
        {"bond_type": "하자보수보증(1년)", "issuer": "서울보증보험", "bond_amount": 482655530, "coverage_period": "2016.01.28~2017.01.28", "judgment_amount": 157991220, "status": "하자197M×80%=157M<보증금482M"},
        {"bond_type": "하자보수보증(2년)", "issuer": "서울보증보험", "bond_amount": 1206638830, "coverage_period": "2016.01.28~2018.01.28", "judgment_amount": 79069463, "status": "하자98M×80%=79M<보증금1,206M"},
        {"bond_type": "하자보수보증(3년)", "issuer": "서울보증보험", "bond_amount": 965311060, "coverage_period": "2016.01.28~2019.01.28", "judgment_amount": 16313180, "status": "하자20M×80%=16M<보증금965M"},
        {"bond_type": "하자보수보증(4년)", "issuer": "서울보증보험", "bond_amount": 723983300, "coverage_period": "2016.01.28~2020.01.28", "judgment_amount": 229110908, "status": "하자286M×80%=229M<보증금723M"},
        {"bond_type": "하자보수보증(5년)", "issuer": "서울보증보험", "bond_amount": 723983300, "coverage_period": "2016.01.28~2021.01.28", "judgment_amount": 129778193, "status": "하자162M×80%=129M<보증금723M"},
        {"bond_type": "하자보수보증(10년)", "issuer": "서울보증보험", "bond_amount": 723983300, "coverage_period": "2016.01.28~2026.01.28", "judgment_amount": 333247075, "status": "하자416M×80%=333M<보증금723M"}
    ],
    "liability_aggregation": [
        {
            "responsible_party": "원산업(분양자/시행사)",
            "area_type": "채권양도 928세대(95.48%)",
            "warranty_year": "전체(제척기간 도과분 제외)",
            "repair_cost_subtotal": 2710781647,
            "repair_cost_adjusted": 2097372393,
            "joint_liability_amount": None,
            "final_liability_amount": 1677897914,
            "notes": "공용1,956M+전유722M→양도비율95.48%→공용1,867M+전유602M+안전관리비5M=2,097M×80%=1,677,897,914원. 1차(662세대/68.12%): 1,481,857,297원, 2차(266세대/27.36%): 196,040,616원. 대우건설 대위소송 각하(원산업 무자력 미증명)"
        },
        {
            "responsible_party": "서울보증보험(보증)",
            "area_type": "사용검사 후 하자",
            "warranty_year": "1~10년차",
            "repair_cost_subtotal": 1181887550,
            "repair_cost_adjusted": None,
            "joint_liability_amount": 773150462,
            "final_liability_amount": 947375749,
            "notes": "합계947M(1년157M+2년79M+3년16M+4년229M+5년129M+10년333M). 공동773M(원산업과)+단독174M. 제척기간 독립(대법원 2010다65436). 보증사 제척기간 도과 세대 반영(2차 양도세대 2,3,5년차 도과)"
        }
    ],
    "metadata": {
        "total_defect_items_found": 7,
        "has_appendix_table": True,
        "appendix_pages": "별지1(공용부분 하자목록별 하자보수비 집계표), 별지2(전유부분 하자목록별 하자보수비 집계표), 별지3(채권양도세대 전유부분 하자보수비), 별지4(제척기간 도과분)",
        "extraction_confidence": "high",
        "extraction_notes": "53페이지 전체 재추출 완료. 주요 판시: (1)준공내역서=설계도서(수량산출서)→준공도면 보충 기준(신규 판례), (2)착공도면 vs 준공도면: 하자판정=준공도면 기준 원칙(2012다18762), (3)층간균열 충전식 공법(0.3mm 미만 포함), (4)대우건설 채권자대위소송 각하(원산업 무자력 미증명: 자본총계 155~192억, 당기순이익 38억), (5)집합건물법§9③ 직접청구 기각(무자력 미인정), (6)공사시방서>표준시방서 원칙(창호 사춤: 폴리우레탄폼 허용), (7)노무비 포함 시공비 차액 산정(두께·물량 증가→작업량 증가), (8)조경수 추가식재 공제(109M>하자보수비54M→하자 제외), (9)무늬코트 상도 미시공(싸인펜 테스트), (10)책임제한 80%, (11)972세대 10동 대규모 단지"
    }
}

with open(os.path.join(BASE, "P058_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(p058, f, ensure_ascii=False, indent=2)
print("P058 saved successfully")
