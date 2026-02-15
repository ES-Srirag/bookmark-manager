#!/bin/bash

# Bookmark Manager Startup Script
# This script initializes the database and starts the Django development server

echo "=========================================="
echo "Bookmark Manager - Starting Application"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check if virtual environment exists, create if not
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Run migrations
echo "Running database migrations..."
python manage.py migrate --noinput

# Seed database if empty
echo "Seeding database with sample bookmarks..."
python manage.py seed_bookmarks

# Create superuser if needed (optional)
echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "Starting Django development server..."
echo "Application will be available at: http://localhost:8000"
echo "API endpoints available at: http://localhost:8000/api/bookmarks/"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start Django development server
python manage.py runserver 0.0.0.0:8000
