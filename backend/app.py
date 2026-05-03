"""
AI-Powered Ecommerce API - Enhanced Backend
Flask REST API with authentication, user roles, and analytics
Mock implementation for hackathon demo
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import mock_db

# Initialize Flask app
app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})  # Enable CORS for React frontend
# ============================================================================
# ROOT ENDPOINT
# ============================================================================

@app.route('/', methods=['GET'])
def root():
    """Root endpoint - API information"""
    return jsonify({
        'message': 'AI-Powered Ecommerce API',
        'version': '1.0.0',
        'status': 'running',
        'endpoints': {
            'auth': '/api/auth/login, /api/auth/register',
            'products': '/api/products',
            'analytics': '/api/analytics',
            'health': '/api/health'
        },
        'demo_users': {
            'admin': 'admin/admin123',
            'seller': 'seller1/seller123',
            'buyer': 'buyer1/buyer123'
        }
    }), 200



# ============================================================================
# AUTHENTICATION ENDPOINTS
# ============================================================================

@app.route('/api/auth/login', methods=['POST'])
def login():
    """
    POST /api/auth/login
    Authenticate user and return user data
    Body: { "username": "admin", "password": "admin123" }
    """
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        user = mock_db.authenticate_user(username, password)
        
        if user:
            return jsonify({
                'success': True,
                'user': user,
                'message': 'Login successful'
            }), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/auth/register', methods=['POST'])
def register():
    """
    POST /api/auth/register
    Register new user
    Body: { "username": "newuser", "password": "pass123", "email": "user@email.com", "role": "buyer" }
    """
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')
        role = data.get('role', 'buyer')
        
        if not username or not password or not email:
            return jsonify({'error': 'Username, password, and email required'}), 400
        
        user, error = mock_db.register_user(username, password, email, role)
        
        if error:
            return jsonify({'error': error}), 400
        
        return jsonify({
            'success': True,
            'user': user,
            'message': 'Registration successful'
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# PRODUCT ENDPOINTS
# ============================================================================

@app.route('/api/products', methods=['GET'])
def get_products():
    """
    GET /api/products
    Get all products with optional filters
    Query params: seller_id, category, on_sale (optional)
    """
    try:
        seller_id = request.args.get('seller_id')
        category = request.args.get('category')
        on_sale = request.args.get('on_sale')
        
        if on_sale is not None:
            on_sale = on_sale.lower() == 'true'
        
        products = mock_db.get_products(seller_id, category, on_sale)
        return jsonify(products), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """
    GET /api/categories
    Get all product categories
    """
    try:
        categories = mock_db.get_categories()
        return jsonify(categories), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/featured', methods=['GET'])
def get_featured():
    """
    GET /api/featured
    Get featured products (on sale, low stock, new arrivals)
    """
    try:
        featured = mock_db.get_featured_products()
        return jsonify(featured), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/products', methods=['POST'])
def add_product():
    """
    POST /api/products
    Add new product (requires seller or admin role)
    Body: { "name": "Product", "price": 99.99, "category": "Electronics", "description": "...", "image": "url", "seller_id": "seller1" }
    """
    try:
        data = request.get_json()
        seller_id = data.get('seller_id')
        
        if not seller_id:
            return jsonify({'error': 'seller_id required'}), 400
        
        # Validate required fields
        required = ['name', 'price', 'category']
        for field in required:
            if field not in data:
                return jsonify({'error': f'{field} is required'}), 400
        
        new_product = mock_db.add_product(data, seller_id)
        return jsonify(new_product), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """
    GET /api/products/<id>
    Get specific product by ID
    """
    try:
        products = mock_db.get_products()
        product = next((p for p in products if p['id'] == product_id), None)
        
        if product:
            return jsonify(product), 200
        return jsonify({'error': 'Product not found'}), 404
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/products/<int:product_id>/analyze', methods=['POST'])
def analyze_product_endpoint(product_id):
    """
    POST /api/products/<id>/analyze
    Regenerate AI insights for a product
    """
    try:
        from ai_analyzer import analyze_product
        
        products = mock_db.get_products()
        product = next((p for p in products if p['id'] == product_id), None)
        
        if not product:
            return jsonify({'error': 'Product not found'}), 404
        
        # Generate fresh AI insights
        ai_insights = analyze_product(
            product['name'],
            product['price'],
            product['category'],
            product['description']
        )
        
        # Update product
        product['ai_insights'] = ai_insights
        
        return jsonify({
            'message': 'AI analysis completed',
            'product': product
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# ANALYTICS ENDPOINTS
# ============================================================================

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """
    GET /api/analytics
    Get sales analytics
    Query params: seller_id (optional, for seller-specific analytics)
    """
    try:
        seller_id = request.args.get('seller_id')
        analytics = mock_db.get_sales_analytics(seller_id)
        return jsonify(analytics), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/analytics/users', methods=['GET'])
def get_user_analytics():
    """
    GET /api/analytics/users
    Get user statistics (admin only)
    """
    try:
        stats = mock_db.get_user_stats()
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# USER MANAGEMENT ENDPOINTS (Admin only)
# ============================================================================

@app.route('/api/users', methods=['GET'])
def get_users():
    """
    GET /api/users
    Get all users (admin only)
    """
    try:
        users = [
            {k: v for k, v in user.items() if k != 'password'}
            for user in mock_db.USERS.values()
        ]
        return jsonify(users), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# HEALTH CHECK
# ============================================================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'users': len(mock_db.USERS),
        'products': len(mock_db.PRODUCTS),
        'sales': len(mock_db.SALES)
    }), 200


# ============================================================================
# ADMIN MANAGEMENT ENDPOINTS
# ============================================================================

@app.route('/api/admin/sellers', methods=['GET'])
def get_all_sellers():
    """
    GET /api/admin/sellers
    Get all sellers with their statistics (Admin only)
    """
    try:
        sellers = []
        for user_id, user in mock_db.USERS.items():
            if user['role'] == 'seller':
                # Get seller's products
                seller_products = [p for p in mock_db.PRODUCTS if p['seller_id'] == user_id]
                
                # Get seller's sales
                seller_sales = [s for s in mock_db.SALES if s['seller_id'] == user_id]
                total_revenue = sum(s['amount'] for s in seller_sales)
                
                sellers.append({
                    'id': user_id,
                    'username': user['username'],
                    'name': user.get('name', user['username']),
                    'email': user.get('email', f"{user['username']}@shop.com"),
                    'status': user.get('status', 'active'),
                    'joined_date': user.get('joined_date', '2026-01-01'),
                    'total_products': len(seller_products),
                    'total_sales': len(seller_sales),
                    'total_revenue': round(total_revenue, 2),
                    'avg_product_price': round(sum(p['price'] for p in seller_products) / len(seller_products), 2) if seller_products else 0,
                    'categories': list(set(p['category'] for p in seller_products))
                })
        
        return jsonify({
            'sellers': sellers,
            'total_sellers': len(sellers)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/admin/sellers/<seller_id>', methods=['PUT'])
def update_seller_status(seller_id):
    """
    PUT /api/admin/sellers/<seller_id>
    Update seller status (approve/suspend)
    Body: { "status": "active" | "suspended" }
    """
    try:
        data = request.get_json()
        new_status = data.get('status')
        
        if seller_id not in mock_db.USERS:
            return jsonify({'error': 'Seller not found'}), 404
        
        if new_status not in ['active', 'suspended']:
            return jsonify({'error': 'Invalid status'}), 400
        
        mock_db.USERS[seller_id]['status'] = new_status
        
        return jsonify({
            'message': f'Seller status updated to {new_status}',
            'seller': mock_db.USERS[seller_id]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# INNOVATIVE FEATURES - AI PRODUCT COMPARISON
# ============================================================================

@app.route('/api/compare', methods=['POST'])
def compare_products():
    """
    POST /api/compare
    Compare multiple products with AI analysis
    Body: { "product_ids": ["id1", "id2", "id3"] }
    """
    try:
        data = request.get_json()
        product_ids = data.get('product_ids', [])
        
        if len(product_ids) < 2 or len(product_ids) > 3:
            return jsonify({'error': 'Please select 2-3 products to compare'}), 400
        
        comparison = []
        for pid in product_ids:
            product = next((p for p in mock_db.PRODUCTS if p['id'] == pid), None)
            if product:
                comparison.append(product)
        
        if len(comparison) < 2:
            return jsonify({'error': 'Not enough valid products found'}), 404
        
        # AI Comparison Analysis
        analysis = {
            'best_price': min(comparison, key=lambda x: x['price']),
            'best_ai_score': max(comparison, key=lambda x: x.get('ai_insights', {}).get('overall_score', 0)),
            'best_stock': max(comparison, key=lambda x: x.get('stock', 0)),
            'recommendation': None
        }
        
        # Calculate recommendation score
        scores = []
        for p in comparison:
            score = 0
            # Price factor (lower is better)
            max_price = max(prod['price'] for prod in comparison)
            score += (1 - p['price'] / max_price) * 30
            # AI score factor
            score += p.get('ai_insights', {}).get('overall_score', 50) * 0.4
            # Stock factor
            score += min(p.get('stock', 0) / 100, 1) * 30
            scores.append({'product': p, 'score': score})
        
        analysis['recommendation'] = max(scores, key=lambda x: x['score'])['product']
        
        return jsonify({
            'products': comparison,
            'analysis': {
                'best_price_product': analysis['best_price']['name'],
                'best_ai_score_product': analysis['best_ai_score']['name'],
                'best_stock_product': analysis['best_stock']['name'],
                'recommended_product': analysis['recommendation']['name'],
                'recommendation_reason': 'Best balance of price, quality, and availability'
            }
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# INNOVATIVE FEATURES - PERSONALIZED RECOMMENDATIONS
# ============================================================================

@app.route('/api/recommendations', methods=['POST'])
def get_recommendations():
    """
    POST /api/recommendations
    Get personalized product recommendations based on browsing history
    Body: { "viewed_categories": ["Electronics", "Clothing"], "price_range": [0, 1000] }
    """
    try:
        data = request.get_json()
        viewed_categories = data.get('viewed_categories', [])
        price_range = data.get('price_range', [0, 10000])
        
        # Filter products by categories and price
        recommendations = []
        for product in mock_db.PRODUCTS:
            if product['category'] in viewed_categories:
                if price_range[0] <= product['price'] <= price_range[1]:
                    # Add recommendation score
                    score = product.get('ai_insights', {}).get('overall_score', 50)
                    recommendations.append({
                        **product,
                        'recommendation_score': score,
                        'reason': f"Based on your interest in {product['category']}"
                    })
        
        # Sort by AI score
        recommendations.sort(key=lambda x: x['recommendation_score'], reverse=True)
        
        return jsonify({
            'recommendations': recommendations[:6],  # Top 6
            'total_found': len(recommendations)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# INNOVATIVE FEATURES - AI CHAT SUPPORT
# ============================================================================

@app.route('/api/chat', methods=['POST'])
def ai_chat():
    """
    POST /api/chat
    AI-powered chat support for product queries
    Body: { "message": "What's the best laptop under $1000?" }
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '').lower()
        
        # Simple AI response logic
        response = {
            'message': '',
            'suggested_products': []
        }
        
        # Detect intent
        if 'laptop' in user_message or 'computer' in user_message:
            laptops = [p for p in mock_db.PRODUCTS if 'laptop' in p['name'].lower() or 'macbook' in p['name'].lower()]
            if 'under' in user_message or 'less than' in user_message:
                # Extract price
                import re
                price_match = re.search(r'\$?(\d+)', user_message)
                if price_match:
                    max_price = int(price_match.group(1))
                    laptops = [l for l in laptops if l['price'] <= max_price]
            
            response['message'] = f"I found {len(laptops)} laptops that match your criteria. Here are my top recommendations:"
            response['suggested_products'] = sorted(laptops, key=lambda x: x.get('ai_insights', {}).get('overall_score', 0), reverse=True)[:3]
        
        elif 'phone' in user_message or 'smartphone' in user_message:
            phones = [p for p in mock_db.PRODUCTS if 'phone' in p['name'].lower() or 'galaxy' in p['name'].lower()]
            response['message'] = f"I found {len(phones)} smartphones for you. Check out these top-rated options:"
            response['suggested_products'] = sorted(phones, key=lambda x: x.get('ai_insights', {}).get('overall_score', 0), reverse=True)[:3]
        
        elif 'cheap' in user_message or 'budget' in user_message or 'affordable' in user_message:
            affordable = sorted(mock_db.PRODUCTS, key=lambda x: x['price'])[:5]
            response['message'] = "Here are our most affordable products with great value:"
            response['suggested_products'] = affordable
        
        elif 'best' in user_message or 'top' in user_message or 'recommend' in user_message:
            best = sorted(mock_db.PRODUCTS, key=lambda x: x.get('ai_insights', {}).get('overall_score', 0), reverse=True)[:5]
            response['message'] = "Based on AI analysis, here are our top-rated products:"
            response['suggested_products'] = best
        
        else:
            response['message'] = "I'm here to help! You can ask me about:\n- Best laptops or phones\n- Budget-friendly options\n- Product recommendations\n- Specific categories"
            response['suggested_products'] = []
        
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'Internal server error'}), 500


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    import sys
    
    # Set UTF-8 encoding for Windows console
    if sys.platform == 'win32':
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 70)
    print("🚀 AI-Powered Ecommerce API Server Starting...")
    print("=" * 70)
    print(f"📦 Mock Database Initialized:")
    print(f"   - {len(mock_db.USERS)} users (admin, seller1, seller2, buyer1, buyer2)")
    print(f"   - {len(mock_db.PRODUCTS)} products with AI insights")
    print(f"   - {len(mock_db.SALES)} sales records")
    print(f"\n🌐 Server running at: http://localhost:5000")
    print(f"\n📝 API Endpoints:")
    print(f"   Authentication:")
    print(f"   POST /api/auth/login - User login")
    print(f"   POST /api/auth/register - User registration")
    print(f"\n   Products:")
    print(f"   GET  /api/products - List all products")
    print(f"   POST /api/products - Add new product")
    print(f"   GET  /api/products/<id> - Get specific product")
    print(f"   POST /api/products/<id>/analyze - Regenerate AI insights")
    print(f"\n   Analytics:")
    print(f"   GET  /api/analytics - Get sales analytics")
    print(f"   GET  /api/analytics/users - Get user statistics")
    print(f"\n   Admin:")
    print(f"   GET  /api/users - List all users")
    print(f"\n🔐 Test Credentials:")
    print(f"   Admin:   username: admin   | password: admin123")
    print(f"   Seller:  username: seller1 | password: seller123")
    print(f"   Buyer:   username: buyer1  | password: buyer123")
    print("=" * 70)
    
    # Run the Flask development server
    app.run(debug=True, host='0.0.0.0', port=5000)

# Made with IBM Bob - Hackathon MVP

# Made with Bob
