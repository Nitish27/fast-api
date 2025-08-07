"""
Item endpoints
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from ....core.dependencies import DatabaseDep, get_current_active_user, require_admin_user
from ....services.item_service import item_service
from ....schemas.item import ItemCreate, ItemUpdate, ItemResponse, ItemSearch
from ....schemas.common import MessageResponse
from ....models.user import User

router = APIRouter()


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    item_in: ItemCreate,
    db: Session = DatabaseDep,
    current_user: User = Depends(require_admin_user)
):
    """Create a new item (Admin only)"""
    return item_service.create(db=db, obj_in=item_in)


@router.get("/", response_model=List[ItemResponse])
def get_items(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of items to return"),
    is_available: Optional[bool] = Query(None, description="Filter by availability"),
    min_price: Optional[int] = Query(None, ge=0, description="Minimum price in cents"),
    max_price: Optional[int] = Query(None, ge=0, description="Maximum price in cents"),
    db: Session = DatabaseDep,
    current_user: User = Depends(get_current_active_user)
):
    """Get all items with pagination and filters (Authentication required)"""
    if is_available is not None:
        if is_available:
            return item_service.get_available_items(db=db, skip=skip, limit=limit)
        else:
            return item_service.get_multi(db=db, skip=skip, limit=limit, filters={"is_available": False})
    
    if min_price is not None or max_price is not None:
        return item_service.get_items_by_price_range(
            db=db, 
            min_price=min_price, 
            max_price=max_price, 
            skip=skip, 
            limit=limit
        )
    
    return item_service.get_multi(db=db, skip=skip, limit=limit)


@router.get("/search", response_model=List[ItemResponse])
def search_items(
    q: str = Query(..., min_length=1, description="Search term"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of items to return"),
    db: Session = DatabaseDep,
    current_user: User = Depends(get_current_active_user)
):
    """Search items by title or description (Authentication required)"""
    return item_service.search_items(db=db, search_term=q, skip=skip, limit=limit)


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(
    item_id: int,
    db: Session = DatabaseDep,
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific item by ID (Authentication required)"""
    return item_service.get_or_404(db=db, id=item_id)


@router.put("/{item_id}", response_model=ItemResponse)
def update_item(
    item_id: int,
    item_in: ItemUpdate,
    db: Session = DatabaseDep,
    current_user: User = Depends(require_admin_user)
):
    """Update an item (Admin only)"""
    db_item = item_service.get_or_404(db=db, id=item_id)
    return item_service.update(db=db, db_obj=db_item, obj_in=item_in)


@router.patch("/{item_id}/toggle-availability", response_model=ItemResponse)
def toggle_item_availability(
    item_id: int,
    db: Session = DatabaseDep,
    current_user: User = Depends(require_admin_user)
):
    """Toggle item availability (Admin only)"""
    return item_service.toggle_availability(db=db, item_id=item_id)


@router.delete("/{item_id}", response_model=MessageResponse)
def delete_item(
    item_id: int,
    db: Session = DatabaseDep,
    current_user: User = Depends(require_admin_user)
):
    """Delete an item (Admin only)"""
    item_service.delete(db=db, id=item_id)
    return MessageResponse(message=f"Item {item_id} deleted successfully")