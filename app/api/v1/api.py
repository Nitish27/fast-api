"""
API v1 router configuration
"""

from fastapi import APIRouter
from .endpoints import users, items, system, auth

api_router = APIRouter()

# Include endpoint routers
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(system.router, tags=["system"])