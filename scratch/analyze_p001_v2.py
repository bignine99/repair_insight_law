"""P001 판결문 PDF 구조 분석 — 결과를 파일로 저장"""
import pymupdf
import pdfplumber
import os

PDF_PATH = r"C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation\P001_2013가합6976_현대건설외_서울중앙지법_프라이어팰리스아파트.pdf"
OUT_DIR = r"C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\scratch"
REPORT = os.path.join(OUT_DIR, "p001_analysis_report.txt")

lines = []
def log(s=""):
    lines.append(s)

# ── 1. PyMuPDF 기본 정보 ──
doc = pymupdf.open(PDF_PATH)
log(f"=== PDF 기본 정보 ===")
log(f"총 페이지 수: {doc.page_count}")
log(f"파일 크기: {os.path.getsize(PDF_PATH) / 1024 / 1024:.1f} MB")
log(f"메타데이터: {doc.metadata}")
log()

# 페이지별 분석
log(f"=== 페이지별 텍스트 길이 ===")
text_pages = 0
scan_pages = 0
full_text = ""
for i in range(doc.page_count):
    page = doc[i]
    text = page.get_text()
    full_text += f"\n--- PAGE {i+1} ---\n" + text
    char_count = len(text)
    page_type = "TEXT" if char_count > 50 else "SCAN/EMPTY"
    if char_count > 50:
        text_pages += 1
    else:
        scan_pages += 1
    img_count = len(page.get_images())
    log(f"  p{i+1:3d}: {char_count:5d}자 [{page_type}] 이미지={img_count}개")

log(f"\n텍스트 기반 페이지: {text_pages}개")
log(f"스캔/빈 페이지: {scan_pages}개")
log(f"PDF 유형: {'텍스트 기반' if text_pages > scan_pages else '스캔본'}")
doc.close()

# ── 2. 전체 텍스트 통계 ──
raw_text = full_text.replace("--- PAGE ", "").strip()
log(f"\n=== 전체 텍스트 통계 ===")
log(f"총 문자 수: {len(raw_text):,}자")
log(f"총 줄 수: {raw_text.count(chr(10)):,}줄")

# ── 3. 주요 키워드 ──
keywords = [
    "주    문", "주문", "이    유", "이유", "청 구 취 지", "청구취지",
    "사건", "원    고", "원고", "피    고", "피고",
    "하자", "보수비", "감정", "감정인", "귀책", "책임제한", "책임비율",
    "공용부분", "전유부분", "별지", "공사종류", "공종",
    "방수", "균열", "누수", "결로", "미시공", "변경시공",
    "담보책임", "하자보수보증", "하자담보", "보증기간",
    "철근콘크리트", "마감", "조경", "설비",
    "현대건설", "대림", "롯데",
    "사용승인", "사용검사", "준공"
]

log(f"\n=== 주요 키워드 출현 빈도 ===")
for kw in keywords:
    count = raw_text.count(kw)
    if count > 0:
        first_pos = raw_text.index(kw)
        pos_pct = first_pos / len(raw_text) * 100
        log(f"  '{kw}': {count}회 (첫 출현: 텍스트 {pos_pct:.1f}% 지점)")

# ── 4. 판결문 구조 섹션 탐지 ──
log(f"\n=== 판결문 구조 분석 (섹션 탐지) ===")
# 각 페이지의 첫 줄을 추출하여 섹션 헤더 파악
doc = pymupdf.open(PDF_PATH)
for i in range(min(doc.page_count, 41)):
    page = doc[i]
    text = page.get_text().strip()
    first_lines = text.split('\n')[:3]
    preview = ' | '.join([l.strip() for l in first_lines if l.strip()])[:120]
    log(f"  p{i+1:3d}: {preview}")
doc.close()

# ── 5. pdfplumber 표 탐지 ──
log(f"\n=== 표(Table) 탐지 (pdfplumber) ===")
with pdfplumber.open(PDF_PATH) as pdf:
    table_count_total = 0
    for i, page in enumerate(pdf.pages):
        tables = page.extract_tables()
        if tables:
            table_count_total += len(tables)
            log(f"  p{i+1}: 표 {len(tables)}개, 행 {sum(len(t) for t in tables)}개")
            for t_idx, table in enumerate(tables):
                log(f"    [표 {t_idx+1}] 처음 3행:")
                for row in table[:3]:
                    log(f"      {row}")
    if table_count_total == 0:
        log("  표가 발견되지 않음 (표 구조가 선/테두리 없이 텍스트로 구성된 경우)")

# ── 6. 처음 5페이지와 마지막 5페이지 상세 텍스트 ──
log(f"\n{'='*80}")
log(f"=== 처음 5페이지 전체 텍스트 ===")
log(f"{'='*80}")
doc = pymupdf.open(PDF_PATH)
for i in range(min(5, doc.page_count)):
    text = doc[i].get_text()
    log(f"\n--- PAGE {i+1} ---")
    log(text)

log(f"\n{'='*80}")
log(f"=== 마지막 5페이지 전체 텍스트 ===")
log(f"{'='*80}")
start = max(0, doc.page_count - 5)
for i in range(start, doc.page_count):
    text = doc[i].get_text()
    log(f"\n--- PAGE {i+1} ---")
    log(text)

# ── 7. 중간 핵심 페이지 (하자 목록 영역 추정) ──
log(f"\n{'='*80}")
log(f"=== 중간 페이지 (p13~p16) — 하자 목록 추정 영역 ===")
log(f"{'='*80}")
for i in range(12, min(16, doc.page_count)):
    text = doc[i].get_text()
    log(f"\n--- PAGE {i+1} ---")
    log(text)

doc.close()

# 결과 파일 저장
with open(REPORT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

# 전체 텍스트도 저장
with open(os.path.join(OUT_DIR, "p001_full_text.txt"), "w", encoding="utf-8") as f:
    f.write(full_text)

print(f"Report saved: {REPORT}")
print(f"Full text saved: {os.path.join(OUT_DIR, 'p001_full_text.txt')}")
print("Done.")
