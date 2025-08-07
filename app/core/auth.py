"""
Authentication utilities module
Handles password hashing and JWT token operations
"""

from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import bcrypt
from jose import JWTError, jwt
from .config import settings


class PasswordManager:
    """Utility class for password hashing and verification"""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash a password using bcrypt
        
        Args:
            password: Plain text password
            
        Returns:
            Hashed password as string
        """
        # Generate salt and hash the password
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """
        Verify a password against its hash
        
        Args:
            plain_password: Plain text password to verify
            hashed_password: Stored hash to verify against
            
        Returns:
            True if password matches, False otherwise
        """
        return bcrypt.checkpw(
            plain_password.encode('utf-8'), 
            hashed_password.encode('utf-8')
        )


class JWTManager:
    """Utility class for JWT token operations"""
    
    @staticmethod
    def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """
        Create a JWT access token
        
        Args:
            data: Data to encode in the token
            expires_delta: Custom expiration time (optional)
            
        Returns:
            Encoded JWT token
        """
        to_encode = data.copy()
        
        # Set expiration time
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(
                minutes=settings.jwt.access_token_expire_minutes
            )
        
        to_encode.update({"exp": expire, "type": "access"})
        
        # Encode the token
        encoded_jwt = jwt.encode(
            to_encode, 
            settings.jwt.secret_key, 
            algorithm=settings.jwt.algorithm
        )
        
        return encoded_jwt
    
    @staticmethod
    def create_refresh_token(data: Dict[str, Any]) -> str:
        """
        Create a JWT refresh token
        
        Args:
            data: Data to encode in the token
            
        Returns:
            Encoded JWT refresh token
        """
        to_encode = data.copy()
        
        # Set expiration time for refresh token (longer)
        expire = datetime.utcnow() + timedelta(
            days=settings.jwt.refresh_token_expire_days
        )
        
        to_encode.update({"exp": expire, "type": "refresh"})
        
        # Encode the token
        encoded_jwt = jwt.encode(
            to_encode, 
            settings.jwt.secret_key, 
            algorithm=settings.jwt.algorithm
        )
        
        return encoded_jwt
    
    @staticmethod
    def verify_token(token: str, token_type: str = "access") -> Optional[Dict[str, Any]]:
        """
        Verify and decode a JWT token
        
        Args:
            token: JWT token to verify
            token_type: Expected token type ("access" or "refresh")
            
        Returns:
            Decoded token data if valid, None otherwise
        """
        try:
            # Decode the token
            payload = jwt.decode(
                token, 
                settings.jwt.secret_key, 
                algorithms=[settings.jwt.algorithm]
            )
            
            # Verify token type
            if payload.get("type") != token_type:
                return None
                
            return payload
            
        except JWTError:
            return None
    
    @staticmethod
    def get_user_id_from_token(token: str) -> Optional[int]:
        """
        Extract user ID from JWT token
        
        Args:
            token: JWT token
            
        Returns:
            User ID if token is valid, None otherwise
        """
        payload = JWTManager.verify_token(token, "access")
        if payload:
            return payload.get("sub")
        return None


# Create utility instances
password_manager = PasswordManager()
jwt_manager = JWTManager()