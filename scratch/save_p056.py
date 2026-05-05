import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P056","case_no":"2019가합538680","case_name":"하자보수에 갈음하는 손해배상 청구의 소","project_name":"풍무푸르지오아파트","location":"김포시 유현로 200(풍무동)","total_units":2712,"total_buildings":23,"use_approval_date":"2016-06-24","lawsuit_date":"2019-06-11","judgment_date":"2023-09-06","court_name":"서울중앙지방법원","court_division":"제24민사부"},
  "parties": [
    {"party_name":"풍무푸르지오아파트 입주자대표회의","party_role":"원고","representative":"도태주","law_firm":"법무법인 산하","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.979007},
    {"party_name":"스카이랜드 주식회사","party_role":"피고_발주자","representative":"백승오","law_firm":"법무법인(유한) 지평","construction_scope":None,"liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"주식회사 대우건설","party_role":"피고_시공사","representative":"백정완","law_firm":"법무법인 이지","construction_scope":"공동수급체(53.72%)","liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"동부건설 주식회사","party_role":"피고_시공사","representative":"허상희","law_firm":"법무법인 이지","construction_scope":"공동수급체(46.28%)","liability_ratio":None,"area_assignment_ratio":None},
    {"party_name":"건설공제조합","party_role":"피고_보증기관","representative":"최영묵","law_firm":"법무법인 이지","construction_scope":None,"liability_ratio":0.8,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용 1-4 등","철근콘크리트","외벽 층간 균열","공용부분","외벽","층이음 부위","외벽 층간균열 발생","균열",["기능상","안전상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.8,"층간균열은 구조체 취약부로 폭 0.3mm 미만이라도 충전식 보수가 타당함"),
    D("추가 공용 3","마감","수지미장","공용부분","계단실","계단실 및 엘리베이터홀 벽체","수지미장 미시공","미시공",["미관상"],"사용승인전","REJECTED_DESIGN","준공도면의 기재가 준공내역서보다 우선하므로 준공도면상 면처리 시공은 정당함","도면불일치",[],False,None,"준공도면과 준공내역서 상치 시 준공도면이 하자 판정의 기준임"),
    D("공용 126","조경","수목 고사","공용부분","단지내",None,"단지 내 수목 고사 및 규격 부족","고사",["미관상"],"2년차","PARTIAL","시공사가 추가로 식재한 수목 비용 57,875,051원을 공제함","시공불량",["자연노화","사용자과실"],True,0.8,"추가 대체식재 비용은 하자보수 비용에서 공제함이 타당함"),
    D("전유 56","마감","욕실 벽체 타일","전유부분","세대내부","욕실","욕실 벽체 타일 뒤채움 부족","부실시공",["기능상","안전상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.8,"표준시방서의 시공기준을 우선하며 뒤채움 부족은 중대한 기능상 하자로 이어질 우려가 큼"),
    D("추가 전유 5","창호","도어체크","전유부분","세대내부","대피공간","대피방화문 도어체크 미시공","미시공",["안전상"],"사용승인전","REJECTED_DESIGN","준공도면상 미표기 및 대피공간 특성상 자동 폐쇄 장치 필수 부위 아님","도면불일치",[],False,None,"대피공간은 피난 목적지이므로 자동으로 닫히게 시공되지 않았더라도 안전상 지장 없음"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"주식회사 대우건설","warranty_year":"1년차","bond_period_start":"2016-06-28","bond_period_end":"2017-06-27","bond_amount":1031561783,"work_scope":"마감공사"},
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"주식회사 대우건설","warranty_year":"2년차","bond_period_start":"2016-06-28","bond_period_end":"2018-06-27","bond_amount":2578904457,"work_scope":"대지조성공사 등"},
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"주식회사 대우건설","warranty_year":"10년차","bond_period_start":"2016-06-28","bond_period_end":"2026-06-27","bond_amount":1547342674,"work_scope":"기둥, 내력벽"}
  ],
  "liability_aggregation": [
    {"responsible_party":"스카이랜드 주식회사, 주식회사 대우건설","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":6383915145,"repair_cost_adjusted":5107132113,"joint_liability_amount":5107132113,"final_liability_amount":5107132113},
    {"responsible_party":"건설공제조합","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":3819498763,"repair_cost_adjusted":3055599009,"joint_liability_amount":2996042023,"final_liability_amount":3055599009}
  ],
  "metadata": {"total_defect_items_found":5,"has_appendix_table":True,"appendix_pages":"40-61","extraction_confidence":"high","extraction_notes":"P056 신규: 풍무푸르지오(김포, 2712세대 대단지). PFV(스카이랜드), 대우건설+동부건설 공동수급. 동부건설 회생면책 각하. 대우건설 공동분양자 책임 인정. 건설공제조합 보증. 책임제한 80%. project_id P053→P056 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P056_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P056 saved: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
