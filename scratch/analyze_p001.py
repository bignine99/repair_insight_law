"""P001 판결문 PDF 구조 분석 스크립트"""
import pymupdf
import pdfplumber
import json
import os

PDF_PATH = r"C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation\P001_2013가합6976_현대건설외_서울중앙지법_프라이어팰리스아파트.pdf"
OUT_DIR = r"C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\scratch"

# ── 1. PyMuPDF로 기본 메타데이터 + 페이지별 텍스트 길이 ──
doc = pymupdf.open(PDF_PATH)
print(f"=== PDF 기본 정보 ===")
print(f"총 페이지 수: {doc.page_count}")
print(f"파일 크기: {os.path.getsize(PDF_PATH) / 1024 / 1024:.1f} MB")
print(f"메타데이터: {doc.metadata}")
print()

# 페이지별 텍스트 길이 분석 (텍스트 기반 vs 스캔본 판별)
page_stats = []
for i in range(doc.page_count):
    page = doc[i]
    text = page.get_text()
    page_stats.append({
        "page": i + 1,
        "char_count": len(text),
        "has_images": len(page.get_images()) > 0,
        "text_preview": text[:200].replace('\n', ' ').strip() if text.strip() else "[EMPTY]"
    })

print(f"=== 페이지별 텍스트 길이 ===")
text_pages = 0
scan_pages = 0
for ps in page_stats:
    page_type = "TEXT" if ps["char_count"] > 50 else "SCAN/EMPTY"
    if ps["char_count"] > 50:
        text_pages += 1
    else:
        scan_pages += 1
    print(f"  p{ps['page']:3d}: {ps['char_count']:5d}자 [{page_type}] img={ps['has_images']}")

print(f"\n텍스트 기반 페이지: {text_pages}개")
print(f"스캔/빈 페이지: {scan_pages}개")
print(f"PDF 유형 판별: {'텍스트 기반' if text_pages > scan_pages else '스캔본'}")
doc.close()

# ── 2. 전체 텍스트 추출 (처음 5페이지 + 마지막 5페이지 상세 내용) ──
doc = pymupdf.open(PDF_PATH)
full_text = ""
for i in range(doc.page_count):
    full_text += doc[i].get_text()
doc.close()

# 전체 텍스트 저장
with open(os.path.join(OUT_DIR, "p001_full_text.txt"), "w", encoding="utf-8") as f:
    f.write(full_text)

print(f"\n=== 전체 텍스트 통계 ===")
print(f"총 문자 수: {len(full_text):,}자")
print(f"총 줄 수: {full_text.count(chr(10)):,}줄")

# ── 3. 판결문 주요 섹션 탐지 ──
sections_to_find = [
    "주    문", "주문", "이    유", "이유", "청 구 취 지", "청구취지",
    "사건", "원    고", "원고", "피    고", "피고",
    "하자", "보수비", "감정", "귀책", "책임제한", "공용부분", "전유부분",
    "별지", "공사종류", "공종", "방수", "균열", "누수",
    "담보책임", "하자보수보증", "하자담보"
]

print(f"\n=== 주요 키워드 출현 빈도 ===")
for kw in sections_to_find:
    count = full_text.count(kw)
    if count > 0:
        # 첫 번째 출현 위치 (전체 텍스트에서의 비율)
        first_pos = full_text.index(kw)
        pos_pct = first_pos / len(full_text) * 100
        print(f"  '{kw}': {count}회 (첫 출현: 텍스트 {pos_pct:.1f}% 지점)")

# ── 4. pdfplumber로 표(Table) 탐지 ──
print(f"\n=== 표(Table) 탐지 (pdfplumber) ===")
with pdfplumber.open(PDF_PATH) as pdf:
    table_pages = []
    for i, page in enumerate(pdf.pages):
        tables = page.extract_tables()
        if tables:
            table_pages.append({
                "page": i + 1,
                "table_count": len(tables),
                "rows": sum(len(t) for t in tables),
                "sample": tables[0][:3] if tables[0] else []
            })
    
    print(f"표가 발견된 페이지: {len(table_pages)}개")
    for tp in table_pages:
        print(f"  p{tp['page']}: 표 {tp['table_count']}개, 행 {tp['rows']}개")
        if tp['sample']:
            for row in tp['sample']:
                print(f"    → {row}")

print("\n=== 분석 완료 ===")
