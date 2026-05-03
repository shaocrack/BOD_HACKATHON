"""
Simple Ecommerce API - Hackathon MVP
A minimal Flask backend with in-memory storage for rapid development
Enhanced with AI-powered product analysis
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
from ai_analyzer import analyze_product, ai_analyzer

# Initialize Flask app
app = Flask(__name__, static_folder='.')
CORS(app)  # Enable CORS for frontend communication

# In-memory storage for products
products = []
next_id = 1


class Product:
    """
    Simple Product model
    Attributes:
        id: Unique identifier (auto-generated)
        name: Product name
        price: Product price (float)
        category: Product category
        description: Optional product description
        created_at: Timestamp of creation
    """
    def __init__(self, name, price, category, description="", image="", ai_insights=None):
        global next_id
        self.id = next_id
        next_id += 1
        self.name = name
        self.price = float(price)
        self.category = category
        self.description = description
        self.image = image  # Product image URL
        self.created_at = datetime.now().isoformat()
        self.ai_insights = ai_insights  # Store AI-generated insights
    
    def to_dict(self):
        """Convert product to dictionary for JSON serialization"""
        result = {
            'id': self.id,
            'name': self.name,
            'price': self.price,
            'category': self.category,
            'description': self.description,
            'image': self.image,
            'created_at': self.created_at
        }
        
        # Include AI insights if available
        if self.ai_insights:
            result['ai_insights'] = self.ai_insights
        
        return result


def init_sample_data():
    """Initialize with sample products for demo purposes (with AI insights)"""
    sample_data = [
        ("Premium Wireless Headphones", 149.99, "Electronics", "Noise-cancelling Bluetooth headphones with 30-hour battery life", "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400"),
        ("Smart Fitness Watch", 299.99, "Electronics", "Track your health with heart rate monitor, GPS, and sleep tracking", "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400"),
        ("Ergonomic Office Chair", 349.99, "Home", "Premium mesh back chair with lumbar support and adjustable armrests", "https://images.unsplash.com/photo-1580480055273-228ff5388ef8?w=400"),
        ("Bestseller Novel Collection", 24.99, "Books", "Top 5 bestselling novels of 2026 in one bundle", "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400"),
        ("Professional Running Shoes", 129.99, "Sports", "Lightweight running shoes with advanced cushioning technology", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400"),
        ("Wireless Gaming Mouse", 79.99, "Electronics", "RGB gaming mouse with 16000 DPI and programmable buttons", "https://images.unsplash.com/photo-1527814050087-3793815479db?w=400"),
        ("Cotton T-Shirt Pack", 39.99, "Clothing", "Pack of 3 premium cotton t-shirts in assorted colors", "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400"),
        ("Smart Home Speaker", 99.99, "Electronics", "Voice-controlled smart speaker with premium sound quality", "https://images.unsplash.com/photo-1589492477829-5e65395b66cc?w=400"),
        ("Yoga Mat Pro", 49.99, "Sports", "Extra-thick non-slip yoga mat with carrying strap", "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400"),
        ("Stainless Steel Water Bottle", 29.99, "Sports", "Insulated water bottle keeps drinks cold for 24 hours", "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400"),
        ("LED Desk Lamp", 44.99, "Home", "Adjustable LED lamp with USB charging port and touch control", "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400"),
        ("Leather Wallet", 59.99, "Clothing", "Genuine leather bifold wallet with RFID protection", "https://images.unsplash.com/photo-1627123424574-724758594e93?w=400")
    ]
    
    for name, price, category, description, image in sample_data:
        # Generate AI insights for each sample product
        ai_insights = analyze_product(name, price, category, description)
        
        # Create product with AI insights
        product = Product(name, price, category, description, image, ai_insights)
        products.append(product)


# API Routes

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')


@app.route('/<path:path>')
def serve_static(path):
    """Serve static files (CSS, JS, etc.)"""
    return send_from_directory('.', path)


@app.route('/api/products', methods=['GET'])
def get_products():
    """
    GET /api/products
    Returns all products as JSON array
    Optional query parameter: category (filter by category)
    """
    category_filter = request.args.get('category')
    
    if category_filter:
        filtered = [p.to_dict() for p in products if p.category.lower() == category_filter.lower()]
        return jsonify(filtered), 200
    
    return jsonify([p.to_dict() for p in products]), 200


@app.route('/api/products', methods=['POST'])
def add_product():
    """
    POST /api/products
    Add a new product
    Request body (JSON):
        {
            "name": "Product Name",
            "price": 99.99,
            "category": "Category",
            "description": "Optional description"
        }
    Returns: Created product with 201 status
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        required_fields = ['name', 'price', 'category']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Validate price is a number
        try:
            price = float(data['price'])
            if price <= 0:
                return jsonify({'error': 'Price must be greater than 0'}), 400
        except (ValueError, TypeError):
            return jsonify({'error': 'Invalid price format'}), 400
        
        # Generate AI insights for the product
        ai_insights = analyze_product(
            name=data['name'],
            price=price,
            category=data['category'],
            description=data.get('description', '')
        )
        
        # Create new product with AI insights
        new_product = Product(
            name=data['name'],
            price=price,
            category=data['category'],
            description=data.get('description', ''),
            image=data.get('image', ''),
            ai_insights=ai_insights
        )
        
        products.append(new_product)
        
        return jsonify(new_product.to_dict()), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """
    GET /api/products/<id>
    Get a specific product by ID
    """
    product = next((p for p in products if p.id == product_id), None)
    
    if product:
        return jsonify(product.to_dict()), 200
    
    return jsonify({'error': 'Product not found'}), 404


