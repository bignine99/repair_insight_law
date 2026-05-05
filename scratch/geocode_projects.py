"""Geocode project locations using Kakao/Naver API or fallback city-level coords"""
import sqlite3, json, sys, re, os
sys.stdout.reconfigure(encoding='utf-8')

# City/district level fallback coordinates (approximate centers)
CITY_COORDS = {
    "서울": {"lat": 37.5665, "lng": 126.9780},
    "서울 강동구": {"lat": 37.5301, "lng": 127.1238},
    "서울 양천구": {"lat": 37.5170, "lng": 126.8665},
    "서울 은평구": {"lat": 37.6176, "lng": 126.9227},
    "서울 서초구": {"lat": 37.4837, "lng": 127.0324},
    "서울 강남구": {"lat": 37.5172, "lng": 127.0473},
    "서울 송파구": {"lat": 37.5146, "lng": 127.1066},
    "서울 마포구": {"lat": 37.5638, "lng": 126.9084},
    "서울 노원구": {"lat": 37.6542, "lng": 127.0568},
    "서울 강서구": {"lat": 37.5510, "lng": 126.8495},
    "서울 동대문구": {"lat": 37.5744, "lng": 127.0397},
    "서울 성동구": {"lat": 37.5633, "lng": 127.0371},
    "서울 성북구": {"lat": 37.5894, "lng": 127.0167},
    "서울 중랑구": {"lat": 37.6063, "lng": 127.0928},
    "서울 도봉구": {"lat": 37.6688, "lng": 127.0472},
    "서울 관악구": {"lat": 37.4784, "lng": 126.9516},
    "서울 영등포구": {"lat": 37.5264, "lng": 126.8963},
    "서울 금천구": {"lat": 37.4519, "lng": 126.9020},
    "서울 구로구": {"lat": 37.4954, "lng": 126.8874},
    "부산": {"lat": 35.1796, "lng": 129.0756},
    "부산 해운대구": {"lat": 35.1631, "lng": 129.1636},
    "부산 강서구": {"lat": 35.0797, "lng": 128.9481},
    "부산 사상구": {"lat": 35.1529, "lng": 128.9909},
    "부산 수영구": {"lat": 35.1454, "lng": 129.1132},
    "부산 기장군": {"lat": 35.2446, "lng": 129.2222},
    "부산 연제구": {"lat": 35.1762, "lng": 129.0796},
    "대구": {"lat": 35.8714, "lng": 128.6014},
    "대구 달서구": {"lat": 35.8299, "lng": 128.5329},
    "대구 동구": {"lat": 35.8863, "lng": 128.6358},
    "대구 서구": {"lat": 35.8717, "lng": 128.5592},
    "대구 수성구": {"lat": 35.8584, "lng": 128.6319},
    "대구 북구": {"lat": 35.8860, "lng": 128.5828},
    "인천": {"lat": 37.4563, "lng": 126.7052},
    "인천 부평구": {"lat": 37.5075, "lng": 126.7218},
    "인천 연수구": {"lat": 37.4102, "lng": 126.6782},
    "인천 서구": {"lat": 37.5449, "lng": 126.6757},
    "인천 남동구": {"lat": 37.4488, "lng": 126.7317},
    "광주": {"lat": 35.1595, "lng": 126.8526},
    "광주 서구": {"lat": 35.1521, "lng": 126.8895},
    "대전": {"lat": 36.3504, "lng": 127.3845},
    "대전 동구": {"lat": 36.3516, "lng": 127.4276},
    "대전 유성구": {"lat": 36.3623, "lng": 127.3560},
    "울산": {"lat": 35.5384, "lng": 129.3114},
    "울산 남구": {"lat": 35.5285, "lng": 129.3255},
    "세종특별자치시": {"lat": 36.4800, "lng": 127.2590},
    "세종": {"lat": 36.4800, "lng": 127.2590},
    "수원시": {"lat": 37.2636, "lng": 127.0286},
    "성남시": {"lat": 37.4200, "lng": 127.1267},
    "용인시": {"lat": 37.2410, "lng": 127.1775},
    "안양시": {"lat": 37.3943, "lng": 126.9568},
    "안산시": {"lat": 37.3219, "lng": 126.8309},
    "부천시": {"lat": 37.5034, "lng": 126.7660},
    "남양주시": {"lat": 37.6360, "lng": 127.2163},
    "파주시": {"lat": 37.7599, "lng": 126.7801},
    "김포시": {"lat": 37.6153, "lng": 126.7156},
    "화성시": {"lat": 37.1994, "lng": 126.8312},
    "평택시": {"lat": 36.9921, "lng": 127.0857},
    "오산시": {"lat": 37.1498, "lng": 127.0698},
    "하남시": {"lat": 37.5393, "lng": 127.2148},
    "구리시": {"lat": 37.5943, "lng": 127.1298},
    "안성시": {"lat": 37.0080, "lng": 127.2797},
    "천안시": {"lat": 36.8151, "lng": 127.1139},
    "아산시": {"lat": 36.7898, "lng": 127.0018},
    "충주시": {"lat": 36.9910, "lng": 127.9259},
    "제천시": {"lat": 37.1326, "lng": 128.1910},
    "당진시": {"lat": 36.8899, "lng": 126.6296},
    "계룡시": {"lat": 36.2748, "lng": 127.2487},
    "청주시": {"lat": 36.6424, "lng": 127.4890},
    "원주시": {"lat": 37.3422, "lng": 127.9202},
    "전주시": {"lat": 35.8242, "lng": 127.1480},
    "군산시": {"lat": 35.9676, "lng": 126.7369},
    "여수시": {"lat": 34.7604, "lng": 127.6622},
    "진주시": {"lat": 35.1798, "lng": 128.1076},
    "창원시": {"lat": 35.2281, "lng": 128.6812},
    "거제시": {"lat": 34.8806, "lng": 128.6211},
    "양산시": {"lat": 35.3350, "lng": 129.0374},
    "충남": {"lat": 36.5184, "lng": 126.8000},
}

