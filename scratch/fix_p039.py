import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
D = lambda did,wm,wd,lc,ls,ld,desc,dt,sev,wy,jr,er,pc,sc,lla,lr,cn: {"defect_id":did,"work_type_major":wm,"work_type_detail":wd,"location_category":lc,"location_sub":ls,"location_detail":ld,"building_no":None,"defect_description":desc,"defect_type":dt,"defect_severity":sev,"warranty_year":wy,"judgment_result":jr,"exclusion_reason":er,"cause_profile":{"primary_cause":pc,"secondary_causes":sc,"liability_limit_applied":lla,"liability_ratio":lr,"cause_note":cn}}
data = {
  "project": {"project_id":"P039","case_no":"2018가합504482","case_name":"하자보수보증금 등 청구의 소","project_name":"꿈의숲SK뷰아파트","location":"서울 노원구 월계로42길 97","total_units":504,"total_buildings":6,"use_approval_date":"2016-01-27","lawsuit_date":"2018-01-22","judgment_date":"2020-07-08","court_name":"서울중앙지방법원","court_division":"제45민사부"},
  "parties": [
    {"party_name":"꿈의숲SK뷰아파트 입주자대표회의","party_role":"원고","representative":"이승규","law_firm":"법무법인 산하","construction_scope":None,"liability_ratio":None,"area_assignment_ratio":0.953},
    {"party_name":"월계3주택재건축정비사업조합","party_role":"피고_발주자","representative":"최경호","law_firm":"변호사 김재철 등","construction_scope":None,"liability_ratio":0.9,"area_assignment_ratio":None},
    {"party_name":"에스케이건설 주식회사","party_role":"피고_시공사","representative":"조기행, 안재현","law_firm":"법무법인 민주","construction_scope":"이 사건 아파트 신축공사 전체","liability_ratio":0.9,"area_assignment_ratio":None},
    {"party_name":"건설공제조합","party_role":"피고_보증기관","representative":"박승준","law_firm":"법무법인 민주","construction_scope":None,"liability_ratio":0.9,"area_assignment_ratio":None}
  ],
  "defect_items": [
    D("공용 3","마감","천정 뿜칠","공용부분","지하층","지하주차장 천정","천정 변색 및 오염 (석재 뿜칠이 아닌 퍼라이트 뿜칠 기준 적용)","기타",["미관상"],"2년차","PARTIAL","도면상 석재 뿜칠 특정 안 됨","시공불량",["자연노화"],True,0.9,"준공도면 등에 석재 뿜칠로 특정되지 않았고 통상 퍼라이트 뿜칠을 사용하는 점을 고려함"),
    D("공용 20","조경","조경식재","공용부분","단지내","조경구역","수목 일부 고사 및 활착 불량","고사",["미관상"],"2년차","ACCEPTED",None,"시공불량",[],True,0.9,"관리소장의 확인만으로 하자보수완료합의가 있었다고 볼 수 없으며 감정 시 하자가 잔존함"),
    D("공용 39, 46, 51, 68, 전유 28","도장","방청페인트","공용부분","기타","철재문(방화문, 점검구 등)","철재문 방청페인트 미시공","미시공",["기능상"],"사용승인전","REJECTED_DESIGN","상향시공(아연도금강판+분체도장) 적용","설계변경",[],False,None,"아연도금강판에 분체도장으로 시공된 것은 일반 방청페인트보다 상향시공된 것으로 판단함"),
    D("공용 40","잡공사","점자표지판","공용부분","단지내","각동출입구 RAMP 경사로 난간 굴절부","경사로 난간 점자표지판 일부 미시공","미시공",["기능상"],"사용승인전","ACCEPTED",None,"도면불일치",[],True,0.9,"준공도면에 없더라도 관련 법령(장애인등편의법)에 따른 필수 설치 항목임"),
    D("공용 44, 57","도장","덕트 도장","공용부분","지하층","지하층 세대창고 및 주차장 환기설비 덕트","급배기덕트 도장 미시공","미시공",["미관상"],"사용승인전","REJECTED_DESIGN","설계도서 미기재 및 비중대한 사항","도면불일치",[],False,None,"준공도면 및 특별시방서에 기재되지 않았고 중대한 기능·성능·안전상 기준에 해당하지 않음"),
    D("전유 29","잡공사","완강기 디딤판","전유부분","발코니","세대 대피공간 완강기 설치부","완강기용 디딤판 미시공","미시공",["안전상"],"사용승인전","ACCEPTED",None,"미시공",[],True,0.9,"기존 완강기 케이스는 인증된 디딤판으로 볼 수 없으며 파손 우려가 있음"),
  ],
  "warranty_bonds": [
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"에스케이건설 주식회사","warranty_year":"1년차","bond_period_start":"2016-01-28","bond_period_end":"2017-01-27","bond_amount":290446287,"work_scope":"이 사건 공사에 관한 하자보수의무"},
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"에스케이건설 주식회사","warranty_year":"2년차","bond_period_start":"2016-01-28","bond_period_end":"2018-01-27","bond_amount":726115717,"work_scope":"이 사건 공사에 관한 하자보수의무"},
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"에스케이건설 주식회사","warranty_year":"3년차","bond_period_start":"2016-01-28","bond_period_end":"2019-01-27","bond_amount":580892574,"work_scope":"이 사건 공사에 관한 하자보수의무"},
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"에스케이건설 주식회사","warranty_year":"4년차","bond_period_start":"2016-01-28","bond_period_end":"2020-01-27","bond_amount":435669431,"work_scope":"이 사건 공사에 관한 하자보수의무"},
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"에스케이건설 주식회사","warranty_year":"5년차","bond_period_start":"2016-01-28","bond_period_end":"2021-01-27","bond_amount":435669431,"work_scope":"이 사건 공사에 관한 하자보수의무"},
    {"bond_type":"하자보수보증서","issuer":"건설공제조합","beneficiary":"에스케이건설 주식회사","warranty_year":"10년차","bond_period_start":"2016-01-28","bond_period_end":"2026-01-27","bond_amount":435669431,"work_scope":"이 사건 공사에 관한 하자보수의무"}
  ],
  "liability_aggregation": [
    {"responsible_party":"월계3주택재건축정비사업조합","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":676300264,"repair_cost_adjusted":608670237,"joint_liability_amount":470617634,"final_liability_amount":608670237},
    {"responsible_party":"건설공제조합","area_type":"공용부분(당초)","warranty_year":None,"repair_cost_subtotal":549516392,"repair_cost_adjusted":494564752,"joint_liability_amount":470617634,"final_liability_amount":494564752}
  ],
  "metadata": {"total_defect_items_found":6,"has_appendix_table":True,"appendix_pages":"28-60","extraction_confidence":"high","extraction_notes":"P039 교체: 기존 별내푸르지오(2018가합583853)→꿈의숲SK뷰(2018가합504482). 재건축정비사업 특수구조. SK건설 상계 항변 인용 기각. 채권양도비율 95.3%, 책임제한 90%."}
}
os.makedirs('structured',exist_ok=True)
json.dump(data, open(r'structured\P039_judgment.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'P039 REPLACED: {data["project"]["project_name"]} ({data["project"]["case_no"]})')
print(f'  {len(data["defect_items"])} defects, {len(data["parties"])} parties, {len(data["warranty_bonds"])} bonds, {len(data["liability_aggregation"])} liability')
