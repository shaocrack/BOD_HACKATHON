"""
Mock Database - Simulated database for hackathon demo
Stores users, products, and sales data in memory
Enhanced with stock, offers, and 50+ products
"""

from datetime import datetime, timedelta
import random

# Mock Users Database
USERS = {
    "admin": {
        "id": "admin",
        "username": "admin",
        "password": "admin123",
        "email": "admin@smartshop.com",
        "role": "admin",
        "name": "Admin User",
        "created_at": "2026-01-01",
        "status": "active",
        "joined_date": "2026-01-01"
    },
    "shao": {
        "id": "shao",
        "username": "shao",
        "password": "shao123",
        "email": "shao@smartshop.com",
        "role": "seller",
        "name": "Shao",
        "created_at": "2026-01-15",
        "status": "active",
        "joined_date": "2026-01-15"
    },
    "seller1": {
        "id": "seller1",
        "username": "seller1",
        "password": "seller123",
        "email": "seller1@smartshop.com",
        "role": "seller",
        "name": "John Seller",
        "created_at": "2026-02-01",
        "status": "active",
        "joined_date": "2026-02-01"
    },
    "seller2": {
        "id": "seller2",
        "username": "seller2",
        "password": "seller123",
        "email": "seller2@smartshop.com",
        "role": "seller",
        "name": "Jane Seller",
        "created_at": "2026-02-15",
        "status": "active",
        "joined_date": "2026-02-15"
    },
    "buyer1": {
        "id": "buyer1",
        "username": "buyer1",
        "password": "buyer123",
        "email": "buyer1@smartshop.com",
        "role": "buyer",
        "name": "Mike Buyer",
        "created_at": "2026-03-01",
        "status": "active",
        "joined_date": "2026-03-01"
    },
    "buyer2": {
        "id": "buyer2",
        "username": "buyer2",
        "password": "buyer123",
        "email": "buyer2@smartshop.com",
        "role": "buyer",
        "name": "Sarah Buyer",
        "created_at": "2026-03-15",
        "status": "active",
        "joined_date": "2026-03-15"
    }
}

# Mock Products Database with stock and offers
PRODUCTS = []
product_id_counter = 1

