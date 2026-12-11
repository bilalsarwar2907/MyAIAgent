@echo off
echo Stopping existing dotnet process...
taskkill /F /IM dotnet.exe /T 2>nul
timeout /t 3 /nobreak > nul
echo Starting MyAIAgent backend...
pushd "%~dp0.."
start "MyAIAgent Backend" cmd /k "dotnet run"
echo Backend starting in new window. This window will close.
timeout /t 2 /nobreak > nul
