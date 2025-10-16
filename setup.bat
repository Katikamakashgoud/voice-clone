@echo off
echo 🎯 Voice Cloning System Setup
echo =============================

:: Check Python version
python --version
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8-3.11
    pause
    exit /b 1
)

:: Create virtual environment
echo Creating virtual environment...
python -m venv voice_pro_env

:: Activate environment
echo Activating environment...
call voice_pro_env\Scripts\activate.bat

:: Install requirements
echo Installing requirements...
pip install --upgrade pip
pip install -r requirements.txt

:: Download model
echo Downloading XTTS v2 model (this may take 10-30 minutes)...
python src\setup.py

if errorlevel 1 (
    echo.
    echo ❌ Setup failed! Check errors above.
    pause
    exit /b 1
)

echo.
echo ✅ Setup completed successfully!
echo.
echo 🚀 To start the application:
echo    voice_pro_env\Scripts\activate.bat
echo    python app.py
echo.
pause