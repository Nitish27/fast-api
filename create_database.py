#!/usr/bin/env python3
"""
Database creation script for FastAPI CRUD boilerplate
Run this script to create the database and tables
"""

import sys
from sqlalchemy import create_engine, text
from app.core.config import settings

def create_database():
    """Create the database if it doesn't exist"""
    # Connect to PostgreSQL server (without specifying database)
    server_url = settings.database.server_url
    
    try:
        engine = create_engine(server_url)
        
        with engine.connect() as conn:
            # Check if database exists
            result = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                {"db_name": settings.database.database}
            )
            
            if not result.fetchone():
                # Create database
                conn.execute(text("COMMIT"))  # End current transaction
                conn.execute(text(f'CREATE DATABASE "{settings.database.database}"'))
                print(f"Database '{settings.database.database}' created successfully!")
            else:
                print(f"Database '{settings.database.database}' already exists.")
                
    except Exception as e:
        print(f"Error creating database: {e}")
        sys.exit(1)

def create_tables():
    """Create the database tables"""
    from app.core.database import engine
    from app.models import Base
    
    try:
        Base.metadata.create_all(bind=engine)
        print("Database tables created successfully!")
    except Exception as e:
        print(f"Error creating tables: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("Setting up database...")
    create_database()
    create_tables()
    print("Database setup completed!")