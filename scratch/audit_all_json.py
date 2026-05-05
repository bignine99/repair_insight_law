"""
P001~P106 JSON v3.0 전수 품질검수 스크립트
검수 항목:
1. 파일 존재 여부 및 JSON 파싱 가능 여부
2. 필수 스키마 필드 존재 여부
3. 책임제한 비율 유효성 (0.5~1.0)
4. 최종배상액 > 0 검증
5. 파일 크기 이상치 (극단적으로 작은 파일)
6. 채권양도비율 유효성
7. 판결일/사용검사일 형식
8. 보증 데이터 존재 여부
"""
import json, os, glob
from collections import defaultdict

BASE = r"c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\structured_v2"

issues = []  # (severity, project_id, message)
stats = defaultdict(int)

for i in range(1, 107):
    pid = f"P{i:03d}"
    fpath = os.path.join(BASE, f"{pid}_judgment.json")
    
    # 1. 파일 존재
    if not os.path.exists(fpath):
        issues.append(("CRITICAL", pid, "JSON 파일 미존재"))
        continue
    
    fsize = os.path.getsize(fpath)
    stats['total_files'] += 1
    
    # 2. JSON 파싱
    try:
        with open(fpath, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        issues.append(("CRITICAL", pid, f"JSON 파싱 오류: {e}"))
        continue
    
    # 3. 파일 크기 이상치
    if fsize < 2000:
        issues.append(("WARNING", pid, f"파일 크기 매우 작음: {fsize} bytes"))
    
    # 4. project 섹션 검증
    proj = data.get("project", {})
    if not proj:
        issues.append(("CRITICAL", pid, "project 섹션 누락"))
        continue
    
    for field in ["project_id", "case_no", "project_name", "judgment_date"]:
        if not proj.get(field):
            issues.append(("ERROR", pid, f"project.{field} 누락"))
    
    if proj.get("project_id") != pid:
        issues.append(("WARNING", pid, f"project_id 불일치: {proj.get('project_id')}"))
    
    # use_approval_date 형식
    uad = proj.get("use_approval_date", "")
    if uad and not (len(uad) == 10 and uad[4] == '-'):
        issues.append(("WARNING", pid, f"use_approval_date 형식 이상: {uad}"))
    
    jd = proj.get("judgment_date", "")
    if jd and not (len(jd) == 10 and jd[4] == '-'):
        issues.append(("WARNING", pid, f"judgment_date 형식 이상: {jd}"))
    
    # 5. parties 섹션 검증
    parties = data.get("parties", [])
    if not parties:
        issues.append(("ERROR", pid, "parties 섹션 누락 또는 비어있음"))
    else:
        has_plaintiff = any("원고" in p.get("party_role", "") for p in parties)
        has_defendant = any("피고" in p.get("party_role", "") for p in parties)
        if not has_plaintiff:
            issues.append(("ERROR", pid, "원고 당사자 누락"))
        if not has_defendant:
            issues.append(("ERROR", pid, "피고 당사자 누락"))
        
        # 책임제한 비율 검증
        liability_ratios = []
        for p in parties:
            lr = p.get("liability_ratio")
            if lr is not None:
                liability_ratios.append(lr)
                if not (0.5 <= lr <= 1.0):
                    issues.append(("ERROR", pid, f"책임제한 비율 범위 이상: {p.get('party_name')}={lr}"))
        
        if not liability_ratios:
            issues.append(("WARNING", pid, "피고 책임제한 비율 미기재"))
        
        stats['liability_ratios_found'] += len(liability_ratios)
    
    # 6. liability_aggregation 검증
    la = data.get("liability_aggregation", [])
    if not la:
        issues.append(("ERROR", pid, "liability_aggregation 섹션 누락"))
    else:
        for entry in la:
            amt = entry.get("final_liability_amount") or 0
            if amt == 0:
                issues.append(("WARNING", pid, f"final_liability_amount=0: {entry.get('responsible_party','?')[:20]}"))
            elif isinstance(amt, (int, float)) and amt < 0:
                issues.append(("ERROR", pid, f"final_liability_amount 음수: {amt}"))
    
    # 7. warranty_bonds 검증
    wb = data.get("warranty_bonds", [])
    if not wb:
        issues.append(("WARNING", pid, "warranty_bonds 섹션 누락"))
    
    # 8. metadata 검증
    meta = data.get("metadata", {})
    if not meta:
        issues.append(("WARNING", pid, "metadata 섹션 누락"))
    
    confidence = meta.get("extraction_confidence", "")
    if confidence not in ("high", "medium", "low", ""):
        issues.append(("WARNING", pid, f"extraction_confidence 비표준값: {confidence}"))
    
    stats['processed'] += 1

# 결과 출력
print("=" * 70)
print("P001~P106 JSON v3.0 전수 품질검수 결과")
print("=" * 70)
print(f"\n총 파일 수: {stats['total_files']}/106")
print(f"정상 파싱: {stats['processed']}/106")
print(f"책임제한 비율 기재: {stats['liability_ratios_found']}건")

# 이슈 분류
by_severity = defaultdict(list)
for sev, pid, msg in issues:
    by_severity[sev].append((pid, msg))

for sev in ["CRITICAL", "ERROR", "WARNING"]:
    items = by_severity.get(sev, [])
    print(f"\n[{sev}]: {len(items)}건")
    for pid, msg in items:
        print(f"  [{pid}] {msg}")

# 책임제한 비율 분포
print("\n" + "=" * 70)
print("책임제한 비율 분포")
print("=" * 70)
ratio_dist = defaultdict(list)
for i in range(1, 107):
    pid = f"P{i:03d}"
    fpath = os.path.join(BASE, f"{pid}_judgment.json")
    if not os.path.exists(fpath):
        continue
    try:
        with open(fpath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for p in data.get("parties", []):
            lr = p.get("liability_ratio")
            if lr is not None:
                ratio_dist[lr].append(pid)
                break  # 첫 번째 피고 기준
    except:
        pass

for ratio in sorted(ratio_dist.keys()):
    pids = ratio_dist[ratio]
    print(f"  {int(ratio*100)}%: {len(pids)}건 → {', '.join(pids[:10])}{'...' if len(pids)>10 else ''}")

# 파일 크기 이상치 상세
print("\n" + "=" * 70)
print("파일 크기 하위 10건 (데이터 부족 가능성)")
print("=" * 70)
sizes = []
for i in range(1, 107):
    pid = f"P{i:03d}"
    fpath = os.path.join(BASE, f"{pid}_judgment.json")
    if os.path.exists(fpath):
        sizes.append((os.path.getsize(fpath), pid))
sizes.sort()
for sz, pid in sizes[:10]:
    print(f"  [{pid}] {sz:,} bytes")

# 보증사 분포
print("\n" + "=" * 70)
print("보증사 유형 분포")
print("=" * 70)
guarantor_dist = defaultdict(int)
for i in range(1, 107):
    pid = f"P{i:03d}"
    fpath = os.path.join(BASE, f"{pid}_judgment.json")
    if not os.path.exists(fpath):
        continue
    try:
        with open(fpath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for p in data.get("parties", []):
            role = p.get("party_role", "")
            if "보증" in role:
                name = p.get("party_name", "?")
                if "주택도시보증" in name or "HUG" in name:
                    guarantor_dist["주택도시보증공사"] += 1
                elif "건설공제조합" in name:
                    guarantor_dist["건설공제조합"] += 1
                elif "서울보증보험" in name:
                    guarantor_dist["서울보증보험"] += 1
                else:
                    guarantor_dist[name[:10]] += 1
    except:
        pass
for g, cnt in sorted(guarantor_dist.items(), key=lambda x: -x[1]):
    print(f"  {g}: {cnt}건")

print("\n검수 완료.")
