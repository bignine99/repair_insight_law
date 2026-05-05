"""
Stage 3.3.3 — FAISS + Gemini Embedding 벡터 인덱스 구축
입력: structured_v2/*.json (106건)
출력:
  - embeddings/faiss_index.bin (FAISS 인덱스)
  - embeddings/chunk_metadata.json (청크 메타데이터)
  - embeddings/embedding_stats.json (통계)

청크 전략: DefectItem 단위로 텍스트 생성
임베딩: Gemini text-embedding-004 모델
"""
import json, os, sys, glob, time
import numpy as np
import faiss
from google import genai
sys.stdout.reconfigure(encoding='utf-8')

# === 설정 ===
BASE_DIR = r'c:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation'
STRUCTURED_DIR = os.path.join(BASE_DIR, 'structured_v2')
EMBED_DIR = os.path.join(BASE_DIR, 'embeddings')
os.makedirs(EMBED_DIR, exist_ok=True)

FAISS_PATH = os.path.join(EMBED_DIR, 'faiss_index.bin')
META_PATH = os.path.join(EMBED_DIR, 'chunk_metadata.json')
STATS_PATH = os.path.join(EMBED_DIR, 'embedding_stats.json')

# Load API key from .env
def _load_env():
    env_path = os.path.join(BASE_DIR, '.env')
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    k, v = line.split('=', 1)
                    os.environ[k.strip()] = v.strip()

_load_env()
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
if not GEMINI_API_KEY:
    print("ERROR: GEMINI_API_KEY not found. Create .env with GEMINI_API_KEY=your_key")
    sys.exit(1)

EMBED_MODEL = "gemini-embedding-001"
EMBED_DIM = 3072
BATCH_SIZE = 20  # Gemini API batch size
RATE_LIMIT_DELAY = 1.5  # seconds between batches

client = genai.Client(api_key=GEMINI_API_KEY)

print("=== Stage 3.3.3: FAISS + Gemini Embedding 구축 ===\n")

# === 1. 청크 생성 ===
print("--- 1단계: DefectItem 기반 청크 생성 ---")

chunks = []  # [{text, metadata}]

json_files = sorted(glob.glob(os.path.join(STRUCTURED_DIR, '*_judgment.json')))
print(f"입력 파일: {len(json_files)}건\n")

