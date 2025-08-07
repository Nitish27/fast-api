"""
Base seeder class
"""

import random
from abc import ABC, abstractmethod
from typing import Any, List
from faker import Faker
from sqlalchemy.orm import Session

from ..core.database import SessionLocal


class BaseSeeder(ABC):
    """Base class for all seeders"""
    
    def __init__(self, locale: str = "en_US", seed: int = None):
        """Initialize the seeder with Faker instance"""
        self.fake = Faker(locale)
        if seed:
            Faker.seed(seed)
            random.seed(seed)
        
        self.db: Session = None
    
    def get_db(self) -> Session:
        """Get database session"""
        if not self.db:
            self.db = SessionLocal()
        return self.db
    
    def close_db(self):
        """Close database session"""
        if self.db:
            self.db.close()
            self.db = None
    
    @abstractmethod
    def seed(self, count: int = 10) -> List[Any]:
        """Seed data - to be implemented by subclasses"""
        pass
    
    def run(self, count: int = 10, verbose: bool = True) -> List[Any]:
        """Run the seeder"""
        try:
            if verbose:
                print(f"🌱 Seeding {count} {self.__class__.__name__.replace('Seeder', '').lower()}s...")
            
            results = self.seed(count)
            
            if verbose:
                print(f"✅ Successfully seeded {len(results)} records")
            
            return results
            
        except Exception as e:
            if verbose:
                print(f"❌ Error seeding data: {e}")
            raise
        finally:
            self.close_db()
    
    def clear_existing(self, model_class) -> int:
        """Clear existing data for a model"""
        db = self.get_db()
        count = db.query(model_class).count()
        db.query(model_class).delete()
        db.commit()
        return count