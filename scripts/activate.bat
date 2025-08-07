@echo off
REM Activation script for Windows
REM Usage: scripts\activate.bat

echo 🚀 Activating FastAPI CRUD Boilerplate environment...

REM Check if we're in the right directory
if not exist "requirements.txt" (
    echo ❌ Please run this script from the project root directory
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        echo Please make sure Python 3.8+ is installed
        exit /b 1
    )
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing dependencies...
    pip install --upgrade pip
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install dependencies
        exit /b 1
    )
)

REM Create .env file if it doesn't exist
if not exist ".env" (
    if exist ".env.example" (
        copy .env.example .env
        echo ✓ Created .env file from .env.example
    ) else (
        echo DB_CONNECTION=pgsql > .env
        echo DB_HOST=127.0.0.1 >> .env
        echo DB_PORT=5432 >> .env
        echo DB_DATABASE=testapi >> .env
        echo DB_USERNAME=nitish >> .env
        echo DB_PASSWORD= >> .env
        echo. >> .env
        echo ENVIRONMENT=development >> .env
        echo DEBUG=true >> .env
        echo HOST=0.0.0.0 >> .env
        echo PORT=8000 >> .env
        echo ✓ Created .env file
    )
    echo ⚠️  Please update .env file with your database password
)

echo ✅ Environment activated successfully!
echo.
echo Available commands:
echo   python create_database.py  # Create database and tables
echo   python seed_data.py        # Seed database with fake data
echo   python run.py              # Start the application
echo   deactivate                 # Exit virtual environment
echo.
echo Seeder options:
echo   python seed_data.py --small     # Create small dataset (10 users, 25 items)
echo   python seed_data.py --large     # Create large dataset (200 users, 500 items)
echo   python seed_data.py --clear     # Clear existing data before seeding
echo.