for jf in json_files:
    with open(jf, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    proj = data['project']
    pid = proj['project_id']
    pname = proj.get('project_name', '')
    court = proj.get('court_name', '')
    judgment_date = proj.get('judgment_date', '')
    
    # 프로젝트 요약 청크
    parties_text = ""
    for p in data.get('parties', []):
        role = p.get('party_role', '')
        name = p.get('party_name', '')
        ratio = p.get('liability_ratio')
        ratio_text = f" (책임비율 {ratio*100:.0f}%)" if ratio else ""
        parties_text += f"  - {role}: {name}{ratio_text}\n"
    
    project_chunk = f"""프로젝트: {pname} ({pid})
사건번호: {proj.get('case_no', '')}
법원: {court}
판결일: {judgment_date}
소재지: {proj.get('location', '')}
세대수: {proj.get('total_units', '')}세대, {proj.get('total_buildings', '')}동
당사자:
{parties_text}하자항목 수: {len(data.get('defect_items', []))}건"""
    
    chunks.append({
        'text': project_chunk,
        'metadata': {
            'chunk_type': 'project_summary',
            'project_id': pid,
            'project_name': pname,
            'court': court,
            'judgment_date': judgment_date
        }
    })
    
    # 하자항목별 청크
    for d in data.get('defect_items', []):
        did = d.get('defect_id', '')
        if not did:
            continue
        
        cause = d.get('cause_profile', {})
        primary_cause = cause.get('primary_cause', '') if cause else ''
        secondary = ', '.join(cause.get('secondary_causes', [])) if cause else ''
        liability_ratio = cause.get('liability_ratio') if cause else None
        
        defect_text = f"""프로젝트: {pname} ({pid})
하자항목: {did}
공종대분류: {d.get('work_class', '')}
공사유형: {d.get('work_type_standard', '')}
공종상세: {d.get('work_type_detail', '')}
하자유형: {d.get('defect_type', '')}
위치: {d.get('location_space', '')}
담보연차: {d.get('warranty_year', '')}
판결결과: {d.get('judgment_result', '')}
주원인: {primary_cause}"""
        
        if secondary:
            defect_text += f"\n부원인: {secondary}"
        if liability_ratio:
            defect_text += f"\n책임제한비율: {liability_ratio*100:.0f}%"
        
        chunks.append({
            'text': defect_text,
            'metadata': {
                'chunk_type': 'defect_item',
                'project_id': pid,
                'project_name': pname,
                'defect_id': did,
                'work_class': d.get('work_class', ''),
                'work_type_standard': d.get('work_type_standard', ''),
                'defect_type': d.get('defect_type', ''),
                'judgment_result': d.get('judgment_result', ''),
                'warranty_year': d.get('warranty_year', ''),
                'location_space': d.get('location_space', '')
            }
        })
    
    # 배상책임 집계 청크
    for lb in data.get('liability_aggregation', []):
        party = lb.get('responsible_party', '')
        final_amt = lb.get('final_liability_amount')
        if not final_amt:
            continue
        
        liability_text = f"""프로젝트: {pname} ({pid})
배상책임 대상: {party}
영역: {lb.get('area_type', '')}
보수비 소계: {(lb.get('repair_cost_subtotal') or 0):,.0f}원
감액 후 금액: {(lb.get('repair_cost_adjusted') or 0):,.0f}원
연대책임 금액: {(lb.get('joint_liability_amount') or 0):,.0f}원
최종 배상액: {final_amt:,.0f}원"""
        
        chunks.append({
            'text': liability_text,
            'metadata': {
                'chunk_type': 'liability',
                'project_id': pid,
                'project_name': pname,
                'responsible_party': party,
                'final_amount': final_amt
            }
        })

print(f"총 청크 수: {len(chunks):,}")
chunk_types = {}
for c in chunks:
    ct = c['metadata']['chunk_type']
    chunk_types[ct] = chunk_types.get(ct, 0) + 1
for ct, cnt in sorted(chunk_types.items(), key=lambda x: -x[1]):
    print(f"  {ct}: {cnt}")

# === 2. Gemini Embedding 생성 ===
print(f"\n--- 2단계: Gemini Embedding 생성 ({EMBED_MODEL}) ---")

texts = [c['text'] for c in chunks]
total = len(texts)
all_embeddings = []
errors = []

for i in range(0, total, BATCH_SIZE):
    batch = texts[i:i+BATCH_SIZE]
    batch_num = i // BATCH_SIZE + 1
    total_batches = (total + BATCH_SIZE - 1) // BATCH_SIZE
    
    try:
        result = client.models.embed_content(
            model=EMBED_MODEL,
            contents=batch,
            config={'task_type': 'RETRIEVAL_DOCUMENT'}
        )
        embeddings = [e.values for e in result.embeddings]
        all_embeddings.extend(embeddings)
        
        if batch_num % 10 == 0 or batch_num == total_batches:
            print(f"  배치 {batch_num}/{total_batches} 완료 ({len(all_embeddings)}/{total})")
    except Exception as e:
        print(f"  [오류] 배치 {batch_num}: {e}")
        errors.append({'batch': batch_num, 'error': str(e)})
        # Fill with zeros for failed batches
        all_embeddings.extend([[0.0]*EMBED_DIM] * len(batch))
    
    if i + BATCH_SIZE < total:
        time.sleep(RATE_LIMIT_DELAY)

print(f"\n임베딩 생성 완료: {len(all_embeddings)}건")
if errors:
    print(f"오류 발생: {len(errors)}건")

# === 3. FAISS 인덱스 구축 ===
print(f"\n--- 3단계: FAISS 인덱스 구축 ---")

embeddings_np = np.array(all_embeddings, dtype=np.float32)
print(f"  임베딩 행렬: {embeddings_np.shape}")

# L2 정규화 (코사인 유사도용)
faiss.normalize_L2(embeddings_np)

# Inner Product 인덱스 (정규화 후 = 코사인 유사도)
index = faiss.IndexFlatIP(EMBED_DIM)
index.add(embeddings_np)

faiss.write_index(index, FAISS_PATH)
print(f"  {FAISS_PATH} ({os.path.getsize(FAISS_PATH):,} bytes)")

# === 4. 메타데이터 저장 ===
print(f"\n--- 4단계: 메타데이터 저장 ---")

metadata = [{**c['metadata'], 'text': c['text']} for c in chunks]
with open(META_PATH, 'w', encoding='utf-8') as f:
    json.dump(metadata, f, ensure_ascii=False, indent=2)
print(f"  {META_PATH} ({os.path.getsize(META_PATH):,} bytes)")

# === 5. 통계 저장 ===
stats = {
    'total_chunks': len(chunks),
    'chunk_types': chunk_types,
    'embedding_model': EMBED_MODEL,
    'embedding_dim': EMBED_DIM,
    'faiss_index_type': 'IndexFlatIP (cosine)',
    'faiss_ntotal': index.ntotal,
    'errors': len(errors)
}
with open(STATS_PATH, 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)
print(f"  {STATS_PATH}")

# === 6. 검증 테스트 ===
print(f"\n--- 검증 테스트: 유사도 검색 ---")

test_queries = [
    "방수공사 하자 소송 사례",
    "균열 하자 판결 결과",
    "시공불량으로 인한 누수",
    "책임제한비율 75%",
    "철근콘크리트 구조 하자"
]

for query in test_queries:
    q_result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=query,
        config={'task_type': 'RETRIEVAL_QUERY'}
    )
    q_vec = np.array([q_result.embeddings[0].values], dtype=np.float32)
    faiss.normalize_L2(q_vec)
    
    D, I = index.search(q_vec, 3)
    
    print(f"\n  Q: \"{query}\"")
    for rank, (score, idx) in enumerate(zip(D[0], I[0])):
        meta = metadata[idx]
        pid = meta.get('project_id', '')
        ct = meta.get('chunk_type', '')
        label = meta.get('defect_id', '') or meta.get('responsible_party', '') or meta.get('project_name', '')
        print(f"    #{rank+1} [{score:.4f}] {pid}/{ct}: {label}")
    time.sleep(0.5)

print(f"\n=== Stage 3.3.3 완료 ===")
print(f"  FAISS 인덱스: {FAISS_PATH}")
print(f"  청크 메타데이터: {META_PATH}")
print(f"  통계: {STATS_PATH}")
