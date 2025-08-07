#!/usr/bin/env python3
"""
Demo script to showcase the data seeder functionality
"""

import time
import requests
from seed_data import seed_all


def print_separator(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)


def demo_api_call(url, description):
    """Make API call and display results"""
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ {description}")
            if isinstance(data, list):
                print(f"   📊 Found {len(data)} items")
                if data:
                    print(f"   🔍 Sample: {data[0].get('title') or data[0].get('username', 'N/A')}")
            elif isinstance(data, dict):
                print(f"   📊 Data: {data}")
        else:
            print(f"❌ {description} - Status: {response.status_code}")
    except Exception as e:
        print(f"❌ {description} - Error: {e}")


def main():
    print_separator("FastAPI CRUD Seeder Demo")
    
    print("🚀 This demo will:")
    print("   1. Clear existing data")
    print("   2. Seed database with sample data")
    print("   3. Test the API endpoints")
    print("   4. Show various queries and filters")
    
    input("\n👆 Press Enter to continue or Ctrl+C to cancel...")
    
    # Step 1: Seed data
    print_separator("Step 1: Seeding Database")
    seed_all(
        user_count=20,
        item_count=50,
        clear_existing=True,
        include_demo=True,
        verbose=True
    )
    
    # Wait a moment for server to be ready
    print("\n⏳ Waiting for server to be ready...")
    time.sleep(2)
    
    base_url = "http://localhost:8000/api/v1"
    
    # Step 2: Test basic endpoints
    print_separator("Step 2: Testing Basic Endpoints")
    demo_api_call(f"{base_url}/stats", "Application Statistics")
    demo_api_call(f"{base_url}/users/?limit=3", "First 3 Users")
    demo_api_call(f"{base_url}/items/?limit=3", "First 3 Items")
    
    # Step 3: Test filters and search
    print_separator("Step 3: Testing Filters & Search")
    demo_api_call(f"{base_url}/users/?active_only=true&limit=5", "Active Users Only")
    demo_api_call(f"{base_url}/items/?is_available=true&limit=5", "Available Items")
    demo_api_call(f"{base_url}/items/?min_price=5000&max_price=50000", "Items $50-$500")
    demo_api_call(f"{base_url}/items/search?q=laptop", "Search for 'laptop'")
    demo_api_call(f"{base_url}/items/search?q=book", "Search for 'book'")
    
    # Step 4: Test specific users
    print_separator("Step 4: Testing Demo Users")
    demo_api_call(f"{base_url}/users/email/admin@example.com", "Admin User")
    demo_api_call(f"{base_url}/users/username/john.doe", "John Doe User")
    
    print_separator("Demo Completed!")
    print("🎉 The FastAPI CRUD application with seeded data is ready!")
    print("📖 Visit http://localhost:8000/docs for interactive API documentation")
    print("🔍 Visit http://localhost:8000/api/v1/stats to see live statistics")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Demo cancelled by user")
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        print("Make sure the FastAPI server is running on http://localhost:8000")