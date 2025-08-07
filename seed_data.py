#!/usr/bin/env python3
"""
Data seeding script for FastAPI CRUD boilerplate
Run this script to populate the database with fake data
"""

import sys
import argparse
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.seeders import UserSeeder, ItemSeeder
from app.models.user import User
from app.models.item import Item


def clear_data(db: Session, verbose: bool = True):
    """Clear existing data from database"""
    if verbose:
        print("🗑️  Clearing existing data...")
    
    # Get counts before deletion
    user_count = db.query(User).count()
    item_count = db.query(Item).count()
    
    # Clear data
    db.query(Item).delete()
    db.query(User).delete()
    db.commit()
    
    if verbose:
        print(f"   ✅ Cleared {user_count} users and {item_count} items")


def seed_users(count: int = 50, include_demo: bool = True, verbose: bool = True):
    """Seed user data"""
    user_seeder = UserSeeder()
    
    users = []
    
    # Create demo users first
    if include_demo:
        if verbose:
            print("👤 Creating demo users...")
        demo_users = user_seeder.seed_demo_users()
        admin_user = user_seeder.seed_admin_user()
        users.extend(demo_users)
        users.append(admin_user)
        if verbose:
            print(f"   ✅ Created {len(demo_users)} demo users + 1 admin user")
    
    # Create random users
    if count > 0:
        random_users = user_seeder.run(count=count, verbose=verbose)
        users.extend(random_users)
    
    return users


def seed_items(count: int = 100, include_demo: bool = True, verbose: bool = True):
    """Seed item data"""
    item_seeder = ItemSeeder()
    
    items = []
    
    # Create demo items first
    if include_demo:
        if verbose:
            print("📦 Creating demo items...")
        demo_items = item_seeder.seed_demo_items()
        items.extend(demo_items)
        if verbose:
            print(f"   ✅ Created {len(demo_items)} demo items")
    
    # Create random items
    if count > 0:
        random_items = item_seeder.run(count=count, verbose=verbose)
        items.extend(random_items)
    
    return items


def seed_all(user_count: int = 50, item_count: int = 100, clear_existing: bool = False, 
             include_demo: bool = True, verbose: bool = True):
    """Seed all data"""
    db = SessionLocal()
    
    try:
        if clear_existing:
            clear_data(db, verbose)
        
        if verbose:
            print(f"🌱 Starting data seeding...")
            print(f"   Users to create: {user_count + (4 if include_demo else 0)}")
            print(f"   Items to create: {item_count + (5 if include_demo else 0)}")
            print()
        
        # Seed users
        users = seed_users(user_count, include_demo, verbose)
        
        # Seed items  
        items = seed_items(item_count, include_demo, verbose)
        
        if verbose:
            print()
            print("🎉 Data seeding completed successfully!")
            print(f"   Total users created: {len(users)}")
            print(f"   Total items created: {len(items)}")
        
        return {"users": users, "items": items}
        
    except Exception as e:
        print(f"❌ Error during seeding: {e}")
        sys.exit(1)
    finally:
        db.close()


def main():
    """Main function with command line arguments"""
    parser = argparse.ArgumentParser(description="Seed database with fake data")
    
    parser.add_argument("--users", "-u", type=int, default=50, 
                       help="Number of random users to create (default: 50)")
    parser.add_argument("--items", "-i", type=int, default=100,
                       help="Number of random items to create (default: 100)")
    parser.add_argument("--clear", "-c", action="store_true",
                       help="Clear existing data before seeding")
    parser.add_argument("--no-demo", action="store_true",
                       help="Skip creating demo data")
    parser.add_argument("--quiet", "-q", action="store_true",
                       help="Run in quiet mode (less output)")
    
    # Preset options
    parser.add_argument("--small", action="store_true",
                       help="Create small dataset (10 users, 25 items)")
    parser.add_argument("--large", action="store_true", 
                       help="Create large dataset (200 users, 500 items)")
    
    args = parser.parse_args()
    
    # Handle presets
    if args.small:
        user_count, item_count = 10, 25
    elif args.large:
        user_count, item_count = 200, 500
    else:
        user_count, item_count = args.users, args.items
    
    # Run seeding
    seed_all(
        user_count=user_count,
        item_count=item_count,
        clear_existing=args.clear,
        include_demo=not args.no_demo,
        verbose=not args.quiet
    )


if __name__ == "__main__":
    main()