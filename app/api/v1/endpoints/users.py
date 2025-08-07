"""
User endpoints
"""

from typing import List
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from ....core.dependencies import DatabaseDep, get_current_active_user, require_admin_user
from ....services.user_service import user_service
from ....schemas.user import UserCreate, UserUpdate, UserResponse
from ....schemas.common import PaginationParams, MessageResponse
from ....models.user import User

router = APIRouter()


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user_in: UserCreate,
    db: Session = DatabaseDep,
    current_user: User = Depends(require_admin_user)
):
    """Create a new user (Admin only)"""
    return user_service.create_user(db=db, user_in=user_in)


@router.get("/", response_model=List[UserResponse])
def get_users(
    skip: int = Query(0, ge=0, description="Number of users to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of users to return"),
    active_only: bool = Query(False, description="Return only active users"),
    db: Session = DatabaseDep,
    current_user: User = Depends(get_current_active_user)
):
    """Get all users with pagination (Authentication required)"""
    if active_only:
        return user_service.get_active_users(db=db, skip=skip, limit=limit)
    return user_service.get_multi(db=db, skip=skip, limit=limit)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = DatabaseDep,
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific user by ID (Authentication required)"""
    return user_service.get_or_404(db=db, id=user_id)


@router.get("/email/{email}", response_model=UserResponse)
def get_user_by_email(
    email: str,
    db: Session = DatabaseDep,
    current_user: User = Depends(get_current_active_user)
):
    """Get a user by email (Authentication required)"""
    user = user_service.get_by_email(db=db, email=email)
    if not user:
        from ....core.exceptions import ItemNotFoundException
        raise ItemNotFoundException("User", email)
    return user


@router.get("/username/{username}", response_model=UserResponse)
def get_user_by_username(
    username: str,
    db: Session = DatabaseDep,
    current_user: User = Depends(get_current_active_user)
):
    """Get a user by username (Authentication required)"""
    user = user_service.get_by_username(db=db, username=username)
    if not user:
        from ....core.exceptions import ItemNotFoundException
        raise ItemNotFoundException("User", username)
    return user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_in: UserUpdate,
    db: Session = DatabaseDep,
    current_user: User = Depends(require_admin_user)
):
    """Update a user (Admin only)"""
    return user_service.update_user(db=db, user_id=user_id, user_in=user_in)


@router.delete("/{user_id}", response_model=MessageResponse)
def delete_user(
    user_id: int,
    db: Session = DatabaseDep,
    current_user: User = Depends(require_admin_user)
):
    """Delete a user (Admin only)"""
    user_service.delete(db=db, id=user_id)
    return MessageResponse(message=f"User {user_id} deleted successfully")