@echo off
chcp 65001 >nul
echo ============================================================
echo   건설하자 AI 법률자문 시스템 시작
echo ============================================================
echo.

REM Check .env
if not exist ".env" (
    echo [ERROR] .env 파일이 없습니다.
    echo   .env 파일을 생성하고 GEMINI_API_KEY=your_key 를 입력하세요.
    pause
    exit /b 1
)

REM Check dependencies
python -c "import faiss, numpy, google.genai" 2>nul
if errorlevel 1 (
    echo [INFO] 의존성 설치 중...
    pip install -r requirements.txt
)

REM Check FAISS index
if not exist "embeddings\faiss_index.bin" (
    echo [INFO] FAISS 인덱스를 생성합니다 (최초 1회)...
    python scripts\build_faiss_index.py
)

REM Check KG HTML
if not exist "graph\kg_interactive.html" (
    echo [INFO] KG 시각화를 생성합니다...
    python scripts\generate_html_v2.py
)

echo.
echo  [시작] http://localhost:8501
echo  [KG]   http://localhost:8501/kg
echo.
python service\retriever.py

pause
