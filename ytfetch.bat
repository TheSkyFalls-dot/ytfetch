@echo off

echo Checking Python...
python --version >nul 2>&1
IF ERRORLEVEL 1 (
    echo Python not found. Installing...
    winget install -e --id Python.Python.3
    echo Please CLOSE this window and run ytfetch.bat again.
    pause
    exit
)

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing dependencies...
python -m pip install google-api-python-client ascii-magic pillow requests

echo Starting YTFetch...
python main.py

pause
