@echo off
cd /d "%~dp0"

if not exist ".venv\Scripts\pythonw.exe" (
    echo Please run setup.bat first.
    pause
    exit /b 1
)

".venv\Scripts\python.exe" -c "import PySide6" >nul 2>&1

if errorlevel 1 (
    echo Installing desktop dependencies...
    ".venv\Scripts\python.exe" -m pip install -r requirements-gui.txt
    if errorlevel 1 (
        pause
        exit /b 1
    )
)

start "" ".venv\Scripts\pythonw.exe" "%~dp0gui.py"
