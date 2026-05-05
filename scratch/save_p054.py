import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P054","case_no":"2019가합206029","case_name":"손해배상(기)","project_name":"상주 낙양 지엘리베라움 아파트","location":"상주시 경상대로 2910(낙양동)","total_units":277,"total_buildings":4,"use_approval_date":"2017-06-29","lawsuit_date":"2019-04-24","judgment_date":"2021-01-15","court_name":"대구지방법원","court_division":"제13민사부"},
  "parties": [
    {"party_name":"지엘리베라움 입주자대표회의","party_role":"원고","representative":"이정민","law_firm":"법무법인 해강","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.9968},
    {"party_name":"지엘건설개발 주식회사","party_role":"피고_발주자","representative":"안준환","law_firm":"법무법인 우리하나로","construction_scope":None,"liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"지엘건설 주식회사","party_role":"피고_시공사","representative":"안준환","law_firm":"법무법인 우리하나로","construction_scope":"신축공사 전체","liability_ratio":None,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"이재광","law_firm":"법무법인 우리하나로","construction_scope":None,"liability_ratio":0.8,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용 1-01-02","철근콘크리트","외벽 층간균열","공용부분","외벽","층간이음부","외벽 층간균열 발생","균열",["기능상","안전상"],"사용승인전","ACCEPTED",None,"시공불량",["자연노화"],True,0.8,"폭 0.3mm 미만이라도 내구성 및 안전을 위해 충전식 균열보수공법 적용이 타당함"),
    D("공용 11-41","방수","액체방수","공용부분","지하층","지하주차장 외벽","액체방수 두께 부족","부실시공",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.8,"통상적 수준의 방수성능 확보를 위해 일정 두께 시공이 필요하며 부족분에 대한 공사비 차액 인정함"),
    D("전유 10-08","마감","타일공사","전유부분","세대내부","욕실 벽체","욕실 벽타일 뒷채움 부족 (조사결과 54.43%)","부실시공",["기능상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.8,"타일 뒷면은 빈틈없이 충진되어야 하나 기준에 미달하여 하자로 인정함"),
    D("공용 11-23","잡공사","승강기 출입구 삼방틀","공용부분","복도","각 동 기준층 E/V 승강기 출입구","광폭 삼방틀 미시공 및 변경시공","변경시공",["미관상"],"사용승인전","ACCEPTED",None,"설계변경",[],True,0.8,"사용승인도면과 달리 지상 1층 외 나머지 층을 시멘트 몰탈 위 무늬코트로 시공함"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"지엘리베라움 입주자대표회의","warranty_year":"2년차","bond_period_start":"2017-06-29","bond_period_end":"2019-06-28","bond_amount":156730793,"work_scope":"사용검사 후 하자의 보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"지엘리베라움 입주자대표회의","warranty_year":"10년차","bond_period_start":"2017-06-29","bond_period_end":"2027-06-28","bond_amount":208974390,"work_scope":"사용검사 후 하자의 보수"}
  ],
  "liability_aggregation": [
    {"responsible_party":"지엘건설개발 주식회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":961905580,"repair_cost_adjusted":769524459,"joint_liability_amount":769524459,"final_liability_amount":769524459},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":330921957,"repair_cost_adjusted":264737564,"joint_liability_amount":263997759,"final_liability_amount":264737564}
  ],
  "metadata": {"total_defect_items_found":4,"has_appendix_table":True,"appendix_pages":"50-67","extraction_confidence":"high","extraction_notes":"P054 신규: 상주 지엘리베라움(첫 대구법원). 분양자(지엘건설개발) 자력 인정 → 시공사(지엘건설) 직접청구 기각. 타일 뒷채움 54.43%(DB최저, 하자인정). 채권양도비율 99.68%, 책임제한 80%. P053 보류(래미안해운대 데이터 혼입). project_id P052→P054 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P054_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P054 saved: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