# Comprehensive product catalog (50+ products)
ALL_PRODUCTS = [
    # Electronics (15 products)
    ("iPhone 15 Pro", 999.99, "Electronics", "Latest Apple smartphone with A17 chip", "https://images.unsplash.com/photo-1592286927505-c0d6c9c24e5e?w=400", 45, 0, "shao"),
    ("Samsung Galaxy S24", 899.99, "Electronics", "Flagship Android phone", "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=400", 38, 10, "shao"),
    ("MacBook Pro M3", 1999.99, "Electronics", "Professional laptop for creators", "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400", 22, 0, "seller1"),
    ("Dell XPS 15", 1499.99, "Electronics", "Premium Windows laptop", "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=400", 18, 15, "seller1"),
    ("iPad Air", 599.99, "Electronics", "Versatile tablet for work and play", "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400", 55, 0, "shao"),
    ("Sony WH-1000XM5", 349.99, "Electronics", "Premium noise-cancelling headphones", "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400", 67, 20, "seller1"),
    ("AirPods Pro", 249.99, "Electronics", "Apple wireless earbuds", "https://images.unsplash.com/photo-1606841837239-c5a1a4a07af7?w=400", 120, 0, "shao"),
    ("Samsung 4K TV 55", 799.99, "Electronics", "Smart TV with HDR", "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=400", 15, 25, "seller2"),
    ("PlayStation 5", 499.99, "Electronics", "Next-gen gaming console", "https://images.unsplash.com/photo-1606813907291-d86efa9b94db?w=400", 8, 0, "seller2"),
    ("Nintendo Switch OLED", 349.99, "Electronics", "Portable gaming system", "https://images.unsplash.com/photo-1578303512597-81e6cc155b3e?w=400", 42, 0, "shao"),
    ("Canon EOS R6", 2499.99, "Electronics", "Professional mirrorless camera", "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=400", 12, 0, "seller1"),
    ("DJI Mini 3 Pro", 759.99, "Electronics", "Compact drone with 4K camera", "https://images.unsplash.com/photo-1473968512647-3e447244af8f?w=400", 25, 10, "seller2"),
    ("Apple Watch Series 9", 399.99, "Electronics", "Advanced smartwatch", "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400", 78, 0, "shao"),
    ("Kindle Paperwhite", 139.99, "Electronics", "E-reader with adjustable light", "https://images.unsplash.com/photo-1592496431122-2349e0fbc666?w=400", 95, 15, "seller1"),
    ("Logitech MX Master 3", 99.99, "Electronics", "Ergonomic wireless mouse", "https://images.unsplash.com/photo-1527814050087-3793815479db?w=400", 145, 0, "seller2"),
    
    # Clothing (12 products)
    ("Nike Air Max 270", 150.00, "Clothing", "Comfortable running shoes", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400", 88, 20, "seller1"),
    ("Adidas Ultraboost", 180.00, "Clothing", "Premium running shoes", "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=400", 65, 0, "seller2"),
    ("Levi's 501 Jeans", 69.99, "Clothing", "Classic denim jeans", "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400", 120, 15, "shao"),
    ("North Face Jacket", 199.99, "Clothing", "Waterproof outdoor jacket", "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400", 45, 0, "seller1"),
    ("Ralph Lauren Polo", 89.99, "Clothing", "Classic polo shirt", "https://images.unsplash.com/photo-1586790170083-2f9ceadc732d?w=400", 95, 10, "seller2"),
    ("Calvin Klein Underwear Pack", 39.99, "Clothing", "3-pack premium underwear", "https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400", 200, 0, "shao"),
    ("Zara Dress", 59.99, "Clothing", "Elegant summer dress", "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=400", 75, 25, "seller1"),
    ("H&M T-Shirt Pack", 29.99, "Clothing", "5-pack basic t-shirts", "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400", 180, 0, "seller2"),
    ("Timberland Boots", 189.99, "Clothing", "Durable work boots", "https://images.unsplash.com/photo-1520639888713-7851133b1ed0?w=400", 55, 15, "shao"),
    ("Ray-Ban Sunglasses", 159.99, "Clothing", "Classic aviator sunglasses", "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=400", 110, 0, "seller1"),
    ("Casio Watch", 49.99, "Clothing", "Digital sports watch", "https://images.unsplash.com/photo-1523170335258-f5ed11844a49?w=400", 145, 20, "seller2"),
    ("Leather Belt", 34.99, "Clothing", "Genuine leather belt", "https://images.unsplash.com/photo-1624222247344-550fb60583bb?w=400", 165, 0, "shao"),
    
    # Home & Kitchen (12 products)
    ("Dyson V15 Vacuum", 649.99, "Home", "Powerful cordless vacuum", "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=400", 28, 10, "seller1"),
    ("KitchenAid Mixer", 379.99, "Home", "Professional stand mixer", "https://images.unsplash.com/photo-1578643463396-0997cb5328c1?w=400", 35, 0, "seller2"),
    ("Nespresso Machine", 199.99, "Home", "Espresso coffee maker", "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=400", 52, 15, "shao"),
    ("Instant Pot", 89.99, "Home", "Multi-function pressure cooker", "https://images.unsplash.com/photo-1585515320310-259814833e62?w=400", 78, 20, "seller1"),
    ("Philips Air Fryer", 129.99, "Home", "Healthy oil-free fryer", "https://images.unsplash.com/photo-1585515320310-259814833e62?w=400", 65, 0, "seller2"),
    ("iRobot Roomba", 399.99, "Home", "Smart robot vacuum", "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=400", 22, 25, "shao"),
    ("Bed Sheet Set", 49.99, "Home", "Egyptian cotton sheets", "https://images.unsplash.com/photo-1631049307264-da0ec9d70304?w=400", 95, 0, "seller1"),
    ("Memory Foam Pillow", 39.99, "Home", "Ergonomic neck support", "https://images.unsplash.com/photo-1584100936595-c0654b55a2e2?w=400", 125, 15, "seller2"),
    ("LED Desk Lamp", 44.99, "Home", "Adjustable brightness lamp", "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400", 88, 0, "shao"),
    ("Office Chair", 249.99, "Home", "Ergonomic mesh chair", "https://images.unsplash.com/photo-1580480055273-228ff5388ef8?w=400", 42, 20, "seller1"),
    ("Standing Desk", 399.99, "Home", "Electric height-adjustable desk", "https://images.unsplash.com/photo-1595515106969-1ce29566ff1c?w=400", 18, 0, "seller2"),
    ("Smart Thermostat", 179.99, "Home", "WiFi-enabled temperature control", "https://images.unsplash.com/photo-1545259741-2ea3ebf61fa3?w=400", 55, 10, "shao"),
    
    # Sports & Outdoors (8 products)
    ("Yoga Mat Premium", 49.99, "Sports", "Non-slip exercise mat", "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400", 145, 0, "seller1"),
    ("Dumbbells Set", 199.99, "Sports", "Adjustable weight set", "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=400", 35, 15, "seller2"),
    ("Treadmill", 899.99, "Sports", "Foldable home treadmill", "https://images.unsplash.com/photo-1538805060514-97d9cc17730c?w=400", 12, 20, "shao"),
    ("Bicycle Mountain", 599.99, "Sports", "21-speed mountain bike", "https://images.unsplash.com/photo-1576435728678-68d0fbf94e91?w=400", 22, 0, "seller1"),
    ("Tennis Racket", 129.99, "Sports", "Professional carbon racket", "https://images.unsplash.com/photo-1622163642998-1ea32b0bbc67?w=400", 48, 10, "seller2"),
    ("Soccer Ball", 29.99, "Sports", "Official size match ball", "https://images.unsplash.com/photo-1614632537423-1e6c2e7e0aab?w=400", 185, 0, "shao"),
    ("Camping Tent", 189.99, "Sports", "4-person waterproof tent", "https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?w=400", 28, 25, "seller1"),
    ("Hiking Backpack", 79.99, "Sports", "40L outdoor backpack", "https://images.unsplash.com/photo-1622260614927-9cf0f5c6e8f7?w=400", 65, 0, "seller2"),
    
    # Books & Media (5 products)
    ("Bestseller Novel", 24.99, "Books", "Top fiction of 2026", "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400", 220, 15, "shao"),
    ("Cookbook Collection", 39.99, "Books", "100 easy recipes", "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400", 95, 0, "seller1"),
    ("Self-Help Book", 19.99, "Books", "Personal development guide", "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400", 145, 20, "seller2"),
    ("Children's Book Set", 34.99, "Books", "10 illustrated stories", "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400", 88, 0, "shao"),
    ("Magazine Subscription", 49.99, "Books", "12-month digital access", "https://images.unsplash.com/photo-1505682634904-d7c8d95cdc50?w=400", 999, 10, "seller1"),
]

def init_products():
    """Initialize products with AI insights, stock, and offers"""
    global PRODUCTS, product_id_counter
    from ai_analyzer import analyze_product
    
    for name, price, category, description, image, stock, discount, seller_id in ALL_PRODUCTS:
        ai_insights = analyze_product(name, price, category, description)
        
        # Calculate discounted price if there's an offer
        original_price = price
        if discount > 0:
            price = round(price * (1 - discount/100), 2)
        
        PRODUCTS.append({
            "id": product_id_counter,
            "name": name,
            "price": price,
            "original_price": original_price if discount > 0 else None,
            "discount": discount,
            "category": category,
            "description": description,
            "image": image,
            "stock": stock,
            "seller_id": seller_id,
            "seller_name": USERS[seller_id]["name"],
            "created_at": (datetime.now() - timedelta(days=random.randint(1, 90))).isoformat(),
            "ai_insights": ai_insights,
            "on_sale": discount > 0,
            "low_stock": stock < 30
        })
        product_id_counter += 1

# Mock Sales Database
SALES = []

def generate_mock_sales():
    """Generate mock sales data for analytics"""
    global SALES
    sale_id = 1
    
    # Generate 200 mock sales over the last 60 days
    for _ in range(200):
        product = random.choice(PRODUCTS)
        days_ago = random.randint(0, 60)
        sale_date = datetime.now() - timedelta(days=days_ago)
        
        SALES.append({
            "id": sale_id,
            "product_id": product["id"],
            "product_name": product["name"],
            "seller_id": product["seller_id"],
            "seller_name": product["seller_name"],
            "buyer_id": random.choice(["buyer1", "buyer2", "shao"]),
            "amount": product["price"],
            "category": product["category"],
            "date": sale_date.isoformat(),
            "status": "completed"
        })
        sale_id += 1

# Authentication functions
def authenticate_user(username, password):
    """Authenticate user credentials"""
    user = USERS.get(username)
    if user and user["password"] == password:
        return {k: v for k, v in user.items() if k != "password"}
    return None

def register_user(username, password, email, role="buyer"):
    """Register new user (mock)"""
    if username in USERS:
        return None, "Username already exists"
    
    user_id = f"user_{len(USERS) + 1}"
    USERS[username] = {
        "id": user_id,
        "username": username,
        "password": password,
        "email": email,
        "role": role,
        "name": username.capitalize(),
        "created_at": datetime.now().isoformat()
    }
    return {k: v for k, v in USERS[username].items() if k != "password"}, None

# Product functions
def get_products(seller_id=None, category=None, on_sale=None):
    """Get products with optional filters"""
    filtered = PRODUCTS
    
    if seller_id:
        filtered = [p for p in filtered if p["seller_id"] == seller_id]
    if category:
        filtered = [p for p in filtered if p["category"] == category]
    if on_sale is not None:
        filtered = [p for p in filtered if p["on_sale"] == on_sale]
    
    return filtered

def add_product(product_data, seller_id):
    """Add new product"""
    global product_id_counter
    from ai_analyzer import analyze_product
    
    ai_insights = analyze_product(
        product_data["name"],
        product_data["price"],
        product_data["category"],
        product_data.get("description", "")
    )
    
    new_product = {
        "id": product_id_counter,
        "name": product_data["name"],
        "price": product_data["price"],
        "original_price": None,
        "discount": 0,
        "category": product_data["category"],
        "description": product_data.get("description", ""),
        "image": product_data.get("image", ""),
        "stock": product_data.get("stock", 100),
        "seller_id": seller_id,
        "seller_name": USERS[seller_id]["name"],
        "created_at": datetime.now().isoformat(),
        "ai_insights": ai_insights,
        "on_sale": False,
        "low_stock": False
    }
    
    PRODUCTS.append(new_product)
    product_id_counter += 1
    return new_product

# Analytics functions
def get_sales_analytics(seller_id=None):
    """Get enhanced sales analytics"""
    filtered_sales = SALES if not seller_id else [s for s in SALES if s["seller_id"] == seller_id]
    
    if not filtered_sales:
        return {
            "total_sales": 0,
            "total_revenue": 0,
            "average_sale": 0,
            "by_category": {},
            "by_month": {},
            "top_products": [],
            "best_month": None,
            "profit_margin": 0,
            "growth_rate": 0
        }
    
    total_revenue = sum(s["amount"] for s in filtered_sales)
    average_sale = total_revenue / len(filtered_sales) if filtered_sales else 0
    
    # Sales by category
    by_category = {}
    for sale in filtered_sales:
        category = sale["category"]
        if category not in by_category:
            by_category[category] = {"count": 0, "revenue": 0}
        by_category[category]["count"] += 1
        by_category[category]["revenue"] += sale["amount"]
    
    # Sales by month (last 6 months)
    by_month = {}
    for i in range(6):
        month_date = datetime.now() - timedelta(days=30*i)
        month_key = month_date.strftime("%Y-%m")
        month_name = month_date.strftime("%B %Y")
        
        month_sales = [s for s in filtered_sales if s["date"].startswith(month_key)]
        month_revenue = sum(s["amount"] for s in month_sales)
        
        by_month[month_name] = {
            "sales": len(month_sales),
            "revenue": round(month_revenue, 2)
        }
    
    best_month = max(by_month.items(), key=lambda x: x[1]["revenue"]) if by_month else None
    
    # Top products
    product_sales = {}
    for sale in filtered_sales:
        product_id = sale["product_id"]
        if product_id not in product_sales:
            product_sales[product_id] = {
                "name": sale["product_name"],
                "revenue": 0,
                "sales_count": 0
            }
        product_sales[product_id]["revenue"] += sale["amount"]
        product_sales[product_id]["sales_count"] += 1
    
    top_products = sorted(product_sales.items(), key=lambda x: x[1]["revenue"], reverse=True)[:5]
    
    profit_margin = round(total_revenue * 0.30, 2)
    
    months = list(by_month.values())
    if len(months) >= 2:
        current_month = months[0]["revenue"]
        previous_month = months[1]["revenue"]
        growth_rate = round(((current_month - previous_month) / previous_month * 100) if previous_month > 0 else 0, 1)
    else:
        growth_rate = 0
    
    return {
        "total_sales": len(filtered_sales),
        "total_revenue": round(total_revenue, 2),
        "average_sale": round(average_sale, 2),
        "by_category": by_category,
        "by_month": by_month,
        "top_products": [{"id": k, **v} for k, v in top_products],
        "best_month": {"month": best_month[0], "revenue": best_month[1]["revenue"]} if best_month else None,
        "profit_margin": profit_margin,
        "growth_rate": growth_rate
    }

def get_user_stats():
    """Get user statistics (admin only)"""
    return {
        "total_users": len(USERS),
        "sellers": len([u for u in USERS.values() if u["role"] == "seller"]),
        "buyers": len([u for u in USERS.values() if u["role"] == "buyer"]),
        "admins": len([u for u in USERS.values() if u["role"] == "admin"])
    }

def get_categories():
    """Get all product categories"""
    categories = list(set(p["category"] for p in PRODUCTS))
    return sorted(categories)

def get_featured_products():
    """Get featured products (on sale or popular)"""
    on_sale = [p for p in PRODUCTS if p["on_sale"]]
    low_stock = [p for p in PRODUCTS if p["low_stock"]]
    return {
        "on_sale": on_sale[:8],
        "low_stock": low_stock[:6],
        "new_arrivals": PRODUCTS[-8:]
    }

# Initialize data
init_products()
generate_mock_sales()

print("Enhanced mock database initialized:")
print(f"   - {len(USERS)} users (including shao)")
print(f"   - {len(PRODUCTS)} products with stock and offers")
print(f"   - {len(SALES)} sales records")
print(f"   - {len(get_categories())} categories")

# Made with Bob
