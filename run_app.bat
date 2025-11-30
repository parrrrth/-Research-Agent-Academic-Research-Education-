@echo off
cd /d "%~dp0"
echo Starting Research Agent...
echo.
py -m streamlit run app.py --server.port 8501 --server.headless false
pause