@app.route('/api/products/<int:product_id>/analyze', methods=['POST'])
def analyze_product_endpoint(product_id):
    """
    POST /api/products/<id>/analyze
    Generate or regenerate AI insights for a specific product
    """
    product = next((p for p in products if p.id == product_id), None)
    
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    
    try:
        # Generate fresh AI insights
        ai_insights = analyze_product(
            name=product.name,
            price=product.price,
            category=product.category,
            description=product.description
        )
        
        # Update product with new insights
        product.ai_insights = ai_insights
        
        return jsonify({
            'message': 'AI analysis completed',
            'product': product.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """
    GET /api/stats
    Get basic statistics about the products and AI analyzer
    """
    if not products:
        return jsonify({
            'total_products': 0,
            'categories': [],
            'total_value': 0,
            'ai_stats': ai_analyzer.get_stats()
        }), 200
    
    categories = list(set(p.category for p in products))
    total_value = sum(p.price for p in products)
    products_with_ai = sum(1 for p in products if p.ai_insights)
    
    return jsonify({
        'total_products': len(products),
        'categories': categories,
        'total_value': round(total_value, 2),
        'products_with_ai_insights': products_with_ai,
        'ai_stats': ai_analyzer.get_stats()
    }), 200


# Error handlers

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


# Application entry point

if __name__ == '__main__':
    # Initialize sample data
    init_sample_data()
    
    # Set UTF-8 encoding for Windows console
    import sys
    if sys.platform == 'win32':
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 60)
    print("🚀 AI-Powered Ecommerce API Server Starting...")
    print("=" * 60)
    print(f"📦 Loaded {len(products)} sample products with AI insights")
    print(f"🤖 AI Analyzer: {ai_analyzer.get_stats()['total_analyses']} analyses ready")
    print("🌐 Server running at: http://localhost:5000")
    print("\n📝 API Endpoints:")
    print("   GET  /api/products - List all products (with AI insights)")
    print("   POST /api/products - Add new product (auto-generates AI insights)")
    print("   GET  /api/products/<id> - Get specific product")
    print("   POST /api/products/<id>/analyze - Regenerate AI insights")
    print("   GET  /api/stats - Get statistics (including AI stats)")
    print("\n🤖 AI Features:")
    print("   ✓ Auto-generated product descriptions")
    print("   ✓ Smart pricing recommendations")
    print("   ✓ Demand prediction analysis")
    print("   ✓ Market position insights")
    print("   ✓ Intelligent product tags")
    print("=" * 60)
    
    # Run the Flask development server
    app.run(debug=True, host='0.0.0.0', port=5000)

# Made with Bob
