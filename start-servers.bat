@echo off
echo Starting AI Career Guidance System...
echo.

echo Starting Backend Server...
start "Backend Server" cmd /k "cd /d C:\Users\NIKHIL GUPTA\Documents\AIproject\backend && python main.py"

echo Waiting for backend to initialize...
timeout /t 3 /nobreak > nul

echo Starting Frontend Server...
cd /d "C:\Users\NIKHIL GUPTA\Documents\AIproject\frontend"
npm start

echo.
echo Both servers should now be running:
echo - Frontend: http://localhost:3000
echo - Backend:  http://localhost:8000
echo - API Docs: http://localhost:8000/docs
pause
