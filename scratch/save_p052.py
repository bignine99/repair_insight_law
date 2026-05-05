import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P052","case_no":"2019가합52228","case_name":"손해배상(기)","project_name":"창원더샵센트럴파크아파트","location":"창원시 성산구 원이대로863번길 19 (가음동)","total_units":1458,"total_buildings":30,"use_approval_date":"2017-04-26","lawsuit_date":"2019-04-24","judgment_date":"2022-02-10","court_name":"창원지방법원","court_division":"제4민사부"},
  "parties": [
    {"party_name":"창원더샵센트럴파크아파트 입주자대표회의","party_role":"원고","representative":"진민호","law_firm":"법무법인 로앤케이","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.980077},
    {"party_name":"주식회사 포스코건설","party_role":"피고_시공사","representative":"한성희","law_firm":"법무법인(유한) 율촌","construction_scope":"이 사건 아파트 신축공사 전체 수급","liability_ratio":0.85,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"이재광","law_firm":"법무법인(유한) 율촌","construction_scope":None,"liability_ratio":0.85,"area_assignment_ratio":None},
    {"party_name":"가음주공아파트주택재건축정비사업조합","party_role":"피고_발주자","representative":None,"law_firm":None,"construction_scope":None,"liability_ratio":0.85,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용 157-2-1","철근콘크리트","외벽 균열","공용부분","외벽","층 이음 부위","외벽 층간균열 발생","균열",["기능상","안전상","미관상"],"사용승인전","ACCEPTED",None,"시공불량",["자연노화"],True,0.85,"구조적 안전성 보완을 위해 균열 폭과 관계없이 충전식 균열보수공법 적용이 타당함"),
    D("전유미변경 7-3","마감","시멘트몰탈","전유부분","세대내부","욕실 벽체","욕실 벽체 시멘트몰탈(보호몰탈) 미시공 및 두께 부족","부실시공",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.85,"실내외재료마감표에 지시된 보호몰탈이 미시공되었으며 표준시방서 기준인 7mm 적용이 적절함"),
    D("공용하자 86-1, 86-3","조경","조경수 식재","공용부분","단지내","단지 내 조경구역","조경수목 고사 및 미식재","고사",["미관상"],"2년차","PARTIAL","피고가 도면보다 추가로 식재한 수목 비용(26,785,435원) 공제","시공불량",["환경요인"],True,0.85,"고사 원인을 시공상 하자와 환경적 요인으로 명확히 구별하기 어려워 책임을 제한함"),
    D("추가공용 12","기타","장애인용 거울","공용부분","계단실","엘리베이터 내부","엘리베이터 내 장애인용 거울 미설치","미시공",["기타"],"사용승인전","REJECTED_DESIGN","사업승인 당시 규정상 엘리베이터 면적이 기준치 이상인 경우 설치 의무 없음","도면불일치",[],False,None,"개정 전 시행규칙이 적용되며 해당 엘리베이터는 유효바닥면적 기준을 충족함"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"창원시장","warranty_year":"2년차","bond_period_start":"2017-04-26","bond_period_end":"2019-04-25","bond_amount":1560413700,"work_scope":"사용검사 후 하자의 보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"창원시장","warranty_year":"10년차","bond_period_start":"2017-04-26","bond_period_end":"2027-04-25","bond_amount":2080551596,"work_scope":"사용검사 후 하자의 보수"}
  ],
  "liability_aggregation": [
    {"responsible_party":"주식회사 포스코건설","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":3488003089,"repair_cost_adjusted":2964802625,"joint_liability_amount":1587094757,"final_liability_amount":2964802625},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":1901772204,"repair_cost_adjusted":1616506372,"joint_liability_amount":1587094757,"final_liability_amount":1616506372}
  ],
  "metadata": {"total_defect_items_found":4,"has_appendix_table":True,"appendix_pages":"39-101","extraction_confidence":"high","extraction_notes":"P052 신규: 창원더샵센트럴파크(첫 창원법원). 재건축(가음주공), 포스코건설 시공. 주위적 청구(직접책임) 배척 → 예비적 청구(채권자대위) 인용. 별지 63p(DB최다). 채권양도비율 98.01%, 책임제한 85%. project_id P051→P052 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P052_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P052 saved: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
