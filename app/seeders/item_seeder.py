"""
Item data seeder
"""

import random
from typing import List

from .base import BaseSeeder
from ..models.item import Item
from ..services.item_service import item_service
from ..schemas.item import ItemCreate


class ItemSeeder(BaseSeeder):
    """Seeder for Item model"""
    
    def __init__(self, locale: str = "en_US", seed: int = None):
        super().__init__(locale, seed)
        
        # Product categories and their typical items
        self.categories = {
            "Electronics": [
                "Laptop", "Smartphone", "Tablet", "Headphones", "Smart Watch",
                "Gaming Console", "Monitor", "Keyboard", "Mouse", "Speaker",
                "Camera", "Drone", "TV", "Router", "Hard Drive"
            ],
            "Clothing": [
                "T-Shirt", "Jeans", "Dress", "Jacket", "Sneakers",
                "Boots", "Hat", "Gloves", "Scarf", "Sweater",
                "Shorts", "Skirt", "Blazer", "Coat", "Sandals"
            ],
            "Home & Garden": [
                "Coffee Maker", "Blender", "Vacuum Cleaner", "Air Purifier", "Lamp",
                "Plant Pot", "Garden Tools", "Cushion", "Blanket", "Candle",
                "Picture Frame", "Storage Box", "Desk", "Chair", "Bookshelf"
            ],
            "Sports & Outdoors": [
                "Running Shoes", "Yoga Mat", "Dumbbell", "Bicycle", "Tent",
                "Sleeping Bag", "Backpack", "Water Bottle", "Fitness Tracker", "Golf Club",
                "Soccer Ball", "Basketball", "Tennis Racket", "Skateboard", "Hiking Boots"
            ],
            "Books & Media": [
                "Fiction Novel", "Cookbook", "Biography", "Self-Help Book", "Art Book",
                "DVD", "Board Game", "Puzzle", "Magazine", "Comic Book",
                "Audio Book", "Music Album", "Video Game", "Educational Book", "Travel Guide"
            ]
        }
        
        # Adjectives to make items more interesting
        self.adjectives = [
            "Premium", "Professional", "Deluxe", "Compact", "Wireless",
            "Smart", "Eco-Friendly", "Vintage", "Modern", "Classic",
            "Ultra", "High-Performance", "Portable", "Durable", "Stylish"
        ]
        
        # Brands for different categories
        self.brands = {
            "Electronics": ["TechCorp", "DigitalPro", "SmartTech", "InnovateTech", "FutureTech"],
            "Clothing": ["StyleWear", "FashionForward", "ComfortFit", "TrendyWear", "ClassicStyle"],
            "Home & Garden": ["HomeEssentials", "GardenPro", "ComfortHome", "StyleLiving", "EcoHome"],
            "Sports & Outdoors": ["ActiveGear", "SportsPro", "AdventureMax", "FitLife", "OutdoorTech"],
            "Books & Media": ["BookWorld", "MediaPlus", "KnowledgeHub", "EntertainPro", "LearnMore"]
        }
    
    def seed(self, count: int = 10) -> List[Item]:
        """Create fake items"""
        db = self.get_db()
        items = []
        
        for _ in range(count):
            try:
                # Choose random category and item
                category = random.choice(list(self.categories.keys()))
                base_item = random.choice(self.categories[category])
                
                # Generate item details
                item_data = self._generate_item_data(category, base_item)
                
                # Create item using service
                item = item_service.create(db=db, obj_in=item_data)
                items.append(item)
                
            except Exception as e:
                print(f"⚠️  Error creating item: {e}")
                continue
        
        return items
    
    def _generate_item_data(self, category: str, base_item: str) -> ItemCreate:
        """Generate realistic item data"""
        # Add adjective occasionally
        if random.random() < 0.4:  # 40% chance
            adjective = random.choice(self.adjectives)
            title = f"{adjective} {base_item}"
        else:
            title = base_item
        
        # Add brand occasionally
        if random.random() < 0.3:  # 30% chance
            brand = random.choice(self.brands[category])
            title = f"{brand} {title}"
        
        # Generate description
        description = self._generate_description(category, base_item)
        
        # Generate price based on category
        price = self._generate_price(category)
        
        # Random availability (85% available)
        is_available = random.choice([True] * 17 + [False] * 3)
        
        return ItemCreate(
            title=title,
            description=description,
            price=price,
            is_available=is_available
        )
    
    def _generate_description(self, category: str, base_item: str) -> str:
        """Generate realistic item description"""
        descriptions = {
            "Electronics": [
                f"High-quality {base_item.lower()} with latest technology and premium features.",
                f"State-of-the-art {base_item.lower()} designed for performance and reliability.",
                f"Advanced {base_item.lower()} with cutting-edge features and sleek design.",
                f"Professional-grade {base_item.lower()} perfect for work and entertainment."
            ],
            "Clothing": [
                f"Comfortable and stylish {base_item.lower()} made from premium materials.",
                f"Trendy {base_item.lower()} perfect for any occasion and season.",
                f"High-quality {base_item.lower()} with excellent fit and durability.",
                f"Fashion-forward {base_item.lower()} that combines style and comfort."
            ],
            "Home & Garden": [
                f"Essential {base_item.lower()} to enhance your home and lifestyle.",
                f"Practical {base_item.lower()} designed for modern living spaces.",
                f"Quality {base_item.lower()} that adds functionality and style to your home.",
                f"Durable {base_item.lower()} perfect for everyday use and long-lasting performance."
            ],
            "Sports & Outdoors": [
                f"Professional {base_item.lower()} designed for active lifestyle and peak performance.",
                f"High-performance {base_item.lower()} suitable for all skill levels and activities.",
                f"Durable {base_item.lower()} built to withstand intensive use and outdoor conditions.",
                f"Quality {base_item.lower()} that enhances your fitness and outdoor adventures."
            ],
            "Books & Media": [
                f"Engaging {base_item.lower()} that provides entertainment and knowledge.",
                f"Popular {base_item.lower()} perfect for leisure time and learning.",
                f"Quality {base_item.lower()} that offers hours of enjoyment and insight.",
                f"Acclaimed {base_item.lower()} that has received excellent reviews and ratings."
            ]
        }
        
        base_description = random.choice(descriptions[category])
        
        # Add additional details occasionally
        additional_details = [
            " Features include premium construction and attention to detail.",
            " Comes with manufacturer warranty and customer support.",
            " Highly rated by customers and industry experts.",
            " Perfect gift for friends, family, or yourself.",
            " Limited stock available - order now while supplies last!"
        ]
        
        if random.random() < 0.6:  # 60% chance to add extra detail
            base_description += random.choice(additional_details)
        
        return base_description
    
    def _generate_price(self, category: str) -> int:
        """Generate realistic prices in cents based on category"""
        price_ranges = {
            "Electronics": (2999, 199999),    # $29.99 - $1,999.99
            "Clothing": (1999, 19999),        # $19.99 - $199.99
            "Home & Garden": (999, 49999),    # $9.99 - $499.99
            "Sports & Outdoors": (1499, 29999), # $14.99 - $299.99
            "Books & Media": (599, 5999)      # $5.99 - $59.99
        }
        
        min_price, max_price = price_ranges[category]
        
        # Generate price with some common endings (.99, .95, .50, .00)
        base_price = random.randint(min_price // 100, max_price // 100) * 100
        
        endings = [99, 95, 50, 0]
        ending = random.choice(endings)
        
        return base_price + ending
    
    def seed_demo_items(self) -> List[Item]:
        """Create specific demo items"""
        db = self.get_db()
        demo_items_data = [
            {
                "title": "MacBook Pro 16-inch",
                "description": "Professional laptop with M2 Pro chip, 16GB RAM, and 512GB SSD. Perfect for development and creative work.",
                "price": 249900,  # $2499.00
                "is_available": True
            },
            {
                "title": "Wireless Bluetooth Headphones",
                "description": "Premium noise-cancelling headphones with 30-hour battery life and superior sound quality.",
                "price": 19999,   # $199.99
                "is_available": True
            },
            {
                "title": "Ergonomic Office Chair",
                "description": "Comfortable office chair with lumbar support, adjustable height, and breathable mesh back.",
                "price": 29999,   # $299.99
                "is_available": False
            },
            {
                "title": "4K Webcam",
                "description": "Ultra HD webcam with auto-focus and built-in microphone, perfect for video calls and streaming.",
                "price": 12999,   # $129.99
                "is_available": True
            },
            {
                "title": "Python Programming Book",
                "description": "Comprehensive guide to Python programming with practical examples and exercises.",
                "price": 4999,    # $49.99
                "is_available": True
            }
        ]
        
        items = []
        for item_data in demo_items_data:
            try:
                item_create = ItemCreate(**item_data)
                item = item_service.create(db=db, obj_in=item_create)
                items.append(item)
            except Exception as e:
                print(f"⚠️  Error creating demo item: {e}")
                continue
        
        return items