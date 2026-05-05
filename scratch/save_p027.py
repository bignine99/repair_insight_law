import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

p027 = {
  "project": {
    "project_id": "P027",
    "case_no": "2017가합527518",
    "case_name": "손해배상(기)",
    "project_name": "서재자이아파트",
    "location": "평택시 서재로 36(동삭동)",
    "total_units": 802,
    "total_buildings": 8,
    "use_approval_date": "2014-05-22",
    "lawsuit_date": "2017-04-19",
    "judgment_date": "2022-02-16",
    "court_name": "서울중앙지방법원",
    "court_division": "제24민사부"
  },
  "parties": [
    {
      "party_name": "서재자이아파트 입주자대표회의",
      "party_role": "원고",
      "representative": "문흥룡",
      "law_firm": "법무법인 황해",
      "construction_scope": None,
      "liability_ratio": None,
      "area_assignment_ratio": 0.983474
    },
    {
      "party_name": "평택도시공사",
      "party_role": "피고_사업주체",
      "representative": "이연흥",
      "law_firm": "법무법인(유한) 정률",
      "construction_scope": "사업주체(분양자)",
      "liability_ratio": 0.75,
      "area_assignment_ratio": None
    },
    {
      "party_name": "지에스건설 주식회사",
      "party_role": "피고_시공사(각하)",
      "representative": "임병용",
      "law_firm": "법무법인(유한) 충정",
      "construction_scope": "시공사(채권자대위→무자력 미증명→소각하)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "신세계건설 주식회사",
      "party_role": "피고_시공사(각하)",
      "representative": "윤명규",
      "law_firm": "법무법인(유한) 충정",
      "construction_scope": "시공사(소각하)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "코오롱글로벌 주식회사",
      "party_role": "피고_시공사(각하)",
      "representative": "윤창운",
      "law_firm": "법무법인(유한) 충정",
      "construction_scope": "시공사(소각하)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "씨앤씨종합건설 주식회사",
      "party_role": "피고_시공사(각하)",
      "representative": "손성연",
      "law_firm": "법무법인(유한) 충정",
      "construction_scope": "시공사(소각하)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    },
    {
      "party_name": "이엠종합건설 주식회사",
      "party_role": "피고_시공사(각하)",
      "representative": "황근순",
      "law_firm": "법무법인(유한) 충정",
      "construction_scope": "시공사(소각하)",
      "liability_ratio": None,
      "area_assignment_ratio": None
    }
  ],
  "defect_items": [
    {
      "defect_id": "방화문내화성능미달",
      "work_type_major": "소방",
      "work_type_detail": "[공용11.30/전유10.10] 방화문 비KS제품→내화시험 6세트 중 5세트 부적합(비차열 1시간 미달). 문짝만 교체(문틀 하자 미증명). 재시공업체 협의단가 적용",
      "location_category": "공용+전유",
      "location_sub": "현관/대피공간/계단실",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "KS F 2268-1 내화시험·KS F 2846 차연시험 실시→5/6세트 부적합. 방화성능은 존속기간 전체 유지 필요. 한면이라도 미달시 전체 하자",
        "secondary_causes": ["문틀 하자 미증명→문짝만 교체"],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "층이음균열충전식",
      "work_type_major": "철근콘크리트",
      "work_type_detail": "[공용1.01.03] 외벽 층이음균열 0.3mm 미만 포함 충전식 공법. 건설감정실무2016 기준 적용. 표면처리→재발위험",
      "location_category": "공용부분",
      "location_sub": "각동 외벽",
      "defect_type": "균열",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "층간균열 부분적 발생→필연적 아님. 이물질 청소·진동다짐으로 예방 가능. 충전식이 표면처리보다 적정",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "비단열공간결로",
      "work_type_major": "단열",
      "work_type_detail": "[공용2.1/2.2.1~3/전유2.1.1~2] 비단열 공간 결로·곰팡이 → 설계도서 단열지시 없어도 시공사는 결로방지 조치의무. 입주자 관리잘못 기여→책임제한에 고려",
      "location_category": "공용+전유",
      "location_sub": "계단실/EV홀/발코니",
      "defect_type": "부실시공",
      "warranty_year": "10년차",
      "judgment_result": "ACCEPTED",
      "cause_profile": {
        "primary_cause": "비단열 공간이라도 결로방지 의무 있음. 현장조사상 결로 정도 경미하지 않음. 관리잘못 가능성→책임제한에서 고려",
        "secondary_causes": [],
        "liability_limit_applied": True,
        "liability_ratio": 0.75
      }
    },
    {
      "defect_id": "도막방수특기시방서2mm",
      "work_type_major": "방수",
      "work_type_detail": "[공용10.14/11.1/11.2/추가1.38] 도막방수 두께 부족 → 감정인은 일반 3mm 기준 적용했으나 특기시방서(ConGel) 2mm→특기시방서 기준 부족분 미입증→하자 제외",
      "location_category": "공용부분",
      "location_sub": "지붕/옥상",
      "defect_type": "부실시공",
      "warranty_year": "변경시공",
      "judgment_result": "EXCLUDED",
      "cause_profile": {
        "primary_cause": "감정인은 일반 3mm 기준 적용했으나 특기시방서상 2mm. 법원: 특기시방서 기준 부족분 추가 입증 없음→하자 제외",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    },
    {
      "defect_id": "시공사소각하_무자력미증명",
      "work_type_major": "기타",
      "work_type_detail": "시공사 5개사(GS건설·신세계건설·코오롱글로벌·씨앤씨·이엠) 대위소송→사업주체(평택도시공사) 무자력 미증명→보전필요성 없음→소 각하",
      "location_category": "해당없음",
      "location_sub": "해당없음",
      "defect_type": "해당없음",
      "warranty_year": "해당없음",
      "judgment_result": "DISMISSED",
      "cause_profile": {
        "primary_cause": "민법§404①: 채권자대위권 행사에는 채무자 무자력 증명 필요. 원고의 주장·입증 없음→부적법 각하",
        "secondary_causes": [],
        "liability_limit_applied": False,
        "liability_ratio": 0
      }
    }
  ],
  "warranty_bonds": [],
  "liability_aggregation": [
    {
      "responsible_party": "평택도시공사",
      "area_type": "사업주체 단독(시공사 소각하). 채권양도 789.5/802세대(98.35%)",
      "warranty_year": "전체",
      "repair_cost_subtotal": 2900542688,
      "repair_cost_adjusted": 2175407015,
      "joint_liability_amount": None,
      "final_liability_amount": 2175407015
    }
  ],
  "metadata": {
    "total_defect_items_found": 5,
    "has_appendix_table": True,
    "appendix_pages": "28-42(별지1~4 하자보수비 집계표)",
    "extraction_confidence": "high",
    "extraction_notes": "핵심쟁점: (1)방화문 내화성능시험→6세트중5세트부적합→문짝교체비용 인정(문틀 하자미증명). (2)시공사5개사 대위소송→무자력 미증명→각하(P026과 동일법리). (3)제척기간: 구집합건물법§9→민법§670 인도후10년→기간 내. (4)1·2년차 하자: 포괄적 권리행사론→기간 내 발생 추정. (5)도막방수: 특기시방서 2mm기준(일반3mm아님)→부족분 미입증→제외. (6)가전제품(홈오토·난방·도어락): A/S와 별개로 시행사 담보책임 인정. 책임제한 75%. 산업안전관리비 5,349,000원 별도 인정. 감정인 김경욱."
  }
}

outpath = os.path.join('structured_v2', 'P027_judgment.json')
with open(outpath, 'w', encoding='utf-8') as f:
    json.dump(p027, f, ensure_ascii=False, indent=2)
print(f'P027 Saved: {outpath} ({os.path.getsize(outpath)} bytes)')
