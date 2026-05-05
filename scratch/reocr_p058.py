#!/usr/bin/env python3
"""P058 재변환 - 별지 포함 전체 페이지 추출"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
sys.stdout.reconfigure(encoding='utf-8')

from pdf_to_txt import extract_judgment_text, clean_text
import fitz
import re, datetime

RAW_DIR = os.path.join(os.path.dirname(__file__), '..', '.raw_data_litigation')
TXT_DIR = os.path.join(os.path.dirname(__file__), '..', 'txt')

pdf_path = os.path.join(RAW_DIR, 'P058_2019가합552389_대우건설_서울중앙지법_위례그린파크푸르지오.pdf')

print(f"PDF: {pdf_path}")
print(f"존재: {os.path.exists(pdf_path)}")
print(f"크기: {os.path.getsize(pdf_path) / 1024:.1f} KB")

# 별지 제외 없이 전체 페이지 추출
result = extract_judgment_text(pdf_path, exclude_appendix=False, verbose=True)

print(f"\n총 페이지: {result['total_pages']}")
print(f"추출 페이지: {len(result['extracted_pages'])}")
print(f"텍스트 길이: {len(result['text']):,}자")
print(f"스캔 여부: {result['is_scan']}")

# TXT 저장
filename = os.path.basename(pdf_path)
txt_path = os.path.join(TXT_DIR, 'P058_judgment.txt')

header = f"# P058 판결문 텍스트 추출 (전체 페이지 - 별지 포함)\n"
header += f"# 원본: {filename}\n"
header += f"# 전체 페이지: {result['total_pages']}\n"
header += f"# 추출 페이지: {len(result['extracted_pages'])}페이지 ({result['extracted_pages'][0]}~{result['extracted_pages'][-1]})\n" if result['extracted_pages'] else "# 추출 페이지: 0\n"
header += f"# 별지 페이지: 없음 (전체 추출 모드)\n"
header += f"# 변환일: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
header += f"{'='*60}\n\n"

with open(txt_path, 'w', encoding='utf-8') as f:
    f.write(header + result['text'])

print(f"\n✅ 저장: {txt_path} ({os.path.getsize(txt_path):,} bytes)")
