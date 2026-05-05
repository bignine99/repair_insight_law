"""P001 별지 페이지 OCR 테스트 — easyocr로 스캔 이미지 텍스트 추출"""
import pymupdf
import easyocr
import os

PDF_PATH = r"C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\.raw_data_litigation\P001_2013가합6976_현대건설외_서울중앙지법_프라이어팰리스아파트.pdf"
OUT_DIR = r"C:\Users\cho\Desktop\Temp\05_1_code\260501_Construction_Defect_Litigation\scratch"

# 별지 페이지 1장(p30, 0-indexed=29)을 이미지로 변환 후 OCR
doc = pymupdf.open(PDF_PATH)
page = doc[29]  # p30 (별지 첫 텍스트 페이지)

# 고해상도 이미지로 변환
mat = pymupdf.Matrix(3, 3)  # 3x 확대 (300dpi 상당)
pix = page.get_pixmap(matrix=mat)
img_path = os.path.join(OUT_DIR, "p030_image.png")
pix.save(img_path)
print(f"Page 30 saved as image: {img_path} ({pix.width}x{pix.height})")

doc.close()

# easyocr 실행
print("Loading easyocr (Korean)...")
reader = easyocr.Reader(['ko'], gpu=False)
print("Running OCR on page 30...")
results = reader.readtext(img_path, detail=1)

# 결과 저장
report_path = os.path.join(OUT_DIR, "p030_ocr_result.txt")
with open(report_path, "w", encoding="utf-8") as f:
    f.write(f"=== P001 Page 30 OCR 결과 (easyocr) ===\n")
    f.write(f"총 인식 블록: {len(results)}개\n\n")
    for i, (bbox, text, conf) in enumerate(results):
        f.write(f"[{i+1:3d}] conf={conf:.3f} | {text}\n")

print(f"OCR result saved: {report_path}")
print(f"Total blocks: {len(results)}")
print("Done.")
