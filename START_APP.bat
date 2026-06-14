@echo off
echo ========================================
echo   AUTOFIX AI - Starting Application
echo ========================================
echo.

REM Check if backend .env exists
if not exist "backend\.env" (
    echo [ERROR] backend\.env file not found!
    echo Please copy .env.example to backend\.env and configure it
    pause
    exit /b 1
)

echo [1/3] Starting Backend Server...
start "AUTOFIX Backend" cmd /k "cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"
timeout /t 3 /nobreak > nul

echo [2/3] Starting Frontend Server...
start "AUTOFIX Frontend" cmd /k "npm run dev"
timeout /t 2 /nobreak > nul

echo.
echo ========================================
echo   Application Started Successfully!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Frontend: http://localhost:8081
echo.
echo Press any key to open the dashboard...
pause > nul

start http://localhost:8081

echo.
echo Both servers are running in separate windows.
echo Close those windows to stop the application.
echo.
pause
