import json,os,sys
sys.stdout.reconfigure(encoding='utf-8')
data = {
  "project": {"project_id":"P033","case_no":"2017가합575944","case_name":"손해배상(기)","project_name":"e편한세상광교","location":"수원시 영통구 센트럴타운로 76 (이의동)","total_units":1970,"total_buildings":22,"use_approval_date":"2012-12-06","lawsuit_date":"2017-07-07","judgment_date":"2021-02-10","court_name":"서울중앙지방법원","court_division":"제23민사부"},
  "parties": [
    {"party_name":"e편한세상광교입주자대표회의","party_role":"원고","representative":"봉성재","law_firm":"변호사 김남식, 추효정","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.9175},
    {"party_name":"광교럭키세븐 주식회사","party_role":"피고_발주자","representative":"이우재","law_firm":"법무법인 양헌","construction_scope":"분양","liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"대림산업 주식회사","party_role":"피고_시공사","representative":"김재율, 강영국","law_firm":"법무법인 양헌","construction_scope":"신축공사 시공","liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"김선덕","law_firm":"법무법인 양헌","construction_scope":"사용검사 후 하자보수보증","liability_ratio":0.8,"area_assignment_ratio":None}
  ],
  "defect_items": [],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"수원시장(이후 원고로 변경)","warranty_year":"1년차","bond_period_start":"2012-12-10","bond_period_end":"2013-12-09","bond_amount":1713655500,"work_scope":"사용검사 후 1년차 하자보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"수원시장(이후 원고로 변경)","warranty_year":"2년차","bond_period_start":"2012-12-10","bond_period_end":"2014-12-09","bond_amount":4284138750,"work_scope":"사용검사 후 2년차 하자보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"수원시장(이후 원고로 변경)","warranty_year":"3년차","bond_period_start":"2012-12-10","bond_period_end":"2015-12-09","bond_amount":3427311000,"work_scope":"사용검사 후 3년차 하자보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"수원시장(이후 원고로 변경)","warranty_year":"4년차","bond_period_start":"2012-12-10","bond_period_end":"2016-12-09","bond_amount":2570483250,"work_scope":"사용검사 후 4년차 하자보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"수원시장(이후 원고로 변경)","warranty_year":"5년차","bond_period_start":"2012-12-10","bond_period_end":"2017-12-09","bond_amount":2570483250,"work_scope":"사용검사 후 5년차 하자보수"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"수원시장(이후 원고로 변경)","warranty_year":"10년차","bond_period_start":"2012-12-10","bond_period_end":"2022-12-09","bond_amount":2570483250,"work_scope":"사용검사 후 10년차 하자보수"}
  ],
  "liability_aggregation": [
    {"responsible_party":"광교럭키세븐 주식회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":1416339689,"repair_cost_adjusted":None,"joint_liability_amount":None,"final_liability_amount":None},
    {"responsible_party":"광교럭키세븐 주식회사","area_type":"전유부분","warranty_year":None,"repair_cost_subtotal":1306302549,"repair_cost_adjusted":None,"joint_liability_amount":None,"final_liability_amount":None},
    {"responsible_party":"광교럭키세븐 주식회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":2722642238,"repair_cost_adjusted":2178113790,"joint_liability_amount":None,"final_liability_amount":2178113790},
    {"responsible_party":"대림산업 주식회사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":2722642238,"repair_cost_adjusted":2178113790,"joint_liability_amount":None,"final_liability_amount":2178113790},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":1262946595,"repair_cost_adjusted":1262946595,"joint_liability_amount":1164865677,"final_liability_amount":1262946595}
  ],
  "metadata": {"total_defect_items_found":23,"has_appendix_table":True,"appendix_pages":"33-54","extraction_confidence":"high","extraction_notes":"총 채권양도세대 비율 91.75%, 책임제한 80%. 1970세대 22동 역대 최대규모. metadata 13→23 보정."}
}
# Save base, defects added by p033_defects.py
json.dump(data, open(r'structured\P033_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'Base saved. Adding defects next...')
