@echo off
REM Quick Start Script for Calendar App
REM This script checks requirements and starts the app

echo.
echo ==========================================
echo    Calendar App - Quick Start
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ and add it to PATH
    pause
    exit /b 1
)

echo [OK] Python found

REM Check if requirements.txt exists
if not exist "requirements.txt" (
    echo [ERROR] requirements.txt not found
    echo Make sure you're in the correct directory
    pause
    exit /b 1
)

echo [OK] requirements.txt found

REM Check if Flask is installed
pip show flask >nul 2>&1
if errorlevel 1 (
    echo.
    echo [INFO] Installing dependencies (this may take a few minutes)...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
    echo [OK] Dependencies installed successfully
) else (
    echo [OK] Dependencies already installed
)

REM Check if Dataset exists
if not exist "Dataset\Schedule_Data.csv" (
    echo [ERROR] Dataset\Schedule_Data.csv not found
    pause
    exit /b 1
)

echo [OK] Dataset found

REM Check if model exists, if not train it
if not exist "model_classifier.pkl" (
    echo.
    echo [INFO] Training model (first time - this may take a minute)...
    python vi_nlp.py
    echo.
)

REM Start the application
echo.
echo ==========================================
echo    Starting Flask Application...
echo ==========================================
echo.
echo Opening browser in 3 seconds...
echo Server will run at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

timeout /t 3 /nobreak

REM Try to open browser
start http://localhost:5000

REM Start Flask
python app.py
