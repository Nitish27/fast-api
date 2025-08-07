#!/usr/bin/env python3
"""
Setup script for FastAPI CRUD Boilerplate
This script sets up the entire development environment
"""

import os
import sys
import subprocess
import platform
from pathlib import Path


def run_command(command, check=True, shell=True):
    """Run a shell command"""
    print(f"Running: {command}")
    try:
        result = subprocess.run(command, shell=shell, check=check, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        return result
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {e}")
        if e.stderr:
            print(f"Error output: {e.stderr}")
        if check:
            sys.exit(1)
        return e


def check_python():
    """Check if Python is installed and get version"""
    try:
        result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
        python_version = result.stdout.strip()
        print(f"✓ Python found: {python_version}")
        
        # Check if Python version is 3.8+
        version_parts = python_version.split()[1].split('.')
        major, minor = int(version_parts[0]), int(version_parts[1])
        if major < 3 or (major == 3 and minor < 8):
            print("❌ Python 3.8+ is required")
            sys.exit(1)
        
        return True
    except Exception as e:
        print(f"❌ Python not found: {e}")
        return False


def create_virtual_environment():
    """Create and activate virtual environment"""
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("✓ Virtual environment already exists")
        return True
    
    print("📦 Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✓ Virtual environment created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False


def get_activation_command():
    """Get the activation command for the current OS"""
    if platform.system() == "Windows":
        return "venv\\Scripts\\activate"
    else:
        return "source venv/bin/activate"


def install_dependencies():
    """Install Python dependencies"""
    print("📦 Installing dependencies...")
    
    # Get the correct pip path
    if platform.system() == "Windows":
        pip_path = "venv\\Scripts\\pip"
    else:
        pip_path = "venv/bin/pip"
    
    try:
        # Upgrade pip first
        subprocess.run([pip_path, "install", "--upgrade", "pip"], check=True)
        
        # Install requirements
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False


def create_env_file():
    """Create .env file from .env.example"""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("✓ .env file already exists")
        return True
    
    if env_example.exists():
        try:
            with open(env_example, 'r') as src, open(env_file, 'w') as dst:
                content = src.read()
                dst.write(content)
            print("✓ .env file created from .env.example")
            print("⚠️  Please update .env file with your database password")
            return True
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False
    else:
        # Create a basic .env file
        env_content = """DB_CONNECTION=pgsql
DB_HOST=127.0.0.1
DB_PORT=5432
DB_DATABASE=testapi
DB_USERNAME=nitish
DB_PASSWORD=

# Environment settings
ENVIRONMENT=development
DEBUG=true
HOST=0.0.0.0
PORT=8000
"""
        try:
            with open(env_file, 'w') as f:
                f.write(env_content)
            print("✓ .env file created")
            print("⚠️  Please update .env file with your database password")
            return True
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False


def print_next_steps():
    """Print next steps for the user"""
    activation_cmd = get_activation_command()
    
    print("\n" + "="*60)
    print("🎉 Setup completed successfully!")
    print("="*60)
    print("\nNext steps:")
    print(f"1. Activate virtual environment:")
    print(f"   {activation_cmd}")
    print("\n2. Update .env file with your database password")
    print("\n3. Make sure PostgreSQL is running")
    print("\n4. Create database and tables:")
    print("   python create_database.py")
    print("\n5. Run the application:")
    print("   python run.py")
    print("   # or")
    print("   uvicorn app.main:app --reload")
    print("\n6. Open your browser:")
    print("   http://localhost:8000/docs")
    print("="*60)


def main():
    """Main setup function"""
    print("🚀 FastAPI CRUD Boilerplate Setup")
    print("="*40)
    
    # Check Python
    if not check_python():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()