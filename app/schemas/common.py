"""
Common schemas and response models
"""

from typing import Generic, TypeVar, List
from pydantic import BaseModel, Field

T = TypeVar('T')


class PaginationParams(BaseModel):
    """Pagination parameters"""
    skip: int = Field(default=0, ge=0, description="Number of items to skip")
    limit: int = Field(default=100, ge=1, le=1000, description="Number of items to return")


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated response model"""
    items: List[T]
    total: int
    skip: int
    limit: int
    
    @property
    def has_next(self) -> bool:
        """Check if there are more items"""
        return (self.skip + self.limit) < self.total
    
    @property
    def has_prev(self) -> bool:
        """Check if there are previous items"""
        return self.skip > 0


class MessageResponse(BaseModel):
    """Generic message response"""
    message: str


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    environment: str