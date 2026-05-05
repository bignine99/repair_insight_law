import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P053","case_no":"2019가합103637","case_name":"하자보수금 등 청구의 소","project_name":"래미안해운대 아파트","location":"부산 해운대구 좌동순환로 402(중동, 래미안 해운대)","total_units":745,"total_buildings":7,"use_approval_date":"2014-05-27","lawsuit_date":"2019-06-12","judgment_date":"2023-08-09","court_name":"부산지방법원 동부지원","court_division":"제2분사부"},
  "parties": [
    {"party_name":"래미안해운대 입주자대표회의","party_role":"원고","representative":"한병철","law_firm":"법무법인(유한) 영진","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.7813},
    {"party_name":"중동3구역 주택재개발정비사업조합","party_role":"피고_발주자","representative":"이용우","law_firm":"변호사 전용범","construction_scope":None,"liability_ratio":0.65,"area_assignment_ratio":None},
    {"party_name":"삼성물산 주식회사","party_role":"피고_시공사","representative":"이영호","law_firm":"법무법인 강한","construction_scope":"이 사건 아파트 신축공사 전체","liability_ratio":0.65,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"이재광","law_firm":"법무법인 강한","construction_scope":None,"liability_ratio":0.65,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용137","조경","방근시트","공용부분","단지내","조경토 하부","단지 내 조경토 하부 방근시트 미시공","미시공",["기능상"],"사용승인전","REJECTED_DESIGN","준공도면 및 시방서상 표기가 없고 사업계획승인 당시 의무 설치 규정이 아님","도면불일치",[],False,None,"준공도면에 지시가 없고 당시 조경기준상 방근시트를 의무화한 것으로 해석하기 어려움"),
    D("전유042","창호","방화문 도어클로저","전유부분","세대내부","대피공간","세대 대피공간 갑종 방화문 도어클로저 미시공","미시공",["기능상","안전상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.65,"방화문이 자동으로 닫히는 구조를 유지하지 못해 기능 및 안전상 지장을 초래함"),
    D("전유045","마감","욕실 벽체 타일","전유부분","세대내부","욕실","욕실 벽체 타일 뒤채움 부족","부실시공",["기능상"],"사용승인전","PARTIAL","실제 시공 비율 및 비시공 부위 면적 제외 적용","시공불량",[],True,0.65,"100% 충전 지시 대비 부족하며, 시공물량 차이에 따른 노무비 포함 산정이 타당하나 수량을 조정함"),
    D("공용099","기타","지하 PIT 바닥","공용부분","지하층","지하 PIT 바닥","지하 PIT 바닥 구배 불량 및 물고임","침하",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.65,"도면 표기가 없더라도 물고임 방지를 위한 경사 시공은 당연한 시공 의무임"),
    D("전유044","방수","욕실 방수","전유부분","세대내부","욕실","욕실 벽체 및 바닥 방수두께 부족시공","부실시공",["기능상"],"사용승인전","PARTIAL","준공도면상 방수 제외 구역(옹벽) 면적 제외 및 시공 공법 조정","시공불량",[],True,0.65,"일체화된 방수층 시공이 필요하나 준공도면상 옹벽 면적 등은 제외함이 타당함"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"삼성물산 주식회사","warranty_year":"1년차","bond_period_start":"2014-05-27","bond_period_end":"2015-05-26","bond_amount":408594390,"work_scope":"사용검사 후 하자의 보수보증"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"삼성물산 주식회사","warranty_year":"2년차","bond_period_start":"2014-05-27","bond_period_end":"2016-05-26","bond_amount":1021485990,"work_scope":"사용검사 후 하자의 보수보증"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"삼성물산 주식회사","warranty_year":"10년차","bond_period_start":"2014-05-27","bond_period_end":"2024-05-26","bond_amount":612891590,"work_scope":"사용검사 후 하자의 보수보증"}
  ],
  "liability_aggregation": [
    {"responsible_party":"중동3구역 주택재개발정비사업조합","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":1828868695,"repair_cost_adjusted":1188764652,"joint_liability_amount":1188764652,"final_liability_amount":1188764652},
    {"responsible_party":"삼성물산 주식회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":2330473162,"repair_cost_adjusted":1514807555,"joint_liability_amount":1188764652,"final_liability_amount":1188764652},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":876695262,"repair_cost_adjusted":569851920,"joint_liability_amount":450043835,"final_liability_amount":569851920}
  ],
  "metadata": {"total_defect_items_found":5,"has_appendix_table":True,"appendix_pages":"34-47","extraction_confidence":"high","extraction_notes":"P053: 래미안해운대(부산 동부지원). 삼성물산 시공, 재개발(중동3구역). 주위적 청구 배척→예비적(채권자대위) 인용. 책임제한 65%. 재정제 데이터(보증·책임 혼입 해소)."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P053_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P053 saved: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
