import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P038","case_no":"2018가합501520","case_name":"손해배상(기)","project_name":"캐슬앤칸타빌 아파트","location":"파주시 한빛로 70","total_units":2190,"total_buildings":22,"use_approval_date":"2012-07-30","lawsuit_date":"2018-01-09","judgment_date":"2021-07-14","court_name":"서울중앙지방법원","court_division":"제19민사부"},
  "parties": [
    {"party_name":"캐슬앤칸타빌아파트 입주자대표회의","party_role":"원고","representative":"김영국","law_firm":"법무법인(유한) 영진","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.9836},
    {"party_name":"주식회사 코람코자산신탁","party_role":"피고_발주자","representative":"정용선, 김종수","law_firm":"법무법인 가람","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":None},
    {"party_name":"롯데건설 주식회사","party_role":"피고_시공사","representative":"하석주","law_firm":"법무법인 남산","construction_scope":"일부 공구","liability_ratio":0.65,"area_assignment_ratio":None},
    {"party_name":"주식회사 대원","party_role":"피고_시공사","representative":"전응식","law_firm":"법무법인 남산","construction_scope":"일부 공구","liability_ratio":0.65,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"김선덕","law_firm":"법무법인 남산","construction_scope":None,"liability_ratio":0.65,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용 2, 94, 95","방수","복합방수","공용부분","지붕","옥상, 옥탑, 지하주차장 상부","옥상 옥탑 바닥 및 단지내 조경 등 복합방수 두께 부족시공","미시공",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.65,"구체적 지시가 없더라도 방수층 압착 개연성 등을 고려해 하자로 인정함"),
    D("공용 10, 46, 78","도장","에폭시 페인트/라이닝","공용부분","지하층","EV기계실, 지하주차장, 발전기실 등 바닥","바닥 에폭시 페인트 및 라이닝 두께 부족시공","미시공",["기능상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.65,"두께가 일응의 기준에 현저히 미달하여 하자로 판정"),
    D("공용 16, 42","창호","도어클로져","공용부분","기타","EV기계실, 계단실 옥상 출입문","출입문 도어클로져/도어체크 미시공","미시공",["기능상"],"사용승인전","REJECTED_DESIGN","사용승인도면 공용부 공통창호일람표에 도어클로져 시공 지시가 없음","도면불일치",[],False,None,"도면에 명시적인 시공 지시가 확인되지 않아 하자가 아님"),
    D("공용 19, 전유 17","마감","수지미장","공용부분","기타","계단실, 발코니 콘크리트 벽체","수지미장 두께 부족시공","미시공",["기능상","미관상"],"사용승인전","REJECTED_DESIGN","사용승인도면 등에 두께 지시가 없고 최소기준은 충족함","도면불일치",[],False,None,"도면에 두께 지시가 없으며 건축기술지침상 최소두께기준을 충족하였으므로 하자로 볼 수 없음"),
    D("공용 48","마감","무기질계 뿜칠","공용부분","지하층","지하주차장 및 각실 천장","천장 무기질계 뿜칠 두께 부족시공","미시공",["기능상"],"사용승인전","REJECTED_DESIGN","단열모르터 기준을 무기질계 뿜칠에 동일하게 적용할 수 없음","도면불일치",[],False,None,"감정인이 단열모르터와 뿜칠을 동일하게 볼 수 없다고 의견을 수정하여 제외됨"),
    D("공용 164, 222, 224, 공용 177 등","기타","결로 및 곰팡이 오염","공용부분","지하층","지하주차장, 계단실 등","벽체 결로 및 곰팡이 오염 바닥 포장면 백화 오염","결로",["기능상","미관상"],"1년차","ACCEPTED",None,"시공불량",["사용자과실"],True,0.65,"비단열 공간이라도 결로 예상 구역에 단열재 시공을 하지 않은 것은 하자임"),
    D("공용 289","조경","수목 식재","공용부분","단지내","조경수","단지 내 조경수 고사","고사",["미관상"],"2년차","REJECTED_USER","하자담보책임기간 도과 후 유지관리 부주의로 발생","자연노화",["사용자과실"],False,None,"이전에 고사목 보수 확인서를 받았으며 이후 현장조사 시점까지 기간이 상당하여 담보책임 내 발생으로 보기 어려움"),
    D("공용 344","철근콘크리트","층간 균열","공용부분","외벽","옥상, 옥탑, 외벽 벽체","외벽 벽체 층간 균열 발생","균열",["기능상","안전상","미관상"],"4년차","ACCEPTED",None,"시공불량",[],True,0.65,"빗물 유입으로 인한 내구성 저하 우려가 있으므로 충전식 균열 보수 공법 적용이 타당함"),
    D("전유 40","마감","주방 가구","전유부분","세대내부","주방","주방 가구장 손잡이 들뜸 및 탈락","파손",["기능상","미관상"],"1년차","REJECTED_USER","사용자가 임의로 부착한 손잡이 탈락","자재불량",["사용자과실"],False,None,"싱크대는 원래 손잡이가 없었고 사용자가 직접 부착한 것이 확인되어 하자로 볼 수 없음"),
    D("방화문 전체","창호","방화문","공용부분","계단실","계단실, 세대현관, 대피공간","계단실 세대현관 대피공간 방화문 내화성능 불량","부실시공",["안전상"],"10년차","ACCEPTED",None,"시공불량",[],True,0.65,"양쪽 면 모두 내화성능을 충족하지 못하였으며 시공 결함으로 인한 하자가 인정됨"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"원고","warranty_year":"1년차","bond_period_start":"2012-07-30","bond_period_end":"2013-07-29","bond_amount":1400901990,"work_scope":"사용검사 후 1년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"원고","warranty_year":"2년차","bond_period_start":"2012-07-30","bond_period_end":"2014-07-29","bond_amount":3502254976,"work_scope":"사용검사 후 2년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"원고","warranty_year":"3년차","bond_period_start":"2012-07-30","bond_period_end":"2015-07-29","bond_amount":2801803986,"work_scope":"사용검사 후 3년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"원고","warranty_year":"4년차","bond_period_start":"2012-07-30","bond_period_end":"2016-07-29","bond_amount":2101352986,"work_scope":"사용검사 후 4년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"원고","warranty_year":"5년차","bond_period_start":"2012-07-30","bond_period_end":"2017-07-29","bond_amount":2101352986,"work_scope":"사용검사 후 5년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"원고","warranty_year":"10년차","bond_period_start":"2012-07-30","bond_period_end":"2022-07-29","bond_amount":2101352986,"work_scope":"사용검사 후 10년차 하자"}
  ],
  "liability_aggregation": [
    {"responsible_party":"롯데건설 주식회사, 주식회사 대원","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":11008375426,"repair_cost_adjusted":7155444026,"joint_liability_amount":7155444026,"final_liability_amount":7155444026},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":3478705820,"repair_cost_adjusted":2261158780,"joint_liability_amount":2227263335,"final_liability_amount":2261158780}
  ],
  "metadata": {"total_defect_items_found":10,"has_appendix_table":True,"appendix_pages":"38-537","extraction_confidence":"high","extraction_notes":"P038 정정: 핵심 쟁점 하자 10개 선별, 시공사(롯데건설+대원) 공동책임 통합, 코람코자산신탁 예비적 청구 기각 반영. 채권양도비율 98.36%, 책임제한 65%. project_id PXXX→P038 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P038_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P038 UPDATED: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
