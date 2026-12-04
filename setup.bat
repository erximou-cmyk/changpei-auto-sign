@echo off
chcp 65001 >nul
title Changpei Auto Sign - Setup

cd /d "%~dp0"

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup.ps1"

set "RESULT=%ERRORLEVEL%"

echo.
if "%RESULT%"=="0" (
    echo Setup completed.
) else (
    echo Setup failed. Exit code: %RESULT%
)

echo.
pause
exit /b %RESULT%
