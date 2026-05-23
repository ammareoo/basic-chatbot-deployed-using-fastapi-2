@echo off
cd /d "%~dp0"
echo.
echo =============================================
echo   AI Chatbot - Local Development
echo =============================================
echo.

REM Find Python
set PYTHON=
for %%P in (
  "%PYTHON_PATH%"
  "C:\Users\%USERNAME%\anaconda3\python.exe"
  "C:\ProgramData\anaconda3\python.exe"
  "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python313\python.exe"
  "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312\python.exe"
  "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe"
) do (
  if exist %%P set PYTHON=%%P
)

if "%PYTHON%"=="" (
  where python >nul 2>&1 && set PYTHON=python
)

if "%PYTHON%"=="" (
  echo ERROR: Python not found.
  echo Install Python from https://python.org or Anaconda from https://anaconda.com
  pause
  exit /b 1
)

echo Using Python: %PYTHON%
echo.

REM Check .env
if not exist ".env" (
  echo WARNING: .env file not found.
  echo Create a .env file with: GROQ_API_KEY=your_key_here
  echo Get a free key at: https://console.groq.com/keys
  echo.
)

findstr /C:"PASTE_YOUR_KEY_HERE" .env >nul 2>&1
if %errorlevel%==0 (
  echo WARNING: GROQ_API_KEY is still a placeholder in .env
  echo Open .env and replace PASTE_YOUR_KEY_HERE with your real key
  echo Get a free key at: https://console.groq.com/keys
  echo.
)

REM Install dependencies
echo Installing dependencies...
%PYTHON% -m pip install -r requirements.txt -q
echo.

REM Start server
echo Starting chatbot at http://localhost:8000
echo Open http://localhost:8000 in your browser
echo Press Ctrl+C to stop.
echo.
%PYTHON% api/index.py

pause
