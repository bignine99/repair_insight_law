import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P050","case_no":"2019가합10978","case_name":"손해배상(기)","project_name":"이편한세상남양산2차아파트","location":"양산시 동면 금오13길 71 (석산리)","total_units":998,"total_buildings":17,"use_approval_date":"2013-05-29","lawsuit_date":"2019-02-20","judgment_date":"2021-09-15","court_name":"울산지방법원","court_division":"제12민사부"},
  "parties": [
    {"party_name":"이편한세상남양산2차아파트입주자대표회의","party_role":"원고","representative":"권혁준","law_firm":"법무법인 로앤케이","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.9919},
    {"party_name":"디엘이앤씨 주식회사","party_role":"피고_시공사","representative":"마창민","law_firm":"법무법인 김장리","construction_scope":"이 사건 아파트 신축공사 전체","liability_ratio":0.65,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"이재광","law_firm":"법무법인 김장리","construction_scope":None,"liability_ratio":0.65,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("전유1-3","창호","방화문 도어체크","전유부분","세대내부","대피소","세대 대피소 방화문 방화용 도어체크 미설치","미시공",["안전상"],"사용승인전","REJECTED_DESIGN","설계도서에 명시되지 않았고 당시 소방법령상 의무 설치 대상이 아님","도면불일치",[],False,None,"2018년 이전 사업승인 단지로 법적 의무가 없으며 설계도면 지시도 없음"),
    D("공용6-10","조경","수목 식재","공용부분","단지내",None,"조경수목 고사 및 규격불량","고사",["미관상"],"2년차","ACCEPTED",None,"시공불량",["자연노화","사용자과실"],True,0.65,"수목의 고사 원인을 시공상 하자와 환경적 요인으로 엄격히 구별하기 어려워 책임을 제한함"),
    D("전유1-5, 전유1-7","방수","액체방수","전유부분","세대내부","욕실 및 발코니","욕실 및 발코니 방수층 두께 부족 및 공정 상이시공","부실시공",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.65,"통상적인 방수성능 확보를 위해 일정 두께가 확보되어야 함을 근거로 하자로 인정함"),
    D("공용12-1-1","철근콘크리트","외벽 균열","공용부분","외벽","층 이음 부위","각 동 외벽 콘크리트 균열(층간균열 포함)","균열",["기능상","안전상"],"10년차","ACCEPTED",None,"시공불량",["자연노화"],True,0.65,"구조적 안전성 보완을 위해 균열 폭과 관계없이 충전식 보수공법 적용이 타당함"),
    D("전유1-9","마감","벽타일","전유부분","세대내부","욕실 벽체","세대 욕실 벽타일 뒷채움 부족(83.61%)","기타",["기능상"],"사용승인전","REJECTED_DESIGN","대한건축학회 기술지침상 80% 이상 충전 시 합격으로 간주","도면불일치",[],False,None,"떠붙이기 공법 특성상 완전 충진이 어렵고 기준치를 상회하므로 하자로 보지 않음"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"디엘이앤씨 주식회사","warranty_year":"1년차","bond_period_start":"2013-05-29","bond_period_end":"2014-05-28","bond_amount":958237000,"work_scope":"이 사건 아파트 하자보수의무 보증"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"디엘이앤씨 주식회사","warranty_year":"10년차","bond_period_start":"2013-05-29","bond_period_end":"2023-05-28","bond_amount":718677750,"work_scope":"이 사건 아파트 하자보수의무 보증"}
  ],
  "liability_aggregation": [
    {"responsible_party":"디엘이앤씨 주식회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":2212659830,"repair_cost_adjusted":1438228889,"joint_liability_amount":1438228889,"final_liability_amount":1438228889},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":907869510,"repair_cost_adjusted":590115182,"joint_liability_amount":590115182,"final_liability_amount":590115182}
  ],
  "metadata": {"total_defect_items_found":5,"has_appendix_table":True,"appendix_pages":"34-47","extraction_confidence":"high","extraction_notes":"P050 신규: 이편한세상남양산2차(첫 울산법원). 디엘이앤씨(대림) 직접 분양+시공. 후분양세대 1년차 하자 소멸합의 공제. 채권양도비율 99.19%, 책임제한 65%. project_id P046→P050 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P050_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P050 saved: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
