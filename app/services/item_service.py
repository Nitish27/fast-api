"""
Item service with business logic
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from .base import BaseService
from ..models.item import Item
from ..schemas.item import ItemCreate, ItemUpdate


class ItemService(BaseService[Item, ItemCreate, ItemUpdate]):
    """Item service with specific business logic"""
    
    def __init__(self):
        super().__init__(Item)
    
    def get_available_items(self, db: Session, skip: int = 0, limit: int = 100) -> List[Item]:
        """Get available items only"""
        return self.get_multi(db, skip=skip, limit=limit, filters={"is_available": True})
    
    def get_items_by_price_range(
        self, 
        db: Session, 
        min_price: Optional[int] = None, 
        max_price: Optional[int] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Item]:
        """Get items within a price range"""
        query = db.query(Item)
        
        if min_price is not None:
            query = query.filter(Item.price >= min_price)
        if max_price is not None:
            query = query.filter(Item.price <= max_price)
        
        return query.offset(skip).limit(limit).all()
    
    def search_items(self, db: Session, search_term: str, skip: int = 0, limit: int = 100) -> List[Item]:
        """Search items by title or description"""
        search_filter = f"%{search_term}%"
        return (
            db.query(Item)
            .filter(
                (Item.title.ilike(search_filter)) |
                (Item.description.ilike(search_filter))
            )
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def toggle_availability(self, db: Session, item_id: int) -> Item:
        """Toggle item availability"""
        item = self.get_or_404(db, item_id)
        item.is_available = not item.is_available
        db.commit()
        db.refresh(item)
        return item


# Create service instance
item_service = ItemService()