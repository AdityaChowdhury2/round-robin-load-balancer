@echo off
echo Starting all servers...

start "Server 1" cmd /k "uvicorn server1:app --reload --port 5001"
timeout /t 2 /nobreak >nul

start "Server 2" cmd /k "uvicorn server2:app --reload --port 5002"
timeout /t 2 /nobreak >nul

start "Server 3" cmd /k "uvicorn server3:app --reload --port 5003"
timeout /t 2 /nobreak >nul

start "Load Balancer" cmd /k "uvicorn main:app --reload --port 8000"

echo All servers started in separate windows!
echo Close the windows to stop the servers.

