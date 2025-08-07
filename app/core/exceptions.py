"""
Custom exceptions for the application
"""

from fastapi import HTTPException, status


class DatabaseException(Exception):
    """Base database exception"""
    pass


class ItemNotFoundException(HTTPException):
    """Exception raised when an item is not found"""
    def __init__(self, item_type: str, item_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{item_type} with id {item_id} not found"
        )


class ItemAlreadyExistsException(HTTPException):
    """Exception raised when trying to create an item that already exists"""
    def __init__(self, message: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )


class ValidationException(HTTPException):
    """Exception raised for validation errors"""
    def __init__(self, message: str):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=message
        )