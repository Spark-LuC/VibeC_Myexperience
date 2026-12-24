@echo off
cd /d "%~dp0"
curl.exe -sf http://127.0.0.1:5173/ >nul
if not errorlevel 1 (
 start "" http://127.0.0.1:5173/
 exit /b
)
call npm run dev -- --host 127.0.0.1 --port 5173 --strictPort --open
pause
