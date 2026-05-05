import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P037","case_no":"2018가합500138","case_name":"하자보수보증금 등","project_name":"이시아폴리스 더샵2차","location":"대구 동구 팔공로 274","total_units":750,"total_buildings":11,"use_approval_date":"2013-06-05","lawsuit_date":"2018-01-02","judgment_date":"2020-07-08","court_name":"서울중앙지방법원","court_division":"제19민사부"},
  "parties": [
    {"party_name":"이시아폴리스 더샵2차","party_role":"원고","representative":"조창석","law_firm":"법무법인 청맥","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.9001},
    {"party_name":"주식회사 이시아폴리스","party_role":"피고_발주자","representative":"신철수","law_firm":"법무법인(유한) 한결","construction_scope":None,"liability_ratio":0.75,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"이재광","law_firm":"법무법인(유한) 한결","construction_scope":None,"liability_ratio":0.75,"area_assignment_ratio":None},
    {"party_name":"주식회사 포스코건설","party_role":"피고_시공사","representative":"한성희","law_firm":"법무법인(유한) 한결","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("방화문 하자","창호","방화문 내화성능","공용부분","기타","계단실, 세대 현관, 대피공간","계단실 세대현관 및 대피공간에 설치된 방화문의 내화성능 결여","기타",["안전상"],None,"PARTIAL","문틀 자체에 독자적인 하자가 인정되지 않아 문짝만 교체하는 것으로 한정함","시공불량",[],True,0.75,"성능시험 결과 및 기존 문틀의 재사용 가능성을 고려하여 문짝만의 교체 비용으로 한정하여 인정함"),
    D("개별하자 1","기타","퇴직공제부금","공용부분","기타",None,"하자보수비용 산정 시 퇴직공제부금 포함 여부","기타",[],None,"ACCEPTED",None,"기타",[],False,None,"퇴직공제부금은 일반적으로 하자보수에 필요하면서 적정한 공사비용으로 보아 손해배상액에 포함됨"),
    D("공용 1-3, 2-3","철근콘크리트","외벽 층간균열","공용부분","외벽","각 동 외벽, 옥상, 옥탑 및 E/V 기계실","각 동 외벽 등에 발생한 층간균열","균열",["기능상","안전상","미관상"],None,"ACCEPTED",None,"시공불량",[],True,0.75,"표면처리 공법은 내부처리가 불가능하므로 충전식 균열보수방법을 적용하여 산정한 것이 타당함"),
    D("공용 13, 14","마감","결로 및 오염","공용부분","지하층","각 동 계단실, E/V홀, 지하주차장 부속실 등","계단실 및 E/V홀 지하층 결로 및 오염 발생","결로",["기능상","미관상"],None,"ACCEPTED",None,"시공불량",[],True,0.75,"환기 및 단열 기능이 불충분하게 설계·시공되어 하자가 발생한 것으로 보임"),
    D("공용 25","마감","바닥타일","공용부분","계단실","각 동 E/V홀 및 계단실","E/V홀 및 계단실 바닥타일 균열 파손 들뜸 오염 수평불량","균열",["기능상","미관상"],None,"ACCEPTED",None,"시공불량",[],True,0.75,"표준품셈과 물가정보지 단가를 기준으로 산정한 타일 재료비가 현저히 불합리하지 않음"),
    D("공용 131","도장","무늬코트 상도 미시공","공용부분","계단실","각 동 계단실 및 E/V홀","각 동 계단실 및 E/V홀 무늬코트 상도 미시공","미시공",["미관상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.75,"적절한 보수방법의 선택은 감정인의 재량에 속하며 저렴한 방법이 있다는 사정만으로 배척할 수 없음"),
    D("공용 105, 140","조경","수목 고사 및 수형 변경","공용부분","단지내","조경수목","단지 내 수목 고사 및 수형 변경 미식재 등","고사",["미관상"],None,"REJECTED_USER","하자보수완료종결합의서 작성 이후 유지관리상의 잘못으로 발생된 것으로 판단됨","자연노화",["사용자과실"],False,None,"시공사와 하자종결합의서를 작성한 이후 유지관리 과정에서 발생한 고사로 보아 시공사 책임 배제"),
    D("공용 147","설비","소화전함 배수구","공용부분","지하층","각 동 및 지하주차장 소화전함 내 바닥","소화전함 내 바닥 배수구 미시공","미시공",["안전상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.75,"입주민 안전과 직결된 사항이므로 법령 제정 이전 건축물이라도 안전상 하자로 인정함"),
    D("공용 184","잡공사","점검구 제작설치","공용부분","기타","EPS/TPS FSD","일부 동 EPS/TPS FSD 점검구 단면철판 변경시공","변경시공",["기능상"],"사용승인전","PARTIAL","양면철판과 단면철판의 실제 중량 차이만 감안하여 산정함","변경시공",[],True,0.75,"잡철물 제작설치비는 중량에 따라 계산되므로 중량 차이에 상응하는 비용만 인정함"),
    D("전유 14","마감","강마루 들뜸","전유부분","세대내부","세대 바닥","세대 바닥 강마루 들뜸 벌어짐 변색 파손","파손",["기능상","미관상"],None,"ACCEPTED",None,"시공불량",[],True,0.75,"감정인이 시중물가지 등을 참조하여 해당 아파트 현장에 합당한 단가를 적용함"),
    D("전유 42","설비","렌지후드","전유부분","세대내부","주방","세대 렌지후드 소음 발생 및 흡입력 부족","부실시공",["기능상"],None,"ACCEPTED",None,"시공불량",["자연노화","사용자과실"],True,0.75,"빌트인 기기로서 분양자 책임이 인정되나 내구기간 경과나 사용상 과실 경합을 고려함"),
    D("전유 67","도장","방청도장 미시공","전유부분","세대내부","전유 현관 및 대피공간","현관 및 대피공간 등 강제창호 문틀 방청도장 미시공","미시공",["기능상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.75,"가공면의 취약성 등을 고려할 때 부식 방지를 위해 방청페인트 마감이 필요함"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"대구경북경제자유구역청장","warranty_year":"1년차","bond_period_start":"2013-06-11","bond_period_end":"2014-06-10","bond_amount":381444900,"work_scope":"사용검사일로부터 1년"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"대구경북경제자유구역청장","warranty_year":"2년차","bond_period_start":"2013-06-11","bond_period_end":"2015-06-10","bond_amount":953612250,"work_scope":"사용검사일로부터 2년"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"대구경북경제자유구역청장","warranty_year":"3년차","bond_period_start":"2013-06-11","bond_period_end":"2016-06-10","bond_amount":762889800,"work_scope":"사용검사일로부터 3년"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"대구경북경제자유구역청장","warranty_year":"4년차","bond_period_start":"2013-06-11","bond_period_end":"2017-06-10","bond_amount":572167350,"work_scope":"사용검사일로부터 4년"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"대구경북경제자유구역청장","warranty_year":"5년차","bond_period_start":"2013-06-11","bond_period_end":"2018-06-10","bond_amount":572167350,"work_scope":"사용검사일로부터 5년"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"대구경북경제자유구역청장","warranty_year":"10년차","bond_period_start":"2013-06-11","bond_period_end":"2023-06-10","bond_amount":572167350,"work_scope":"사용검사일로부터 10년"}
  ],
  "liability_aggregation": [
    {"responsible_party":"주식회사 이시아폴리스","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":1501787343,"repair_cost_adjusted":1126261624,"joint_liability_amount":None,"final_liability_amount":1126261624},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":909090840,"repair_cost_adjusted":681818127,"joint_liability_amount":622126011,"final_liability_amount":681818127}
  ],
  "metadata": {"total_defect_items_found":12,"has_appendix_table":True,"appendix_pages":"31-38","extraction_confidence":"high","extraction_notes":"P037 교체: 기존 해솔마을7단지롯데캐슬(2020나2001071)→이시아폴리스더샵2차(2018가합500138). 피고 포스코건설 청구 각하로 liability에 미포함. 채권양도비율 90.01%, 책임제한 75%. project_id PXXX→P037 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P037_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P037 REPLACED: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
