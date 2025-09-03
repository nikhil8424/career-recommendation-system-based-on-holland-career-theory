#!/usr/bin/env powershell

Write-Host "🚀 Starting AI Career Guidance System..." -ForegroundColor Cyan
Write-Host ""

Write-Host "📡 Starting Backend Server..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-Command", "cd 'C:\Users\NIKHIL GUPTA\Documents\AIproject\backend'; python main.py" -WindowStyle Normal

Write-Host "⏱️  Waiting for backend to initialize..." -ForegroundColor Gray
Start-Sleep -Seconds 3

Write-Host "🌐 Starting Frontend Server..." -ForegroundColor Green
Set-Location "C:\Users\NIKHIL GUPTA\Documents\AIproject\frontend"

Write-Host ""
Write-Host "✅ Both servers should now be running:" -ForegroundColor Green
Write-Host "   🌐 Frontend: http://localhost:3000" -ForegroundColor White
Write-Host "   🔧 Backend:  http://localhost:8000" -ForegroundColor White
Write-Host "   📚 API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host ""

# Start the frontend (this will block until stopped)
npm start
