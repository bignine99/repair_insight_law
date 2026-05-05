import json, os
BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

# P102
data102 = {
  "project": {
    "project_id": "P102", "case_no": "2022가합541938",
    "case_name": "하자보수에 갈음하는 손해배상 등 청구",
    "project_name": "당산롯데캐슬프레스티지 아파트", "location": "서울 영등포구 영신로 237(당산동4가)",
    "total_units": 198, "total_buildings": 2, "use_approval_date": "2017-07-28",
    "lawsuit_date": "2022-07-26", "judgment_date": "2024-12-10",
    "court_name": "서울중앙지방법원", "court_division": "제18민사부"
  },
  "parties": [
    {"party_name": "당산롯데캐슬프레스티지아파트 입주자대표회의", "party_role": "원고",
     "representative": "최석원(회장)", "law_firm": "변호사 최연희, 김태은",
     "liability_ratio": None, "area_assignment_ratio": 0.9595},
    {"party_name": "롯데건설 주식회사", "party_role": "피고_시공사(§9③ 해산→직접책임)",
     "representative": "박현철(대표이사)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철,성학녕)",
     "liability_ratio": 0.75, "area_assignment_ratio": None,
     "notes": "분양자=당산제4구역 주택재개발정비사업조합(2019.8.29 해산)→§9③ 분양자 해산→시공사 직접 손해배상책임 인정"},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인(유한) 한별(담당변호사 박현철,성학녕)",
     "liability_ratio": 0.75, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "분양자_해산_시공사_직접책임", "work_type_major": "법리",
     "work_type_detail": "분양자=당산제4구역 재개발조합→2019.8.29 조합원총회 결의 해산→§9③ 분양자 해산→시공사 롯데건설 직접 책임",
     "location_category": "법리", "location_sub": "시공사 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "2_3년차_제척기간_준수", "work_type_major": "법리",
     "work_type_detail": "사용검사2017.7.28. 원고 2018.7.12~2021.5.28 수회 보수요청(공용220건+전유570건). 구분소유자 전원 명의 포괄적 권리행사→2,3년차 제척기간 준수 인정(2009다34405, 2002다73333)",
     "location_category": "법리", "location_sub": "제척기간", "warranty_year": "2~3년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "준공내역서_보충적_하자판단기준", "work_type_major": "법리",
     "work_type_detail": "사용승인도면에 누락/미기재 사항→준공내역서가 보충적 하자판단기준(설계도서 우선순위: 특별시방서>설계도면>일반/표준시방서>수량산출서). 선홈통(공용10-18), 무기질계뿜칠(공용11-23) 적용",
     "location_category": "법리", "location_sub": "하자판단기준", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "층이음균열_0.3mm미만_충전식", "work_type_major": "건축/구조",
     "work_type_detail": "[공용01-01-05,01-02-05] 0.3mm미만 층간균열→충전식 보수(건설감정실무2016). 방수키 시공→BUT 외기유입/결로/단열성능저하 차단불가. 표면처리=은폐에 불과→근본보수 아님. 다만 피고제시 제품단가 적용→121,975,739원",
     "location_category": "공용부분", "location_sub": "외벽균열", "warranty_year": "10년차", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "액체방수_시방서기준_벽6mm_바닥10mm", "work_type_major": "방수",
     "work_type_detail": "[공용11-05~09,전유11-01~03] 설계도면 미표기→사업계획승인(2008.11.28)당시 설계도서작성기준§10 특별시방서>설계도면→건축공사시방서 벽6mm/바닥10mm 우선적용. 2013표준시방서 4mm=부착강도 측정용 최소두께→하자기준 아님",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "타일뒤채움_100%_기준", "work_type_major": "건축/타일",
     "work_type_detail": "[공용11-2,전유11-4] 떠붙이기공법→뒷면 전체 몰탈→100% 기준. 건축기술지침 80%=밀착률 최소기준. 2021개정 표준시방서 80%=사업계획승인 이전→미적용. 공용2,999,071원+전유99,829,987원",
     "location_category": "공용/전유", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "조적벽체_몰탈바르기_18mm기준", "work_type_major": "건축/미장",
     "work_type_detail": "[전유11-06] 2006표준시방서 내벽 초벌7mm+재벌7mm+정벌4mm=18mm. 실측평균10.8mm→차액 46,519,759원. 2013시방서 15mm=사업계획승인 전→미적용",
     "location_category": "전유부분", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED"},
    {"defect_id": "무기질계뿜칠_피고제품_저렴한방법_적용", "work_type_major": "건축/도장",
     "work_type_detail": "[공용11-23] 준공내역서T=10mm기준. 실측평균5.53mm. 감정인 93,002,361원→피고제시 POR-LITE 단가적용 23,250,590원으로 감액(저렴한방법, 2004다35625)",
     "location_category": "공용부분", "location_sub": "뿜칠", "warranty_year": "변경시공", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "엘리베이터_선보수비_배척", "work_type_major": "설비",
     "work_type_detail": "[공용07-04] 감정인 현장조사시 기보수완료→원고 제출 선보수자료만 기준→적정성 미확인→하자 배척(17,681,180원 제외)",
     "location_category": "공용부분", "location_sub": "설비", "warranty_year": "3년차", "judgment_result": "REJECTED"},
    {"defect_id": "고사목_하자인정_추가식재비_비공제", "work_type_major": "조경",
     "work_type_detail": "[공용08-08,11-10] 고사목=부실식재→기능/미관상 하자. 추가식재47,667,058원=하자보수 아닌 임의식재→비공제. 다만 책임제한 참작",
     "location_category": "공용부분", "location_sub": "조경", "warranty_year": "3년차", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 275946557, "judgment_amount": 34528154, "status": "75%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 735857484, "judgment_amount": 38220154, "status": "75%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 459910927, "judgment_amount": 32227114, "status": "75%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 367928741, "judgment_amount": 161187922, "status": "75%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "롯데건설(시공사, 조합해산→§9③ 직접책임)",
     "area_type": "채권양도190세대(95.95%)",
     "final_liability_amount": 602423065,
     "notes": "공용564M+전유238M=803M×75%=602M. 조합 2019.8.29 해산→시공사 직접책임. 민법 연5%→판결선고일(2024.12.10) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 266163344,
     "notes": "공동256M+단독10M=266M. 75%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 10, "has_appendix_table": True,
    "appendix_pages": "별지1~3(본문32페이지+별지10페이지)",
    "extraction_confidence": "high",
    "extraction_notes": "42페이지(텍스트 양호). 서울중앙지방법원 제18민사부. 재개발조합(해산)+롯데건설(시공사)+주택도시보증공사. 주요 판시: (1)75%책임제한, (2)조합해산→§9③→시공사 직접책임, (3)2,3년차 제척기간 포괄적 권리행사로 준수, (4)준공내역서 보충적 하자기준, (5)층이음균열 충전식(방수키 불문), (6)액체방수 시방서 벽6/바닥10mm, (7)타일 뒤채움100%, (8)조적 미장18mm"
  }
}
with open(os.path.join(BASE, "P102_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data102, f, ensure_ascii=False, indent=2)
print("P102 saved")

# P103
data103 = {
  "project": {
    "project_id": "P103", "case_no": "2022가합564900",
    "case_name": "하자보수금 등",
    "project_name": "가온마을10단지 아파트", "location": "세종특별자치시 가온로 9(다정동)",
    "total_units": 333, "total_buildings": 8, "use_approval_date": "2018-04-24",
    "lawsuit_date": "2022-12-15", "judgment_date": "2024-11-07",
    "court_name": "서울중앙지방법원", "court_division": "제28민사부"
  },
  "parties": [
    {"party_name": "가온마을10단지 아파트 입주자대표회의", "party_role": "원고",
     "representative": "안형기(대표자)", "law_firm": "법무법인 청맥(담당변호사 박영규)",
     "liability_ratio": None, "area_assignment_ratio": 0.977195},
    {"party_name": "주식회사 포스코건설", "party_role": "피고_공동시행/분양자/시공사",
     "representative": "한성희(대표이사)", "law_firm": "법무법인(유한) 신원(담당변호사 곽호성,권한별)",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "계룡건설산업 주식회사", "party_role": "피고_공동시행/분양자/시공사",
     "representative": "오태식,윤길호(대표이사)", "law_firm": "법무법인(유한) 신원(담당변호사 곽호성,권한별)",
     "liability_ratio": 0.70, "area_assignment_ratio": None},
    {"party_name": "금호건설 주식회사", "party_role": "피고_공동시행/분양자/시공사",
     "representative": "조완석(대표이사)", "law_firm": "법무법인(유한) 신원(담당변호사 곽호성,권한별)",
     "liability_ratio": 0.70, "area_assignment_ratio": None,
     "notes": "3사 공동시행+공동시공→분양자 겸 시공사→§9① 직접 하자담보책임(공동하여). 연대 아닌 공동"},
    {"party_name": "주택도시보증공사", "party_role": "피고_보증",
     "representative": "권형택(사장)", "law_firm": "법무법인(유한) 신원(담당변호사 곽호성,권한별)",
     "liability_ratio": 0.70, "area_assignment_ratio": None}
  ],
  "defect_items": [
    {"defect_id": "공동분양자_겸_시공사_§9①_직접책임", "work_type_major": "법리",
     "work_type_detail": "포스코건설+계룡건설산업+금호건설=공동시행/분양자 겸 시공사→§9① 분양자 직접 하자담보책임. '공동하여' 지급(부진정연대 아닌 공동)",
     "location_category": "법리", "location_sub": "분양자 직접책임", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "액체방수_4mm_기준(2015표준시방서)", "work_type_major": "방수",
     "work_type_detail": "[공용06-19,06-27,07-10,05-18,전유02-05,02-06,06-04] 사업승인일(2015.6.19)→2015표준시방서 적용. 두께규정 삭제BUT 4mm=부착강도 측정가능 최소표준→하자기준 적용. 시방서 '성능확보' 규정=두께 무시가 아님. 감정인 바닥10/벽6mm 중 4mm 기준으로 감액",
     "location_category": "공용/전유", "location_sub": "방수", "warranty_year": "변경시공", "judgment_result": "ACCEPTED(4mm기준 감액)"},
    {"defect_id": "타일뒤채움_80%_기준(시방서70%_배척)", "work_type_major": "건축/타일",
     "work_type_detail": "[전유5-7] 시방서 '60-80% 이상 채워지도록'=70%도 정상? BUT 대한건축학회 건축기술지침 '밀착 및 채움 80% 이상'→80%기준. 떠붙이기 공법→몰탈 빈틈없이→100% 아닌 80% 최소기준 적용",
     "location_category": "전유부분", "location_sub": "타일", "warranty_year": "변경시공", "judgment_result": "ACCEPTED(80%기준)"},
    {"defect_id": "조경_추가식재비_공제_인정", "work_type_major": "조경",
     "work_type_detail": "[공용9-15] 고사60M+규격불량4M+미식재22M=86M. 추가식재52,155,045원은 조경하자 보수목적→공제 인정(P102과 대비). 하자보수비=86M-52M=34,707,764원",
     "location_category": "공용부분", "location_sub": "조경", "warranty_year": "3년차", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "선보수비_하자제외", "work_type_major": "법리",
     "work_type_detail": "[공용14-01] 관리사무소 선보수 53,845,000원→감정인 참고금액만 산정(하자여부 미감정). 보수시점=담보책임기간 경과 후→하자 제외",
     "location_category": "공용부분", "location_sub": "선보수", "warranty_year": "2~5년차", "judgment_result": "REJECTED"},
    {"defect_id": "홈게이트웨이_세대망분리_하자제외", "work_type_major": "전기/통신",
     "work_type_detail": "[전유4-03] 사업승인(2015.6.19)당시 구 홈네트워크 기술기준=망분리 의무 없음. 2022.7.1 시행 개정규정→소급적용 불가. KC인증 홈게이트웨이 설치→하자 아님",
     "location_category": "전유부분", "location_sub": "통신", "warranty_year": "미시공", "judgment_result": "REJECTED"},
    {"defect_id": "에폭시_페인트_두께0.3mm_기준", "work_type_major": "건축/도장",
     "work_type_detail": "표준품셈 19-14 에폭시 페인트칠 도막두께 300μm(=0.3mm). 시방서/도면 미명시→BUT 적정효과 발휘 두께 필요. 다만 피고주장 저렴 재료비 적용→감액",
     "location_category": "공용부분", "location_sub": "도장", "warranty_year": "변경시공", "judgment_result": "ACCEPTED(감액)"},
    {"defect_id": "층이음균열_충전식_유지", "work_type_major": "건축/구조",
     "work_type_detail": "층간균열→건설감정실무(2016) 충전식. 발코니확장→외기유입+침습+누수+결로+단열저하+내진성능약화→0.3mm 미만도 충전식 적용",
     "location_category": "공용부분", "location_sub": "외벽균열", "warranty_year": "10년차", "judgment_result": "ACCEPTED"},
    {"defect_id": "준공내역서_보충적_하자판단기준", "work_type_major": "법리",
     "work_type_detail": "사용승인도면 미기재→준공내역서 보충(콘크리트면 견출, EPS/PD바닥 에폭시, 안전페인트, 액체방수 두께, 걸레받이 규격, 욕실천장 몰딩). 착공도면 기준 항목(공용2-1,2-2,2-4)→준공도면 기준→하자 제외",
     "location_category": "법리", "location_sub": "하자판단기준", "warranty_year": "전체", "judgment_result": "ACCEPTED"},
    {"defect_id": "PD_초벌미장_하자제외", "work_type_major": "건축/미장",
     "work_type_detail": "[공용03-10] 시방서 'PD등 육안 미노출부위 별도마감 불요'+도면 미장표기 끊김→일부 시공=균일성 문제≠하자. 하자 제외",
     "location_category": "공용부분", "location_sub": "미장", "warranty_year": "변경시공", "judgment_result": "REJECTED"},
    {"defect_id": "드레인배관_소제구_미시공_하자", "work_type_major": "설비/배관",
     "work_type_detail": "[전유2-3] DRF커넥터 설치→소제구 예외? BUT 하층세대 천정(높이40cm)+PD안쪽→해체 비현실적→예외 불인정→소제구 미시공 하자",
     "location_category": "전유부분", "location_sub": "배관", "warranty_year": "미시공", "judgment_result": "ACCEPTED"}
  ],
  "warranty_bonds": [
    {"bond_type": "하자보수보증(2년)", "issuer": "주택도시보증공사", "bond_amount": 379747651, "judgment_amount": 84143894, "status": "70%적용"},
    {"bond_type": "하자보수보증(3년)", "issuer": "주택도시보증공사", "bond_amount": 1012660398, "judgment_amount": 38709311, "status": "70%적용"},
    {"bond_type": "하자보수보증(5년)", "issuer": "주택도시보증공사", "bond_amount": 632912749, "judgment_amount": 36884110, "status": "70%적용"},
    {"bond_type": "하자보수보증(10년)", "issuer": "주택도시보증공사", "bond_amount": 506330198, "judgment_amount": 179831831, "status": "70%적용"}
  ],
  "liability_aggregation": [
    {"responsible_party": "포스코건설+계룡건설산업+금호건설(공동분양자/시공사, 공동하여)",
     "area_type": "채권양도326세대(97.7195%)",
     "final_liability_amount": 841853331,
     "notes": "1차657M+2차131M+3차52M=841M. 공용789M×양도비율+전유430M=1,229M×70%. 민법 연5%→판결선고일(2024.11.7) 후 연12%"},
    {"responsible_party": "주택도시보증공사(보증, 공동+단독)",
     "area_type": "사용검사 후 하자(2~10년)",
     "final_liability_amount": 339569146,
     "notes": "공동332M+단독7M=339M. 70%적용. 상법 연6%→판결선고일 후 연12%"}
  ],
  "metadata": {
    "total_defect_items_found": 11, "has_appendix_table": True,
    "appendix_pages": "별지1~3(본문38페이지+별지39페이지)",
    "extraction_confidence": "medium",
    "extraction_notes": "77페이지(OCR 품질 보통, 바코드 워터마크 다수). 서울중앙지방법원 제28민사부. 포스코+계룡+금호(공동분양자 겸 시공사)+주택도시보증공사. 주요 판시: (1)70%책임제한(5년6월 경과), (2)공동분양자/시공사→§9① 직접책임, (3)액체방수 4mm 기준(2015표준시방서→P102 시방서 10mm와 대비), (4)타일뒤채움 80%(시방서 60-80%→건축기술지침 80%), (5)조경 추가식재비 공제(P102 비공제와 대비), (6)선보수비/홈게이트웨이 하자제외, (7)준공내역서 보충적 기준, (8)층이음 충전식"
  }
}
with open(os.path.join(BASE, "P103_judgment.json"), "w", encoding="utf-8") as f:
    json.dump(data103, f, ensure_ascii=False, indent=2)
print("P103 saved")
