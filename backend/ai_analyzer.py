"""
AI-Powered Product Analyzer
Generates intelligent insights for products using rule-based AI logic
Perfect for hackathon demonstrations
"""

import random
from typing import Dict, List


class ProductAIAnalyzer:
    """
    AI-powered product analysis engine
    Generates descriptions, pricing recommendations, and demand predictions
    """
    
    # Category-specific keywords for description generation
    CATEGORY_KEYWORDS = {
        'Electronics': ['innovative', 'cutting-edge', 'high-performance', 'smart', 'advanced', 'digital'],
        'Furniture': ['comfortable', 'stylish', 'durable', 'ergonomic', 'modern', 'elegant'],
        'Appliances': ['efficient', 'reliable', 'powerful', 'convenient', 'energy-saving', 'practical'],
        'Clothing': ['fashionable', 'comfortable', 'trendy', 'quality', 'stylish', 'versatile'],
        'Books': ['insightful', 'engaging', 'informative', 'captivating', 'educational', 'inspiring'],
        'Sports': ['performance', 'durable', 'professional', 'high-quality', 'athletic', 'premium'],
        'Home': ['cozy', 'practical', 'decorative', 'functional', 'aesthetic', 'quality'],
        'Beauty': ['premium', 'nourishing', 'effective', 'luxurious', 'gentle', 'professional']
    }
    
    # Price ranges for different categories (for market analysis)
    CATEGORY_PRICE_RANGES = {
        'Electronics': (50, 2000),
        'Furniture': (100, 1500),
        'Appliances': (30, 800),
        'Clothing': (20, 200),
        'Books': (10, 50),
        'Sports': (25, 500),
        'Home': (15, 300),
        'Beauty': (10, 150)
    }
    
    def __init__(self):
        """Initialize the AI analyzer"""
        self.analysis_count = 0
    
    def analyze_product(self, name: str, price: float, category: str, description: str = "") -> Dict:
        """
        Perform comprehensive AI analysis on a product
        
        Args:
            name: Product name
            price: Product price
            category: Product category
            description: Existing description (optional)
        
        Returns:
            Dictionary containing AI-generated insights
        """
        self.analysis_count += 1
        
        # Generate insights
        ai_description = self._generate_description(name, category, description)
        price_recommendation = self._analyze_pricing(price, category)
        demand_prediction = self._predict_demand(name, price, category)
        market_position = self._analyze_market_position(price, category)
        tags = self._generate_tags(name, category)
        
        return {
            'ai_description': ai_description,
            'price_analysis': price_recommendation,
            'demand_prediction': demand_prediction,
            'market_position': market_position,
            'suggested_tags': tags,
            'confidence_score': self._calculate_confidence(price, category),
            'analysis_timestamp': self._get_timestamp()
        }
    
    def _generate_description(self, name: str, category: str, existing_desc: str) -> str:
        """
        Generate an AI-powered product description
        Uses category-specific keywords and product name analysis
        """
        if existing_desc and len(existing_desc) > 50:
            # Enhance existing description
            return f"✨ AI Enhanced: {existing_desc} This product stands out with exceptional quality and value."
        
        # Get category keywords or use generic ones
        keywords = self.CATEGORY_KEYWORDS.get(category, ['quality', 'reliable', 'excellent', 'premium'])
        
        # Select 2-3 random keywords
        selected_keywords = random.sample(keywords, min(3, len(keywords)))
        
        # Generate description based on product name and keywords
        descriptions = [
            f"Discover the {selected_keywords[0]} {name.lower()} that combines {selected_keywords[1]} design with {selected_keywords[2]} functionality.",
            f"Experience {selected_keywords[0]} quality with this {selected_keywords[1]} {name.lower()}, perfect for those seeking {selected_keywords[2]} performance.",
            f"This {selected_keywords[0]} {name.lower()} offers {selected_keywords[1]} features and {selected_keywords[2]} value for discerning customers.",
            f"Elevate your experience with this {selected_keywords[0]} and {selected_keywords[1]} {name.lower()}, designed for {selected_keywords[2]} results."
        ]
        
        return random.choice(descriptions)
    
    def _analyze_pricing(self, price: float, category: str) -> Dict:
        """
        Analyze product pricing and provide recommendations
        """
        # Get typical price range for category
        price_range = self.CATEGORY_PRICE_RANGES.get(category, (10, 500))
        min_price, max_price = price_range
        
        # Calculate position in range
        range_position = (price - min_price) / (max_price - min_price) if max_price > min_price else 0.5
        range_position = max(0, min(1, range_position))  # Clamp between 0 and 1
        
        # Determine pricing strategy
        if range_position < 0.3:
            strategy = "Budget-Friendly"
            recommendation = f"Consider pricing at ${price * 1.15:.2f} to increase perceived value while remaining competitive."
            status = "underpriced"
        elif range_position < 0.7:
            strategy = "Market-Competitive"
            recommendation = f"Current pricing is optimal. Consider ${price * 1.05:.2f} for premium positioning."
            status = "optimal"
        else:
            strategy = "Premium"
            recommendation = f"Premium pricing detected. Ensure product quality justifies the ${price:.2f} price point."
            status = "premium"
        
        return {
            'current_price': price,
            'suggested_price': round(price * (1.05 if status == "optimal" else 1.1), 2),
            'strategy': strategy,
            'recommendation': recommendation,
            'status': status,
            'market_range': f"${min_price} - ${max_price}"
        }
    
    def _predict_demand(self, name: str, price: float, category: str) -> Dict:
        """
        Predict product demand using AI analysis
        """
        # Factors affecting demand
        name_length = len(name)
        price_range = self.CATEGORY_PRICE_RANGES.get(category, (10, 500))
        
        # Calculate demand score (0-100)
        # Lower prices generally mean higher demand
        price_factor = 1 - ((price - price_range[0]) / (price_range[1] - price_range[0]))
        price_factor = max(0, min(1, price_factor))
        
        # Name length factor (shorter, catchier names score higher)
        name_factor = 1 - (min(name_length, 50) / 50)
        
        # Category popularity (simulated)
        category_popularity = {
            'Electronics': 0.9,
            'Clothing': 0.85,
            'Home': 0.75,
            'Beauty': 0.8,
            'Sports': 0.7,
            'Furniture': 0.65,
            'Appliances': 0.7,
            'Books': 0.6
        }
        category_factor = category_popularity.get(category, 0.5)
        
        # Calculate overall demand score
        demand_score = int((price_factor * 0.4 + name_factor * 0.2 + category_factor * 0.4) * 100)
        
        # Determine demand level
        if demand_score >= 75:
            level = "High Demand"
            prediction = "🔥 This product is predicted to have high market demand. Stock up!"
            color = "success"
        elif demand_score >= 50:
            level = "Moderate Demand"
            prediction = "📊 Expected moderate demand. Good market potential."
            color = "warning"
        else:
            level = "Low Demand"
            prediction = "💡 Consider marketing strategies to boost demand."
            color = "info"
        
        return {
            'score': demand_score,
            'level': level,
            'prediction': prediction,
            'color': color,
            'factors': {
                'price_competitiveness': int(price_factor * 100),
                'name_appeal': int(name_factor * 100),
                'category_popularity': int(category_factor * 100)
            }
        }
    
    def _analyze_market_position(self, price: float, category: str) -> Dict:
        """
        Analyze product's market position
        """
        price_range = self.CATEGORY_PRICE_RANGES.get(category, (10, 500))
        avg_price = (price_range[0] + price_range[1]) / 2
        
        if price < avg_price * 0.7:
            position = "Budget Segment"
            description = "Positioned in the budget-friendly market segment"
            icon = "💰"
        elif price < avg_price * 1.3:
            position = "Mid-Range"
            description = "Positioned in the competitive mid-range segment"
            icon = "⚖️"
        else:
            position = "Premium Segment"
            description = "Positioned in the premium/luxury market segment"
            icon = "👑"
        
        return {
            'position': position,
            'description': description,
            'icon': icon,
            'average_market_price': round(avg_price, 2)
        }
    
    def _generate_tags(self, name: str, category: str) -> List[str]:
        """
        Generate relevant tags for the product
        """
        tags = [category]
        
        # Add tags based on name keywords
        name_lower = name.lower()
        
        tag_keywords = {
            'pro': 'Professional',
            'premium': 'Premium',
            'smart': 'Smart Tech',
            'wireless': 'Wireless',
            'portable': 'Portable',
            'eco': 'Eco-Friendly',
            'luxury': 'Luxury',
            'compact': 'Space-Saving',
            'digital': 'Digital',
            'automatic': 'Automated'
        }
        
        for keyword, tag in tag_keywords.items():
            if keyword in name_lower:
                tags.append(tag)
        
        # Add category-specific tags
        if category == 'Electronics':
            tags.extend(['Tech', 'Innovation'])
        elif category == 'Furniture':
            tags.extend(['Home', 'Comfort'])
        elif category == 'Appliances':
            tags.extend(['Kitchen', 'Convenience'])
        
        return list(set(tags))[:5]  # Return up to 5 unique tags
    
    def _calculate_confidence(self, price: float, category: str) -> int:
        """
        Calculate confidence score for the analysis
        """
        # Higher confidence for products in known categories with reasonable prices
        price_range = self.CATEGORY_PRICE_RANGES.get(category, (10, 500))
        
        if category in self.CATEGORY_KEYWORDS:
            category_confidence = 90
        else:
            category_confidence = 70
        
        # Check if price is within reasonable range
        if price_range[0] <= price <= price_range[1]:
            price_confidence = 95
        else:
            price_confidence = 75
        
        return int((category_confidence + price_confidence) / 2)
    
    def _get_timestamp(self) -> str:
        """
        Get current timestamp for analysis
        """
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_stats(self) -> Dict:
        """
        Get analyzer statistics
        """
        return {
            'total_analyses': self.analysis_count,
            'supported_categories': len(self.CATEGORY_KEYWORDS),
            'version': '1.0.0'
        }


