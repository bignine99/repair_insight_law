import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P051","case_no":"2019가합47236","case_name":"손해배상(기) 등","project_name":"A아파트 (이편한세상남양산2차)","location":"부산 사하구","total_units":234,"total_buildings":4,"use_approval_date":"2015-08-06","lawsuit_date":"2019-07-31","judgment_date":"2021-11-03","court_name":"부산지방법원","court_division":"제11민사부"},
  "parties": [
    {"party_name":"A아파트입주자대표회의","party_role":"원고","representative":"김선택","law_firm":None,"construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.8718},
    {"party_name":"주식회사 B","party_role":"피고_발주자","representative":None,"law_firm":"변호사 신익철","construction_scope":None,"liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":None,"law_firm":"변호사 신익철","construction_scope":None,"liability_ratio":0.8,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("[공용1-23], [공용2-15]","마감","지하주차장 벽체 모르타르 및 계단실 시멘트몰탈","공용부분","지하층","지하주차장 및 각동 계단실","허가도면과 달리 시공되었으나 준공도면(사용승인도면)에 따라 시공됨","변경시공",["기능상"],"사용승인전","REJECTED_DESIGN","준공도면을 기준으로 판단할 때 특별한 사정이 없는 한 하자로 볼 수 없음","도면불일치",[],False,None,"분양계약 당시 허가도면대로 시공하기로 약정했다는 증거가 부족함"),
    D("[공용2-1], [전유2-1]","마감","벽체타일 뒷채움","공용부분","기타","단지 내 각종 벽체 및 세대 욕실","벽체타일 뒷채움 부족","부실시공",["기능상"],"사용승인전","REJECTED_DESIGN","뒷채움 시공이 80% 미만으로 시공되었다고 보기 어렵고 현재까지 탈락 등 피해 없음","도면불일치",[],False,None,"떠붙이기 공법 특성상 완전 채움은 불가능하며 80% 기준을 미달했다고 볼 증거 없음"),
    D("[공용2-10]","마감","주차장 천정 마감재","공용부분","지하층","지하2층~지상1층 주차장 천정","천정 마감재 변경시공 (경량철골천정틀/SMC -> 뿜칠)","변경시공",["기능상","미관상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.8,"상세 지시도면인 재료마감표가 우선되어야 함에도 불구하고 뿜칠로 임의 변경 시공함"),
    D("[전유2-8]","마감","바닥마루 마감재","전유부분","세대내부","거실, 침실, 주방 바닥","바닥마루 마감재 변경시공 (온돌마루 -> 강마루)","변경시공",["미관상"],"사용승인전","ACCEPTED",None,"시공불량",[],True,0.8,"준공도면상 온돌용 원목 마루판으로 지시되어 있음에도 임의로 강마루 시공함"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"주식회사 B","warranty_year":"1년차","bond_period_start":"2015-08-06","bond_period_end":"2016-08-05","bond_amount":42024869,"work_scope":"공동주택 부분"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"주식회사 B","warranty_year":"2년차","bond_period_start":"2015-08-06","bond_period_end":"2017-08-05","bond_amount":105062172,"work_scope":"공동주택 부분"}
  ],
  "liability_aggregation": [
    {"responsible_party":"주식회사 B","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":919018153,"repair_cost_adjusted":735214522,"joint_liability_amount":174025203,"final_liability_amount":735214522},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":230936056,"repair_cost_adjusted":183032250,"joint_liability_amount":174025203,"final_liability_amount":183032250}
  ],
  "metadata": {"total_defect_items_found":4,"has_appendix_table":True,"appendix_pages":"20-23","extraction_confidence":"high","extraction_notes":"P051 신규: A아파트(부산 사하구, 익명화). 첫 부산지방법원. 변경시공(온돌→강마루, 천정 변경) 주요 쟁점. 234세대 소규모. 채권양도비율 87.18%, 책임제한 80%. project_id P050→P051 보정."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P051_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P051 saved: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
