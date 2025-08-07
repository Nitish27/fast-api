"""
Authentication endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ....core.database import get_db
from ....core.dependencies import get_current_active_user
from ....schemas.auth import (
    UserLogin, UserRegister, Token, TokenRefresh, UserProfile,
    PasswordChange
)
from ....services.auth_service import auth_service
from ....models.user import User


router = APIRouter()


@router.post("/register", response_model=UserProfile, status_code=status.HTTP_201_CREATED)
def register_user(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):
    """
    Register a new user
    
    - **email**: Valid email address
    - **username**: Unique username (3-50 characters)
    - **password**: Password (minimum 6 characters)
    - **full_name**: Optional full name
    """
    # Register user
    db_user = auth_service.register_user(db, user_data)
    
    # Return user profile (without password)
    return UserProfile(
        id=db_user.id,
        email=db_user.email,
        username=db_user.username,
        full_name=db_user.full_name,
        is_active=db_user.is_active
    )


@router.post("/login", response_model=Token)
def login_user(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):
    """
    Login user and get access tokens
    
    - **username**: Username or email address
    - **password**: User password
    
    Returns JWT access and refresh tokens
    """
    return auth_service.login_user(db, login_data)


@router.post("/refresh", response_model=Token)
def refresh_access_token(
    token_data: TokenRefresh,
    db: Session = Depends(get_db)
):
    """
    Refresh access token using refresh token
    
    - **refresh_token**: Valid refresh token
    
    Returns new JWT access and refresh tokens
    """
    return auth_service.refresh_token(db, token_data.refresh_token)


@router.get("/me", response_model=UserProfile)
def get_current_user_profile(
    current_user: User = Depends(get_current_active_user)
):
    """
    Get current user profile
    
    Requires authentication. Returns user profile information.
    """
    return UserProfile(
        id=current_user.id,
        email=current_user.email,
        username=current_user.username,
        full_name=current_user.full_name,
        is_active=current_user.is_active
    )


@router.post("/change-password", status_code=status.HTTP_200_OK)
def change_password(
    password_data: PasswordChange,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Change user password
    
    - **current_password**: Current password for verification
    - **new_password**: New password (minimum 6 characters)
    
    Requires authentication.
    """
    auth_service.change_password(
        db, 
        current_user, 
        password_data.current_password, 
        password_data.new_password
    )
    
    return {"message": "Password changed successfully"}


@router.post("/logout", status_code=status.HTTP_200_OK)
def logout_user():
    """
    Logout user
    
    Since JWT tokens are stateless, logout is handled client-side
    by removing the stored tokens. This endpoint exists for API completeness.
    """
    return {"message": "Successfully logged out"}