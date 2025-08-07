#!/usr/bin/env python3
"""
Recreate database tables with updated schema
This will drop existing tables and recreate them with the new schema
"""

import sys
from sqlalchemy import text
from app.core.database import engine, SessionLocal
from app.models import Base


def recreate_tables():
    """Drop and recreate all tables"""
    try:
        print("🗑️  Dropping existing tables...")
        
        # Drop tables in correct order (reverse dependency order)
        with engine.connect() as conn:
            conn.execute(text("DROP TABLE IF EXISTS items CASCADE"))
            conn.execute(text("DROP TABLE IF EXISTS users CASCADE"))
            conn.commit()
        
        print("✅ Tables dropped successfully")
        
        print("🏗️  Creating tables with updated schema...")
        Base.metadata.create_all(bind=engine)
        print("✅ Tables created successfully with updated_at on creation!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error recreating tables: {e}")
        return False


def test_updated_at():
    """Test that updated_at is set on creation"""
    print("\n🧪 Testing updated_at behavior...")
    
    try:
        from app.services.user_service import user_service
        from app.services.item_service import item_service
        from app.schemas.user import UserCreate
        from app.schemas.item import ItemCreate
        
        db = SessionLocal()
        
        # Test user creation
        user_data = UserCreate(
            email="test@example.com",
            username="testuser",
            full_name="Test User"
        )
        user = user_service.create_user(db=db, user_in=user_data)
        
        print(f"✅ User created:")
        print(f"   created_at: {user.created_at}")
        print(f"   updated_at: {user.updated_at}")
        
        # Test item creation
        item_data = ItemCreate(
            title="Test Item",
            description="This is a test item",
            price=1999
        )
        item = item_service.create(db=db, obj_in=item_data)
        
        print(f"✅ Item created:")
        print(f"   created_at: {item.created_at}")
        print(f"   updated_at: {item.updated_at}")
        
        # Verify both timestamps are set
        if user.updated_at and item.updated_at:
            print("🎉 SUCCESS: updated_at is now set on creation!")
        else:
            print("❌ FAILED: updated_at is still null on creation")
        
        db.close()
        
    except Exception as e:
        print(f"❌ Test failed: {e}")


if __name__ == "__main__":
    print("🔄 Recreating database tables with updated schema...")
    
    if recreate_tables():
        test_updated_at()
        print("\n✅ Database tables updated successfully!")
        print("💡 You can now run 'python seed_data.py --small' to populate with new data")
    else:
        print("\n❌ Failed to recreate tables")
        sys.exit(1)