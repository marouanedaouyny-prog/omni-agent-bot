@echo off
REM Unified start script for OmniAgent (Windows)

REM Start backend
start "Backend" cmd /k "cd backend && python -m uvicorn api.main:app --host 127.0.0.1 --port 8000 --reload"

REM Start frontend
start "Frontend" cmd /k "cd frontend && npm run dev"

REM Open browser after short delay
ping 127.0.0.1 -n 5 > nul
start http://localhost:5173

echo OmniAgent is starting...
pause
