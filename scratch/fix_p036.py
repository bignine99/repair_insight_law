import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P036","case_no":"2018가합54247","case_name":"손해배상(기)등","project_name":"송도더샵하버뷰2 아파트","location":"인천 연수구 아트센터대로97번길 56","total_units":548,"total_buildings":8,"use_approval_date":"2012-04-23","lawsuit_date":"2018-04-20","judgment_date":"2020-02-11","court_name":"인천지방법원","court_division":"제16민사부"},
  "parties": [
    {"party_name":"송도더샵하버뷰2 입주자대표회의","party_role":"원고","representative":"김창호","law_firm":"법무법인 일신","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.8585},
    {"party_name":"송도국제도시개발 유한회사","party_role":"피고_발주자","representative":"신문식","law_firm":"법무법인 명문","construction_scope":None,"liability_ratio":0.65,"area_assignment_ratio":None},
    {"party_name":"주식회사 포스코건설","party_role":"피고_시공사","representative":"이영훈","law_firm":"법무법인 남산","construction_scope":None,"liability_ratio":0.65,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"이재광","law_firm":"법무법인 남산","construction_scope":None,"liability_ratio":0.65,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용후 94","조경","단지 내 수목고사, 미식재, 규격 불량","공용부분","단지내","조경구역","식재공사 하자발생기간 도과 후 새롭게 발생한 수목 고사","고사",["미관상"],"2년차","REJECTED_USER","원고와 피고 시공사 간의 조경 공사에 관한 하자보수종결합의 완료","미시공",["자연노화"],False,None,"합의 대상 보수공사 완료 이후 새롭게 발생한 하자로 시공사 책임 부정"),
    D("공용전 3","마감","무늬코트 상도","공용부분","계단실","E/V홀 및 계단실","E/V홀 및 계단실 무늬코트 상도 미시공 (롤러칠 공법 기준 산정 인정)","미시공",["미관상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.65,"롤러칠 공법으로 보수비를 산정한 감정인 판단 채택"),
    D("공용전 14","방수","보호몰탈","공용부분","옥상","옥상·옥외공간 및 지하주차장 상부 바닥","복합방수 위 보호몰탈 미시공 (표준시방서 기준 24mm 두께 필요성 인정)","미시공",["기능상","안전상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.65,"방수층 훼손 방지를 위해 적절한 두께의 보호몰탈 필요성 인정"),
    D("공용후 23","기타","단지 내 폐기물","공용부분","단지내","지하휀룸 및 창고","공사 폐기물 폐자재 미반출로 인한 보수비 발생","기타",["기능상","미관상"],None,"ACCEPTED",None,"시공불량",[],True,0.65,"작업완료확인서 교부 사실만으로 추가 발견 폐기물 보수청구 포기로 볼 수 없음"),
    D("공용후 69, 70, 74","마감","석재공사","공용부분","외벽","각 동 필로티, 주출입구, 부대 외부시설","필로티 주출입구 벽 바닥 부대시설 석재 오염 파손 백화 및 물먹음","파손",["기능상","미관상"],None,"ACCEPTED",None,"시공불량",[],True,0.65,"재료상 시공상 과실로 인한 통상적 품질 결여 인정"),
    D("공용후 128-2","철근콘크리트","벽체균열","공용부분","계단실","각 동 계단실 및 E/V홀","계단실 내벽 층간균열 발생 (충전식 균열보수 공법 적용의 타당성 인정)","균열",["기능상","안전상"],None,"ACCEPTED",None,"시공불량",[],True,0.65,"안전과 직결되는 하자로 내구성 및 안전성 확보를 위해 충전식 보수공법 필요 인정"),
    D("전유전 3","설비","배관 관통부 메꿈","전유부분","세대내부","욕실 천장","욕실 천장 내 배관 관통부 방화구획 메꿈 미시공","미시공",["기능상","안전상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.65,"화재 확대 및 소음 악취 통로 차단을 위한 내화충전재 시공 의무 위반"),
    D("공용전 56, 전유전 11","마감","경량철골 천정틀","공용부분","세대내부","부대시설 및 세대 천장","경량철골 천정틀 부재 중 마이너찬넬 미시공","미시공",["기능상","안전상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.65,"구조적 안전성 저하 우려로 인한 기능상 안전상 하자 인정"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보증보험증권","issuer":"주택도시보증공사","beneficiary":"인천광역시 경제자유구역청장","warranty_year":"1년차","bond_period_start":"2012-04-23","bond_period_end":"2013-04-22","bond_amount":610586028,"work_scope":"사용검사일로부터 1년 보증"},
    {"bond_type":"하자보증보험증권","issuer":"주택도시보증공사","beneficiary":"인천광역시 경제자유구역청장","warranty_year":"2년차","bond_period_start":"2012-04-23","bond_period_end":"2014-04-22","bond_amount":1526465070,"work_scope":"사용검사일로부터 2년 보증"},
    {"bond_type":"하자보증보험증권","issuer":"주택도시보증공사","beneficiary":"인천광역시 경제자유구역청장","warranty_year":"3년차","bond_period_start":"2012-04-23","bond_period_end":"2015-04-22","bond_amount":1221172056,"work_scope":"사용검사일로부터 3년 보증"},
    {"bond_type":"하자보증보험증권","issuer":"주택도시보증공사","beneficiary":"인천광역시 경제자유구역청장","warranty_year":"4년차","bond_period_start":"2012-04-23","bond_period_end":"2016-04-22","bond_amount":915879042,"work_scope":"사용검사일로부터 4년 보증"},
    {"bond_type":"하자보증보험증권","issuer":"주택도시보증공사","beneficiary":"인천광역시 경제자유구역청장","warranty_year":"5년차","bond_period_start":"2012-04-23","bond_period_end":"2017-04-22","bond_amount":915879042,"work_scope":"사용검사일로부터 5년 보증"},
    {"bond_type":"하자보증보험증권","issuer":"주택도시보증공사","beneficiary":"인천광역시 경제자유구역청장","warranty_year":"10년차","bond_period_start":"2012-04-23","bond_period_end":"2022-04-22","bond_amount":915879042,"work_scope":"사용검사일로부터 10년 보증"}
  ],
  "liability_aggregation": [
    {"responsible_party":"송도국제도시개발 유한회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":1365345430,"repair_cost_adjusted":887474529,"joint_liability_amount":None,"final_liability_amount":887474529},
    {"responsible_party":"주식회사 포스코건설","area_type":"공용부분(당초)","warranty_year":"10년차","repair_cost_subtotal":40824272,"repair_cost_adjusted":26535776,"joint_liability_amount":26535776,"final_liability_amount":26535776},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":369620946,"repair_cost_adjusted":369620946,"joint_liability_amount":26535776,"final_liability_amount":369620946}
  ],
  "metadata": {"total_defect_items_found":8,"has_appendix_table":True,"appendix_pages":"31-37","extraction_confidence":"high","extraction_notes":"P036 교체: 기존 엑스포힐스테이트1단지(2017가합580380)→송도더샵하버뷰2(2018가합54247). 기존 liability 데이터가 본 프로젝트의 것이었음이 확인됨. 채권양도비율 85.85%, 책임제한 65%."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P036_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P036 REPLACED: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
