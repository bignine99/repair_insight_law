#!/usr/bin/env python3
"""
PDF → TXT 변환 스크립트
- 판결문 PDF에서 텍스트를 추출하여 TXT 파일로 저장
- 별지(appendix) 구간은 자동 감지하여 제외
- 스캔 PDF 감지 기능 포함
"""

import fitz  # PyMuPDF
import os
import sys
import re
import glob

sys.stdout.reconfigure(encoding='utf-8')

# ─── 설정 ───────────────────────────────────────────
RAW_DIR = os.path.join(os.path.dirname(__file__), '..', '.raw_data_litigation')
TXT_DIR = os.path.join(os.path.dirname(__file__), '..', 'txt')

# 별지 헤더 패턴 (사용 안 함 - BRACKET_APPENDIX_PATTERNS로 통합)
# 아래는 is_appendix_page() 내부에서 직접 정의

# 별지 종료 후 본문 복귀 감지 (판사 서명 등)
MAIN_TEXT_RESUME_PATTERNS = [
    r'재판장\s*판사',
    r'재판장',
]

# 반복 노이즈 제거 패턴 (워터마크, 바코드, 법원명 반복 등)
NOISE_PATTERNS = [
    r'개인정보유출주의\s*등록자.*?다운로드일시:[\d.]+\s*[\d:]+',  # 개인정보 워터마크
    r'위변조\s*방지용\s*바코드.*',  # 바코드 안내문
    r'음성출력용바코드',             # 음성 바코드
    r'응성출력용비코드',             # OCR 오류 바코드
    r'응성«력8바코드',               # OCR 오류 바코드
    r'용성출력용바코드',             # OCR 오류 바코드
    r'음성S력용비코드',              # OCR 오류 바코드
    r'움성S력용비코드',              # OCR 오류 바코드
    r'■한分.*?바코드',               # OCR 오류 바코드
    r'www\.sco?urt\..*?kr',          # 법원 URL
    r'\d{4}-\d{10}-[A-Z0-9]+',     # 바코드 번호
    r'^\d+\s*/\s*\d+$',             # 페이지 번호 ("5 / 59" 형태)
    r'^\d+/\d+$',                   # 페이지 번호 ("5/59" 형태)
]


def detect_scan_pdf(doc, sample_pages=5):
    """스캔 PDF 여부를 감지 (텍스트가 거의 없으면 스캔으로 판단)"""
    total_chars = 0
    pages_to_check = min(sample_pages, len(doc))
    
    for i in range(pages_to_check):
        page = doc[i]
        text = page.get_text("text")
        total_chars += len(text.strip())
    
    avg_chars = total_chars / pages_to_check if pages_to_check > 0 else 0
    # 페이지당 평균 100자 미만이면 스캔 PDF로 판단
    is_scan = avg_chars < 100
    return is_scan, avg_chars


def is_appendix_page(text):
    """페이지가 별지(appendix) 시작인지 판단"""
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    
    # 독립된 줄에서 별지 마커를 검색
    # 주의: 본문에서 "별지1 원고 명단 기재와 같다" 같은 참조 문장을 제외해야 함
    APPENDIX_PATTERNS = [
        r'^\s*\[별지\s*\d*\]\s*$',       # "[별지 1]" 단독 줄
        r'^\s*〔별지\s*\d*〕\s*$',       # "〔별지 1〕" 단독 줄
        r'^\s*<별지\s*\d*>\s*$',         # "<별지 1>" 단독 줄
        r'^\s*별지\s*\d+\s*$',           # "별지 1", "별지1" 단독 줄
        r'^\s*별\s*지\s*$',               # "별 지" 단독 줄
        # 별지 제목 형태 (별지N + 내용 키워드)
        r'^\s*별지\s*\d+\s+(공용|전유|하자|채권|미양도|항목별)',
    ]
    for line in lines:
        for pattern in APPENDIX_PATTERNS:
            if re.match(pattern, line):
                return True
    
    return False


def is_main_text_resume(text):
    """별지 이후 본문이 다시 시작되는지 판단 (판사 서명 등)"""
    for pattern in MAIN_TEXT_RESUME_PATTERNS:
        if re.search(pattern, text):
            return True
    return False


def remove_noise(text):
    """반복되는 워터마크, 바코드, 법원명 등의 노이즈 제거"""
    lines = text.split('\n')
    cleaned = []
    for line in lines:
        skip = False
        stripped = line.strip()
        for pattern in NOISE_PATTERNS:
            if re.search(pattern, stripped):
                skip = True
                break
        if not skip:
            cleaned.append(line)
    return '\n'.join(cleaned)


