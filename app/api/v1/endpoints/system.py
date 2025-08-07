"""
System endpoints
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ....core.dependencies import DatabaseDep
from ....core.config import settings
from ....schemas.common import MessageResponse, HealthResponse
from ....services.user_service import user_service
from ....services.item_service import item_service

router = APIRouter()


@router.get("/", response_model=MessageResponse)
def root():
    """Root endpoint"""
    return MessageResponse(
        message=f"Welcome to {settings.api.title} - Visit /docs for API documentation"
    )


@router.get("/health", response_model=HealthResponse)
def health_check(db: Session = DatabaseDep):
    """Health check endpoint with database connectivity test"""
    try:
        # Test database connectivity
        user_service.count(db)
        status = "healthy"
    except Exception:
        status = "unhealthy"
    
    return HealthResponse(
        status=status,
        version=settings.api.version,
        environment=settings.environment
    )


@router.get("/stats", response_model=dict)
def get_stats(db: Session = DatabaseDep):
    """Get application statistics"""
    return {
        "users": {
            "total": user_service.count(db),
            "active": user_service.count(db, filters={"is_active": True})
        },
        "items": {
            "total": item_service.count(db),
            "available": item_service.count(db, filters={"is_available": True})
        }
    }