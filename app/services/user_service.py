"""
User service with business logic
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from .base import BaseService
from ..models.user import User
from ..schemas.user import UserCreate, UserUpdate
from ..core.exceptions import ItemAlreadyExistsException
from ..core.auth import password_manager


class UserService(BaseService[User, UserCreate, UserUpdate]):
    """User service with specific business logic"""
    
    def __init__(self):
        super().__init__(User)
    
    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()
    
    def get_by_username(self, db: Session, username: str) -> Optional[User]:
        """Get user by username"""
        return db.query(User).filter(User.username == username).first()
    
    def create_user(self, db: Session, user_in: UserCreate) -> User:
        """Create a new user with validation and password hashing"""
        # Check if email already exists
        if self.get_by_email(db, user_in.email):
            raise ItemAlreadyExistsException("Email already registered")
        
        # Check if username already exists
        if self.get_by_username(db, user_in.username):
            raise ItemAlreadyExistsException("Username already taken")
        
        # Hash the password
        hashed_password = password_manager.hash_password(user_in.password)
        
        # Create user object manually to include hashed password
        db_user = User(
            email=user_in.email,
            username=user_in.username,
            full_name=user_in.full_name,
            password_hash=hashed_password,
            is_active=user_in.is_active
        )
        
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        
        return db_user
    
    def update_user(self, db: Session, user_id: int, user_in: UserUpdate) -> User:
        """Update user with validation"""
        db_user = self.get_or_404(db, user_id)
        
        # Check if email is being updated and is already taken
        if user_in.email and user_in.email != db_user.email:
            if self.get_by_email(db, user_in.email):
                raise ItemAlreadyExistsException("Email already registered")
        
        # Check if username is being updated and is already taken
        if user_in.username and user_in.username != db_user.username:
            if self.get_by_username(db, user_in.username):
                raise ItemAlreadyExistsException("Username already taken")
        
        return self.update(db, db_obj=db_user, obj_in=user_in)
    
    def get_active_users(self, db: Session, skip: int = 0, limit: int = 100) -> List[User]:
        """Get active users only"""
        return self.get_multi(db, skip=skip, limit=limit, filters={"is_active": True})


# Create service instance
user_service = UserService()