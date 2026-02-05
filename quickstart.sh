#!/bin/bash

echo "========================================"
echo "MovieStream - Quick Start Script"
echo "========================================"
echo ""

echo "Creating virtual environment..."
python3 -m venv venv
echo ""

echo "Activating virtual environment..."
source venv/bin/activate
echo ""

echo "Installing dependencies..."
pip install -r requirements.txt
echo ""

echo "Creating database..."
python manage.py makemigrations
python manage.py migrate
echo ""

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Create superuser: python manage.py createsuperuser"
echo "2. Run server: python manage.py runserver"
echo "3. Visit: http://127.0.0.1:8000/"
echo ""
read -p "Press enter to create superuser now..."

python manage.py createsuperuser

echo ""
echo "Starting development server..."
python manage.py runserver
