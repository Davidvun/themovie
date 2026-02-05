@echo off
echo ========================================
echo MovieStream - Quick Start Script
echo ========================================
echo.

echo Creating virtual environment...
python -m venv venv
echo.

echo Activating virtual environment...
call venv\Scripts\activate
echo.

echo Installing dependencies...
pip install -r requirements.txt
echo.

echo Creating database...
python manage.py makemigrations
python manage.py migrate
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Create superuser: python manage.py createsuperuser
echo 2. Run server: python manage.py runserver
echo 3. Visit: http://127.0.0.1:8000/
echo.
echo Press any key to create superuser now...
pause

python manage.py createsuperuser

echo.
echo Starting development server...
python manage.py runserver
