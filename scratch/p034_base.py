import json,sys
sys.stdout.reconfigure(encoding='utf-8')
data = {
  "project": {"project_id":"P034","case_no":"2017가합576244","case_name":"하자보수에 갈음하는 손해배상등 청구의 소","project_name":"서초롯데캐슬프레지던트","location":"서울 서초구 서초중앙로24길 57(서초동)","total_units":280,"total_buildings":3,"use_approval_date":"2014-11-13","lawsuit_date":"2017-07-07","judgment_date":"2020-01-09","court_name":"서울중앙지방법원","court_division":"제28민사부"},
  "parties": [
    {"party_name":"서초롯데캐슬프레지던트 입주자대표회의","party_role":"원고","representative":"정연돈","law_firm":"법무법인 센트로","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.8475},
    {"party_name":"삼익건설아파트 재건축조합","party_role":"피고_발주자","representative":"남명일","law_firm":"변호사 함준표","construction_scope":"분양","liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"롯데건설 주식회사","party_role":"피고_시공사","representative":"하석주","law_firm":"법무법인 남산","construction_scope":"신축공사 시공","liability_ratio":0.8,"area_assignment_ratio":None},
    {"party_name":"주택도시보증공사","party_role":"피고_보증기관","representative":"김선덕","law_firm":"법무법인 남산","construction_scope":"사용검사 후 하자보수보증","liability_ratio":0.8,"area_assignment_ratio":None}
  ],
  "defect_items": [],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"서초롯데캐슬프레지던트 입주자대표회의","warranty_year":"1년차","bond_period_start":"2014-11-13","bond_period_end":"2015-11-12","bond_amount":514963956,"work_scope":"사용검사 후 1년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"서초롯데캐슬프레지던트 입주자대표회의","warranty_year":"2년차","bond_period_start":"2014-11-13","bond_period_end":"2016-11-12","bond_amount":514963956,"work_scope":"사용검사 후 2년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"서초롯데캐슬프레지던트 입주자대표회의","warranty_year":"3년차","bond_period_start":"2014-11-13","bond_period_end":"2017-11-12","bond_amount":772445934,"work_scope":"사용검사 후 3년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"서초롯데캐슬프레지던트 입주자대표회의","warranty_year":"5년차","bond_period_start":"2014-11-13","bond_period_end":"2019-11-12","bond_amount":386222967,"work_scope":"사용검사 후 5년차 하자"},
    {"bond_type":"하자보수보증서","issuer":"주택도시보증공사","beneficiary":"서초롯데캐슬프레지던트 입주자대표회의","warranty_year":"10년차","bond_period_start":"2014-11-13","bond_period_end":"2024-11-12","bond_amount":386222967,"work_scope":"사용검사 후 10년차 하자"}
  ],
  "liability_aggregation": [
    {"responsible_party":"삼익건설아파트 재건축조합","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":574010709,"repair_cost_adjusted":None,"joint_liability_amount":None,"final_liability_amount":None},
    {"responsible_party":"삼익건설아파트 재건축조합","area_type":"전유부분","warranty_year":None,"repair_cost_subtotal":62411156,"repair_cost_adjusted":None,"joint_liability_amount":None,"final_liability_amount":None},
    {"responsible_party":"삼익건설아파트 재건축조합","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":636421865,"repair_cost_adjusted":509137492,"joint_liability_amount":None,"final_liability_amount":509137492},
    {"responsible_party":"주택도시보증공사","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":489859115,"repair_cost_adjusted":489859115,"joint_liability_amount":417317629,"final_liability_amount":489859115}
  ],
  "metadata": {"total_defect_items_found":26,"has_appendix_table":True,"appendix_pages":"33-44","extraction_confidence":"high","extraction_notes":"총 채권양도세대 비율 84.75%, 책임제한 80%. 보증 수익자 롯데건설→입주자대표회의 보정. metadata 15→26 보정."}
}
json.dump(data, open(r'structured\P034_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print('Base saved.')