def clean_text(text):
    """추출된 텍스트 정리"""
    # 노이즈 제거
    text = remove_noise(text)
    # 과도한 공백 정리
    text = re.sub(r' {3,}', '  ', text)
    # 과도한 빈 줄 정리 (3줄 이상 → 2줄)
    text = re.sub(r'\n{4,}', '\n\n\n', text)
    # 단독 법원명 라인 제거 (매 페이지 하단에 반복되는 것)
    text = re.sub(r'\n[가-힣]+지방법원\s*\n', '\n', text)
    return text


def extract_judgment_text(pdf_path, exclude_appendix=True, verbose=False):
    """
    PDF에서 판결문 텍스트를 추출
    
    Args:
        pdf_path: PDF 파일 경로
        exclude_appendix: 별지 구간 제외 여부
        verbose: 상세 로그 출력
    
    Returns:
        dict: {
            'text': str,           # 추출된 텍스트
            'total_pages': int,    # 전체 페이지 수
            'extracted_pages': list, # 추출된 페이지 번호 목록
            'appendix_pages': list,  # 별지로 판단된 페이지 번호 목록
            'is_scan': bool,       # 스캔 PDF 여부
            'avg_chars': float,    # 페이지당 평균 문자 수
        }
    """
    doc = fitz.open(pdf_path)
    
    # 스캔 PDF 감지
    is_scan, avg_chars = detect_scan_pdf(doc)
    
    if is_scan:
        doc.close()
        return {
            'text': '',
            'total_pages': len(doc),
            'extracted_pages': [],
            'appendix_pages': [],
            'is_scan': True,
            'avg_chars': avg_chars,
        }
    
    extracted_texts = []
    extracted_pages = []
    appendix_pages = []
    in_appendix = False
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text("text")
        
        if not text.strip():
            continue
        
        if exclude_appendix:
            # 별지 시작 감지
            if not in_appendix and is_appendix_page(text):
                in_appendix = True
                if verbose:
                    print(f"    [별지 시작] 페이지 {page_num + 1}")
            
            # 별지 구간이면 건너뛰기 (단, 본문 복귀 감지 시 해제)
            if in_appendix:
                appendix_pages.append(page_num + 1)
                # 판사 서명이 나오면 별지 종료
                if is_main_text_resume(text):
                    in_appendix = False
                    # 판사 서명 페이지는 본문에 포함
                    extracted_texts.append(f"\n--- 페이지 {page_num + 1} ---\n")
                    extracted_texts.append(clean_text(text))
                    extracted_pages.append(page_num + 1)
                    if verbose:
                        print(f"    [본문 복귀] 페이지 {page_num + 1}")
                continue
        
        extracted_texts.append(f"\n--- 페이지 {page_num + 1} ---\n")
        extracted_texts.append(clean_text(text))
        extracted_pages.append(page_num + 1)
    
    doc.close()
    
    return {
        'text': '\n'.join(extracted_texts),
        'total_pages': len(doc) if not doc.is_closed else page_num + 1,
        'extracted_pages': extracted_pages,
        'appendix_pages': appendix_pages,
        'is_scan': False,
        'avg_chars': avg_chars,
    }


def convert_single(pdf_path, output_dir, verbose=True):
    """단일 PDF 파일을 TXT로 변환"""
    filename = os.path.basename(pdf_path)
    # P번호 추출
    match = re.match(r'(P\d+)', filename)
    if not match:
        print(f"  ⚠️ P번호 추출 실패: {filename}")
        return None
    
    p_id = match.group(1)
    txt_filename = f"{p_id}_judgment.txt"
    txt_path = os.path.join(output_dir, txt_filename)
    
    print(f"\n{'='*60}")
    print(f"  처리: {filename}")
    print(f"  크기: {os.path.getsize(pdf_path) / 1024 / 1024:.1f} MB")
    
    result = extract_judgment_text(pdf_path, exclude_appendix=True, verbose=verbose)
    
    if result['is_scan']:
        print(f"  ⚠️ 스캔 PDF 감지! (평균 {result['avg_chars']:.0f}자/페이지)")
        print(f"  → OCR 필요. 텍스트 추출 건너뜀.")
        return {'p_id': p_id, 'status': 'SCAN', 'pages': 0}
    
    # TXT 저장
    header = f"# {p_id} 판결문 텍스트 추출\n"
    header += f"# 원본: {filename}\n"
    header += f"# 전체 페이지: {result['total_pages']}\n"
    header += f"# 추출 페이지: {len(result['extracted_pages'])}페이지 ({result['extracted_pages'][0]}~{result['extracted_pages'][-1]})\n" if result['extracted_pages'] else "# 추출 페이지: 0\n"
    header += f"# 별지 페이지: {len(result['appendix_pages'])}페이지 {result['appendix_pages']}\n" if result['appendix_pages'] else "# 별지 페이지: 감지 안 됨\n"
    header += f"# 변환일: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    header += f"{'='*60}\n\n"
    
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(header + result['text'])
    
    text_len = len(result['text'])
    print(f"  ✅ 추출 완료: {len(result['extracted_pages'])}페이지, {text_len:,}자")
    print(f"  📄 별지 제외: {len(result['appendix_pages'])}페이지")
    print(f"  💾 저장: {txt_path}")
    
    return {
        'p_id': p_id,
        'status': 'OK',
        'total_pages': result['total_pages'],
        'extracted_pages': len(result['extracted_pages']),
        'appendix_pages': len(result['appendix_pages']),
        'text_length': text_len,
    }


