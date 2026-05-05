import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P055","case_no":"2019가합530495","case_name":"손해배상(기)","project_name":"롯데캐슬알바트로스아파트","location":"화성시 동탄순환대로21길 53(청계동)","total_units":1416,"total_buildings":16,"use_approval_date":"2015-07-03","lawsuit_date":"2019-05-10","judgment_date":"2022-02-16","court_name":"서울중앙지방법원","court_division":"제24민사부"},
  "parties": [
    {"party_name":"롯데캐슬알바트로스아파트 입주자대표회의","party_role":"원고","representative":"김연재","law_firm":"법무법인 해강","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.9467},
    {"party_name":"주식회사 라데빵스","party_role":"피고_발주자","representative":"전기봉","law_firm":"법무법인 민주","construction_scope":None,"liability_ratio":0.75,"area_assignment_ratio":None},
    {"party_name":"롯데건설 주식회사","party_role":"피고_시공사","representative":"하석주","law_firm":"법무법인 남산","construction_scope":"이 사건 아파트 신축공사 전체","liability_ratio":0.75,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"이재광","law_firm":"법무법인 남산","construction_scope":None,"liability_ratio":0.75,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용 124","조경","방근시트","공용부분","단지내","인공지반","인공지반 방근시트 누락","미시공",["기능상"],"사용승인전","REJECTED_DESIGN","설계도면상 시공지시가 없고, 당시 규정상 의무사항이 아니며 방수층이 방근기능을 일부 수행함","도면불일치",["환경요인"],False,None,"설계도서에 명시되지 않았고 식물 뿌리 침투 등 구체적 피해가 확인되지 않음"),
    D("공용 129, 전유 42","마감","바닥 타일","공용부분","기타","E/V홀, 발코니 등","바닥 타일 부착강도 부족","부실시공",["기능상","안전상"],"사용승인전","REJECTED_DESIGN","감정인의 표본 수량이 지나치게 적고 감정 방법이 불합리함","시공불량",[],False,None,"표본 조사의 정확성을 기하기 위한 기준에 미달하고 실제 들뜸 등 하자가 발견되지 않음"),
    D("공용 1-11","철근콘크리트","외벽 균열","공용부분","외벽","층이음부","외벽 층이음부 건식균열 (0.3mm 미만)","균열",["기능상","안전상"],"사용승인전","ACCEPTED",None,"시공불량",["자연노화"],True,0.75,"미세균열이라도 장기간 방치 시 내구성 저하 우려가 있어 충전식 보수방법이 타당함"),
    D("공용 105","방수","시멘트 몰탈","공용부분","지하층","지하 PIT 벽체","지하 PIT 벽체 방수 위 시멘트 몰탈 누락 및 두께 부족","부실시공",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.75,"현장시방서의 명확한 두께 지시를 위반하였으므로 하자로 인정함"),
    D("전유 37","마감","타일 공사","전유부분","세대내부","욕실 벽체","욕실 벽체 타일 뒤채움 부족","부실시공",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.75,"표준시방서상 빈틈없이 충진해야 하며 뒤채움 부족은 파손의 내재적 원인이 됨"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"화성시장","warranty_year":"1년차","bond_period_start":"2015-07-15","bond_period_end":"2016-07-14","bond_amount":913478166,"work_scope":"사용검사 후 하자의 보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"화성시장","warranty_year":"10년차","bond_period_start":"2015-07-15","bond_period_end":"2025-07-14","bond_amount":1370217246,"work_scope":"사용검사 후 하자의 보수"}
  ],
  "liability_aggregation": [
    {"responsible_party":"주식회사 라데빵스","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":2224854999,"repair_cost_adjusted":1668641248,"joint_liability_amount":None,"final_liability_amount":1668641248},
    {"responsible_party":"롯데건설 주식회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":2022595452,"repair_cost_adjusted":1516946589,"joint_liability_amount":1516946589,"final_liability_amount":1516946589},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":1439300775,"repair_cost_adjusted":1079475579,"joint_liability_amount":1022939654,"final_liability_amount":1079475579}
  ],
  "metadata": {"total_defect_items_found":5,"has_appendix_table":True,"appendix_pages":"95-113","extraction_confidence":"high","extraction_notes":"P055 신규: 롯데캐슬알바트로스(화성 동탄). PFV(라데빵스), 롯데건설 시공. 코리아신탁 면책적승계 기각. 롯데건설 부가세10% 공제 인용. 책임제한 75%. project_id P047→P055 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P055_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P055 saved: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