db = sqlite3.connect('database/construction_defect_v3.db')
db.row_factory = sqlite3.Row

rows = db.execute("""
    SELECT p.project_id, p.project_name, p.location, p.court_name,
           p.judgment_date, p.total_units,
           (SELECT MAX(liability_ratio) FROM parties 
            WHERE project_id=p.project_id AND party_role LIKE '%시공사%') as liability_ratio,
           (SELECT SUM(final_liability_amount) FROM liability_aggregation
            WHERE project_id=p.project_id) as total_judgment,
           (SELECT contractor_group FROM parties
            WHERE project_id=p.project_id AND contractor_group IS NOT NULL LIMIT 1) as contractor
    FROM projects p ORDER BY p.project_id
""").fetchall()

geocoded = []
matched = 0
for r in rows:
    d = dict(r)
    loc = d.get('location') or ''
    coords = None
    
    # Try increasingly broad matching
    parts = loc.split()
    # Try "시/도 구/군"
    if len(parts) >= 2:
        key2 = f"{parts[0]} {parts[1]}"
        if key2 in CITY_COORDS:
            coords = CITY_COORDS[key2]
    # Try "시/도" only
    if not coords and parts:
        key1 = parts[0]
        if key1 in CITY_COORDS:
            coords = CITY_COORDS[key1]
    
    # Add slight jitter to avoid exact overlaps
    if coords:
        import random
        random.seed(hash(d['project_id']))
        jitter_lat = random.uniform(-0.008, 0.008)
        jitter_lng = random.uniform(-0.008, 0.008)
        d['lat'] = round(coords['lat'] + jitter_lat, 6)
        d['lng'] = round(coords['lng'] + jitter_lng, 6)
        matched += 1
    else:
        # Default to Seoul center for unmapped
        d['lat'] = 37.5665
        d['lng'] = 126.9780
    
    geocoded.append(d)

print(f"Geocoded: {matched}/{len(rows)} projects")

# Save as JSON
output_path = os.path.join('public', 'geocoded_projects.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(geocoded, f, ensure_ascii=False, indent=2)

print(f"Saved to {output_path}")
print(f"\nSample entries:")
for g in geocoded[:5]:
    print(f"  {g['project_id']}: {g['project_name']} → ({g['lat']}, {g['lng']}) | ₩{(g['total_judgment'] or 0)/1e8:.1f}억")
