#!/bin/bash
# Activation script for Unix/Linux/macOS
# Usage: source scripts/activate.sh

echo "🚀 Activating FastAPI CRUD Boilerplate environment..."

# Check if we're in the right directory
if [ ! -f "requirements.txt" ]; then
    echo "❌ Please run this script from the project root directory"
    return 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment"
        echo "Please make sure Python 3.8+ is installed"
        return 1
    fi
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
if ! pip show fastapi > /dev/null 2>&1; then
    echo "📦 Installing dependencies..."
    pip install --upgrade pip
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies"
        return 1
    fi
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "✓ Created .env file from .env.example"
    else
        cat > .env << EOF
DB_CONNECTION=pgsql
DB_HOST=127.0.0.1
DB_PORT=5432
DB_DATABASE=testapi
DB_USERNAME=nitish
DB_PASSWORD=

ENVIRONMENT=development
DEBUG=true
HOST=0.0.0.0
PORT=8000
EOF
        echo "✓ Created .env file"
    fi
    echo "⚠️  Please update .env file with your database password"
fi

echo "✅ Environment activated successfully!"
echo ""
echo "Available commands:"
echo "  python create_database.py  # Create database and tables"
echo "  python seed_data.py        # Seed database with fake data"
echo "  python run.py              # Start the application"
echo "  deactivate                 # Exit virtual environment"
echo ""
echo "Seeder options:"
echo "  python seed_data.py --small     # Create small dataset (10 users, 25 items)"
echo "  python seed_data.py --large     # Create large dataset (200 users, 500 items)"
echo "  python seed_data.py --clear     # Clear existing data before seeding"
echo ""