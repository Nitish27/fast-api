"""
Item schemas
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    """Base item schema"""
    title: str = Field(..., min_length=1, max_length=200, description="Item title")
    description: Optional[str] = Field(None, max_length=1000, description="Item description")
    price: Optional[int] = Field(None, ge=0, description="Price in cents")
    is_available: bool = Field(default=True, description="Whether item is available")


class ItemCreate(ItemBase):
    """Schema for creating an item"""
    pass


class ItemUpdate(BaseModel):
    """Schema for updating an item"""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Item title")
    description: Optional[str] = Field(None, max_length=1000, description="Item description")
    price: Optional[int] = Field(None, ge=0, description="Price in cents")
    is_available: Optional[bool] = Field(None, description="Whether item is available")


class Item(ItemBase):
    """Item schema with database fields"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ItemResponse(Item):
    """Item response schema"""
    pass


class ItemSearch(BaseModel):
    """Item search parameters"""
    search_term: Optional[str] = Field(None, min_length=1, description="Search term")
    min_price: Optional[int] = Field(None, ge=0, description="Minimum price in cents")
    max_price: Optional[int] = Field(None, ge=0, description="Maximum price in cents")
    is_available: Optional[bool] = Field(None, description="Filter by availability")