# Create a singleton instance
ai_analyzer = ProductAIAnalyzer()


def analyze_product(name: str, price: float, category: str, description: str = "") -> Dict:
    """
    Convenience function to analyze a product
    
    Usage:
        insights = analyze_product("Laptop Pro", 1299.99, "Electronics")
    """
    return ai_analyzer.analyze_product(name, price, category, description)


if __name__ == "__main__":
    # Demo usage
    print("🤖 AI Product Analyzer Demo\n")
    
    test_products = [
        ("Wireless Mouse", 29.99, "Electronics"),
        ("Office Chair", 249.99, "Furniture"),
        ("Coffee Maker Pro", 79.99, "Appliances")
    ]
    
    for name, price, category in test_products:
        print(f"\n{'='*60}")
        print(f"Analyzing: {name} (${price}) - {category}")
        print('='*60)
        
        insights = analyze_product(name, price, category)
        
        print(f"\n📝 AI Description:")
        print(f"   {insights['ai_description']}")
        
        print(f"\n💰 Price Analysis:")
        print(f"   Strategy: {insights['price_analysis']['strategy']}")
        print(f"   Suggested: ${insights['price_analysis']['suggested_price']}")
        print(f"   {insights['price_analysis']['recommendation']}")
        
        print(f"\n📊 Demand Prediction:")
        print(f"   {insights['demand_prediction']['prediction']}")
        print(f"   Score: {insights['demand_prediction']['score']}/100")
        
        print(f"\n🎯 Market Position:")
        print(f"   {insights['market_position']['icon']} {insights['market_position']['position']}")
        
        print(f"\n🏷️  Suggested Tags:")
        print(f"   {', '.join(insights['suggested_tags'])}")
        
        print(f"\n✅ Confidence: {insights['confidence_score']}%")

# Made with Bob
