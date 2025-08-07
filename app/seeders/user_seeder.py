"""
User data seeder
"""

import random
from typing import List
from sqlalchemy.exc import IntegrityError

from .base import BaseSeeder
from ..models.user import User
from ..services.user_service import user_service
from ..schemas.user import UserCreate


class UserSeeder(BaseSeeder):
    """Seeder for User model"""
    
    def seed(self, count: int = 10) -> List[User]:
        """Create fake users"""
        db = self.get_db()
        users = []
        created_count = 0
        attempts = 0
        max_attempts = count * 3  # Allow some retries for duplicates
        
        while created_count < count and attempts < max_attempts:
            attempts += 1
            
            try:
                # Generate user data
                first_name = self.fake.first_name()
                last_name = self.fake.last_name()
                username = self._generate_unique_username(first_name, last_name)
                email = self._generate_unique_email(username)
                
                user_data = UserCreate(
                    email=email,
                    username=username,
                    full_name=f"{first_name} {last_name}",
                    password="password123",  # Default password for all seeded users
                    is_active=random.choice([True, True, True, False])  # 75% active
                )
                
                # Create user using service
                user = user_service.create_user(db=db, user_in=user_data)
                users.append(user)
                created_count += 1
                
            except IntegrityError:
                # Handle duplicate username/email
                db.rollback()
                continue
            except Exception as e:
                db.rollback()
                print(f"⚠️  Error creating user: {e}")
                continue
        
        return users
    
    def _generate_unique_username(self, first_name: str, last_name: str) -> str:
        """Generate a unique username"""
        base_username = f"{first_name.lower()}.{last_name.lower()}"
        
        # Remove special characters and limit length
        username = "".join(c for c in base_username if c.isalnum() or c == '.')
        username = username[:20]  # Limit length
        
        # Add random suffix for uniqueness
        suffix = random.randint(1, 9999)
        return f"{username}{suffix}"
    
    def _generate_unique_email(self, username: str) -> str:
        """Generate a unique email"""
        domains = [
            "gmail.com", "yahoo.com", "hotmail.com", "outlook.com",
            "example.com", "test.com", "demo.com", "company.com"
        ]
        domain = random.choice(domains)
        return f"{username}@{domain}"
    
    def seed_admin_user(self) -> User:
        """Create a default admin user"""
        db = self.get_db()
        
        # Check if admin already exists
        existing_admin = user_service.get_by_username(db, "admin")
        if existing_admin:
            return existing_admin
        
        admin_data = UserCreate(
            email="admin@example.com",
            username="admin",
            full_name="System Administrator",
            password="admin123",  # Admin password
            is_active=True
        )
        
        try:
            return user_service.create_user(db=db, user_in=admin_data)
        except IntegrityError:
            db.rollback()
            # Try with different email if admin@example.com exists
            admin_data.email = f"admin{random.randint(1, 999)}@example.com"
            return user_service.create_user(db=db, user_in=admin_data)
    
    def seed_demo_users(self) -> List[User]:
        """Create specific demo users"""
        db = self.get_db()
        demo_users_data = [
            {
                "email": "john.doe@example.com",
                "username": "john.doe",
                "full_name": "John Doe",
                "password": "password123",
                "is_active": True
            },
            {
                "email": "jane.smith@example.com", 
                "username": "jane.smith",
                "full_name": "Jane Smith",
                "password": "password123",
                "is_active": True
            },
            {
                "email": "bob.wilson@example.com",
                "username": "bob.wilson", 
                "full_name": "Bob Wilson",
                "password": "password123",
                "is_active": False
            }
        ]
        
        users = []
        for user_data in demo_users_data:
            try:
                # Check if user already exists
                existing_user = user_service.get_by_username(db, user_data["username"])
                if existing_user:
                    users.append(existing_user)
                    continue
                
                user_create = UserCreate(**user_data)
                user = user_service.create_user(db=db, user_in=user_create)
                users.append(user)
                
            except IntegrityError:
                db.rollback()
                continue
        
        return users