def find_pdf_files(raw_dir, p_ids=None):
    """
    PDF 파일 목록을 찾음
    p_ids: 특정 P번호만 필터링 (예: ['P004', 'P056'])
    다심제 파일의 경우 1심만 선택 (별도 로직 필요시 추가)
    """
    all_pdfs = glob.glob(os.path.join(raw_dir, '*.pdf')) + glob.glob(os.path.join(raw_dir, '*.PDF'))
    
    # P번호별 그룹핑
    grouped = {}
    for pdf in all_pdfs:
        basename = os.path.basename(pdf)
        match = re.match(r'(P\d+)', basename)
        if match:
            pid = match.group(1)
            if pid not in grouped:
                grouped[pid] = []
            grouped[pid].append(pdf)
    
    # 각 P번호에서 대표 PDF 선택
    selected = {}
    for pid, files in sorted(grouped.items()):
        if p_ids and pid not in p_ids:
            continue
        
        if len(files) == 1:
            selected[pid] = files[0]
        else:
            # 다심제: 최종심 또는 _1심 파일 선택 로직
            # 우선순위: 판결경정 > 2심/3심 > 1심 > 기본
            # 여기서는 가장 높은 심급의 본판결을 선택
            best = files[0]
            for f in files:
                bn = os.path.basename(f).lower()
                # 경정 제외, xlsx 제외
                if '경정' in bn or bn.endswith('.xlsx'):
                    continue
                # 최종심 우선
                if '4심' in bn or '3심' in bn or '2심' in bn:
                    best = f
                elif '1심' in bn and '2심' not in os.path.basename(best).lower():
                    best = f
            selected[pid] = best
    
    return selected


def main():
    """메인 실행"""
    import argparse
    parser = argparse.ArgumentParser(description='PDF → TXT 변환')
    parser.add_argument('--pids', nargs='*', help='특정 P번호만 처리 (예: P004 P056)')
    parser.add_argument('--all', action='store_true', help='전체 PDF 처리')
    args = parser.parse_args()
    
    os.makedirs(TXT_DIR, exist_ok=True)
    
    if args.pids:
        p_ids = args.pids
    elif args.all:
        p_ids = None  # 전체
    else:
        # 기본: 샘플 3개
        p_ids = ['P004', 'P056', 'P006']
        print("기본 모드: 샘플 3개 테스트 (P004, P056, P006)")
    
    pdfs = find_pdf_files(RAW_DIR, p_ids)
    
    if not pdfs:
        print("❌ 처리할 PDF 파일이 없습니다.")
        return
    
    print(f"\n총 {len(pdfs)}개 PDF 파일 처리 예정")
    
    results = []
    for pid in sorted(pdfs.keys()):
        r = convert_single(pdfs[pid], TXT_DIR)
        if r:
            results.append(r)
    
    # 요약
    print(f"\n{'='*60}")
    print(f"=== 변환 요약 ===")
    ok = [r for r in results if r['status'] == 'OK']
    scan = [r for r in results if r['status'] == 'SCAN']
    print(f"  성공: {len(ok)}건")
    print(f"  스캔 PDF: {len(scan)}건")
    for r in ok:
        print(f"    {r['p_id']}: {r['extracted_pages']}p 추출, 별지 {r['appendix_pages']}p 제외, {r['text_length']:,}자")
    for r in scan:
        print(f"    {r['p_id']}: ⚠️ 스캔 PDF (OCR 필요)")


if __name__ == '__main__':
    main()
