"""
Application configuration module
Centralized configuration management using Pydantic Settings
"""

import os
from typing import Optional, List
from pydantic_settings import BaseSettings
from pydantic import Field, ConfigDict


class DatabaseSettings(BaseSettings):
    """Database configuration settings"""
    model_config = ConfigDict(env_file=".env", case_sensitive=False, extra="ignore")
    
    connection: str = Field(default="pgsql", alias="DB_CONNECTION")
    host: str = Field(default="127.0.0.1", alias="DB_HOST")
    port: int = Field(default=5432, alias="DB_PORT")
    database: str = Field(default="testapi", alias="DB_DATABASE")
    username: str = Field(default="nitish", alias="DB_USERNAME")
    password: str = Field(default="", alias="DB_PASSWORD")
    
    @property
    def url(self) -> str:
        """Generate database URL"""
        return f"postgresql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
    
    @property
    def server_url(self) -> str:
        """Generate server URL (without database name)"""
        return f"postgresql://{self.username}:{self.password}@{self.host}:{self.port}/postgres"


class APISettings(BaseSettings):
    """API configuration settings"""
    model_config = ConfigDict(env_file=".env", case_sensitive=False, extra="ignore")
    
    title: str = "FastAPI CRUD Boilerplate"
    description: str = "A modular CRUD API built with FastAPI and PostgreSQL"
    version: str = "1.0.0"
    docs_url: str = "/docs"
    redoc_url: str = "/redoc"
    api_v1_prefix: str = "/api/v1"


class CORSSettings(BaseSettings):
    """CORS configuration settings"""
    model_config = ConfigDict(env_file=".env", case_sensitive=False, extra="ignore")
    
    allow_origins: List[str] = ["*"]  # Configure properly in production
    allow_credentials: bool = True
    allow_methods: List[str] = ["*"]
    allow_headers: List[str] = ["*"]


class JWTSettings(BaseSettings):
    """JWT authentication configuration settings"""
    model_config = ConfigDict(env_file=".env", case_sensitive=False, extra="ignore")
    
    secret_key: str = Field(default="your-super-secret-key-change-in-production", alias="JWT_SECRET_KEY")
    algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(default=30, alias="JWT_ACCESS_TOKEN_EXPIRE_MINUTES")
    refresh_token_expire_days: int = Field(default=7, alias="JWT_REFRESH_TOKEN_EXPIRE_DAYS")


class AppSettings(BaseSettings):
    """Main application settings"""
    model_config = ConfigDict(env_file=".env", case_sensitive=False, extra="ignore")
    
    # Environment
    environment: str = Field(default="development", alias="ENVIRONMENT")
    debug: bool = Field(default=True, alias="DEBUG")
    
    # Server
    host: str = Field(default="0.0.0.0", alias="HOST")
    port: int = Field(default=8000, alias="PORT")
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Initialize nested settings
        self.database = DatabaseSettings()
        self.api = APISettings()
        self.cors = CORSSettings()
        self.jwt = JWTSettings()
    
    # These will be set in __init__
    database: Optional[DatabaseSettings] = None
    api: Optional[APISettings] = None
    cors: Optional[CORSSettings] = None
    jwt: Optional[JWTSettings] = None


# Create settings instance
settings = AppSettings()