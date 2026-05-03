/**
 * AI-Powered Ecommerce - Enhanced Frontend JavaScript
 * Handles API communication, dynamic UI updates, chatbot, and navigation
 */

// API Base URL
const API_BASE_URL = 'http://localhost:5000/api';

// DOM Elements
let productsGrid;
let productForm;
let loadingElement;
let errorElement;
let emptyState;
let productCount;
let toast;
let categoryFilter;
let chatbot;
let chatbotMessages;
let chatbotInput;
let totalProductsStat;

/**
 * Initialize the application when DOM is loaded
 */
document.addEventListener('DOMContentLoaded', () => {
    // Get DOM elements
    productsGrid = document.getElementById('productsGrid');
    productForm = document.getElementById('productForm');
    loadingElement = document.getElementById('loading');
    errorElement = document.getElementById('error');
    emptyState = document.getElementById('emptyState');
    productCount = document.getElementById('productCount');
    toast = document.getElementById('toast');
    categoryFilter = document.getElementById('categoryFilter');
    chatbot = document.getElementById('chatbot');
    chatbotMessages = document.getElementById('chatbotMessages');
    chatbotInput = document.getElementById('chatbotInput');
    totalProductsStat = document.getElementById('totalProducts');

    // Set up event listeners
    productForm.addEventListener('submit', handleFormSubmit);
    
    // Category filter
    if (categoryFilter) {
        categoryFilter.addEventListener('change', (e) => {
            filterByCategory(e.target.value);
        });
    }

    // Chatbot controls
    const chatbotToggle = document.getElementById('chatbotToggle');
    const closeChatbot = document.getElementById('closeChatbot');
    const sendMessage = document.getElementById('sendMessage');
    const contactForm = document.getElementById('contactForm');

    if (chatbotToggle) {
        chatbotToggle.addEventListener('click', (e) => {
            e.preventDefault();
            toggleChatbot();
        });
    }

    if (closeChatbot) {
        closeChatbot.addEventListener('click', () => {
            chatbot.classList.remove('active');
        });
    }

    if (sendMessage) {
        sendMessage.addEventListener('click', sendChatMessage);
    }

    if (chatbotInput) {
        chatbotInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                sendChatMessage();
            }
        });
    }

    // Contact form
    if (contactForm) {
        contactForm.addEventListener('submit', handleContactSubmit);
    }

    // Smooth scroll for navigation
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            const href = link.getAttribute('href');
            if (href.startsWith('#')) {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth' });
                    
                    // Update active link
                    document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
                    link.classList.add('active');
                }
            }
        });
    });

    // Load initial products
    loadProducts();
});

/**
 * Load all products from the API
 */
async function loadProducts() {
    try {
        // Show loading state
        showLoading();

        // Fetch products from API
        const response = await fetch(`${API_BASE_URL}/products`);
        
        if (!response.ok) {
            throw new Error('Failed to fetch products');
        }

        const products = await response.json();

        // Hide loading and display products
        hideLoading();
        displayProducts(products);
        updateProductCount(products.length);
        
        // Update stats
        if (totalProductsStat) {
            totalProductsStat.textContent = products.length;
        }

    } catch (error) {
        console.error('Error loading products:', error);
        hideLoading();
        showError();
    }
}

/**
 * Handle form submission to add a new product
 */
async function handleFormSubmit(event) {
    event.preventDefault();

    // Get form data
    const formData = new FormData(event.target);
    const productData = {
        name: formData.get('name'),
        price: parseFloat(formData.get('price')),
        category: formData.get('category'),
        description: formData.get('description') || '',
        image: formData.get('image') || ''
    };

    try {
        // Send POST request to API
        const response = await fetch(`${API_BASE_URL}/products`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(productData)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to add product');
        }

        const newProduct = await response.json();

        // Show success message
        showToast('✨ Product added successfully with AI analysis!', 'success');

        // Reset form
        event.target.reset();

        // Reload products to show the new one
        loadProducts();

        // Scroll to products section
        document.getElementById('products').scrollIntoView({ behavior: 'smooth' });

    } catch (error) {
        console.error('Error adding product:', error);
        showToast(error.message || 'Failed to add product', 'error');
    }
}

/**
 * Display products in the grid
 */
function displayProducts(products) {
    // Clear existing products
    productsGrid.innerHTML = '';

    // Check if there are products
    if (products.length === 0) {
        emptyState.style.display = 'block';
        return;
    }

    emptyState.style.display = 'none';

    // Create and append product cards
    products.forEach(product => {
        const card = createProductCard(product);
        productsGrid.appendChild(card);
    });
}

/**
 * Create a product card element
 */
function createProductCard(product) {
    const card = document.createElement('div');
    card.className = 'product-card';
    
    // Build AI insights section if available
    let aiInsightsHTML = '';
    if (product.ai_insights) {
        const ai = product.ai_insights;
        
        aiInsightsHTML = `
            <div class="ai-insights">
                <div class="ai-header">
                    <span class="ai-badge">🤖 AI Insights</span>
                    <span class="ai-confidence">${ai.confidence_score}% confidence</span>
                </div>
                
                ${ai.ai_description ? `
                    <div class="ai-description">
                        <strong>AI Description:</strong>
                        <p>${escapeHtml(ai.ai_description)}</p>
                    </div>
                ` : ''}
                
                <div class="ai-metrics">
                    <div class="ai-metric demand-${ai.demand_prediction.color}">
                        <span class="metric-label">Demand</span>
                        <span class="metric-value">${ai.demand_prediction.level}</span>
                        <div class="metric-score">${ai.demand_prediction.score}/100</div>
                    </div>
                    
                    <div class="ai-metric">
                        <span class="metric-label">Market</span>
                        <span class="metric-value">${ai.market_position.icon} ${ai.market_position.position}</span>
                    </div>
                    
                    <div class="ai-metric">
                        <span class="metric-label">Strategy</span>
                        <span class="metric-value">${ai.price_analysis.strategy}</span>
                    </div>
                </div>
                
                ${ai.price_analysis.suggested_price !== product.price ? `
                    <div class="ai-recommendation">
                        💡 Suggested Price: <strong>$${formatPrice(ai.price_analysis.suggested_price)}</strong>
                    </div>
                ` : ''}
                
                ${ai.suggested_tags && ai.suggested_tags.length > 0 ? `
                    <div class="ai-tags">
                        ${ai.suggested_tags.map(tag => `<span class="ai-tag">${escapeHtml(tag)}</span>`).join('')}
                    </div>
                ` : ''}
            </div>
        `;
    }
    
    // Product image
    const imageHTML = product.image 
        ? `<img src="${escapeHtml(product.image)}" alt="${escapeHtml(product.name)}" class="product-image" onerror="this.src='https://via.placeholder.com/400x200?text=No+Image'">`
        : `<img src="https://via.placeholder.com/400x200?text=${encodeURIComponent(product.name)}" alt="${escapeHtml(product.name)}" class="product-image">`;
    
    card.innerHTML = `
        ${imageHTML}
        <div class="product-content">
            <h3>${escapeHtml(product.name)}</h3>
            <div class="product-category">${getCategoryIcon(product.category)} ${escapeHtml(product.category)}</div>
            <div class="product-price">$${formatPrice(product.price)}</div>
            ${product.description ? `<p class="product-description">${escapeHtml(product.description)}</p>` : ''}
            ${aiInsightsHTML}
            <div class="product-actions">
                <button class="btn-analyze" data-product-id="${product.id}">
                    🔄 Re-Analyze with AI
                </button>
            </div>
            <div class="product-id">ID: ${product.id}</div>
        </div>
    `;

    // Add event listener for analyze button
    const analyzeBtn = card.querySelector('.btn-analyze');
    analyzeBtn.addEventListener('click', () => analyzeProduct(product.id));

    return card;
}

/**
 * Get category icon
 */
function getCategoryIcon(category) {
    const icons = {
        'Electronics': '📱',
        'Clothing': '👕',
        'Home': '🏠',
        'Books': '📚',
        'Sports': '⚽'
    };
    return icons[category] || '📦';
}

/**
 * Format price to 2 decimal places
 */
function formatPrice(price) {
    return parseFloat(price).toFixed(2);
}

/**
 * Escape HTML to prevent XSS attacks
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Update product count display
 */
function updateProductCount(count) {
    productCount.textContent = `${count} Product${count !== 1 ? 's' : ''}`;
}

/**
 * Show loading state
 */
function showLoading() {
    loadingElement.style.display = 'block';
    errorElement.style.display = 'none';
    emptyState.style.display = 'none';
    productsGrid.innerHTML = '';
}

/**
 * Hide loading state
 */
function hideLoading() {
    loadingElement.style.display = 'none';
}

/**
 * Show error message
 */
function showError() {
    errorElement.style.display = 'block';
    emptyState.style.display = 'none';
}

/**
 * Show toast notification
 */
function showToast(message, type = 'success') {
    toast.textContent = message;
    toast.className = `toast ${type}`;
    
    // Show toast
    setTimeout(() => {
        toast.classList.add('show');
    }, 100);

    // Hide toast after 3 seconds
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3100);
}

/**
 * Filter products by category
 */
async function filterByCategory(category) {
    try {
        showLoading();
        
        const url = category 
            ? `${API_BASE_URL}/products?category=${encodeURIComponent(category)}`
            : `${API_BASE_URL}/products`;
        
        const response = await fetch(url);
        
        if (!response.ok) {
            throw new Error('Failed to fetch products');
        }

        const products = await response.json();
        
        hideLoading();
        displayProducts(products);
        updateProductCount(products.length);

    } catch (error) {
        console.error('Error filtering products:', error);
        hideLoading();
        showError();
    }
}

/**
 * Analyze a product using AI
 */
async function analyzeProduct(productId) {
    try {
        // Show loading state on button
        const button = document.querySelector(`[data-product-id="${productId}"]`);
        const originalText = button.textContent;
        button.textContent = '⏳ Analyzing...';
        button.disabled = true;

        // Send POST request to analyze endpoint
        const response = await fetch(`${API_BASE_URL}/products/${productId}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to analyze product');
        }

        const result = await response.json();

        // Show success message
        showToast('✨ AI Analysis Complete! Product insights updated.', 'success');

        // Reload products to show updated insights
        await loadProducts();

    } catch (error) {
        console.error('Error analyzing product:', error);
        showToast(`Analysis failed: ${error.message}`, 'error');
        
        // Reset button
        const button = document.querySelector(`[data-product-id="${productId}"]`);
        if (button) {
            button.textContent = '🔄 Re-Analyze with AI';
            button.disabled = false;
        }
    }
}

/**
 * Toggle chatbot visibility
 */
function toggleChatbot() {
    chatbot.classList.toggle('active');
    if (chatbot.classList.contains('active')) {
        chatbotInput.focus();
    }
}

/**
 * Send chat message
 */
function sendChatMessage() {
    const message = chatbotInput.value.trim();
    if (!message) return;

    // Add user message
    addChatMessage(message, 'user');
    
    // Clear input
    chatbotInput.value = '';

    // Simulate AI response
    setTimeout(() => {
        const response = generateChatbotResponse(message);
        addChatMessage(response, 'bot');
    }, 500);
}

/**
 * Add message to chatbot
 */
function addChatMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = `<p>${escapeHtml(text)}</p>`;
    
    messageDiv.appendChild(contentDiv);
    chatbotMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatbotMessages.scrollTop = chatbotMessages.scrollHeight;
}

/**
 * Generate chatbot response (simulated AI)
 */
function generateChatbotResponse(message) {
    const lowerMessage = message.toLowerCase();
    
    // Product recommendations
    if (lowerMessage.includes('recommend') || lowerMessage.includes('suggest')) {
        return "Based on current trends, I recommend checking out our Electronics category! The Premium Wireless Headphones and Smart Fitness Watch are very popular right now. 🎧⌚";
    }
    
    // Price questions
    if (lowerMessage.includes('price') || lowerMessage.includes('cost') || lowerMessage.includes('cheap')) {
        return "Our products range from $24.99 to $349.99. The best value items are in the Sports and Books categories. Would you like to see products in a specific price range? 💰";
    }
    
    // Category questions
    if (lowerMessage.includes('category') || lowerMessage.includes('categories')) {
        return "We have 5 main categories: 📱 Electronics, 👕 Clothing, 🏠 Home & Garden, 📚 Books, and ⚽ Sports & Outdoors. Which one interests you?";
    }
    
    // AI features
    if (lowerMessage.includes('ai') || lowerMessage.includes('analysis') || lowerMessage.includes('insights')) {
        return "Our AI system analyzes each product for demand prediction, optimal pricing, and market positioning. It provides real-time insights with 85-95% confidence! Try the 'Re-Analyze' button on any product. 🤖✨";
    }
    
    // Shipping/delivery
    if (lowerMessage.includes('ship') || lowerMessage.includes('deliver')) {
        return "We offer free shipping on orders over $50! Standard delivery takes 3-5 business days, and express shipping is available for $9.99. 📦🚚";
    }
    
    // Returns
    if (lowerMessage.includes('return') || lowerMessage.includes('refund')) {
        return "We have a 30-day return policy for all products. Items must be in original condition. Full refunds are processed within 5-7 business days. 🔄💯";
    }
    
    // Help/support
    if (lowerMessage.includes('help') || lowerMessage.includes('support') || lowerMessage.includes('contact')) {
        return "I'm here to help! You can also reach our support team at contact@smartshop-ai.com or call +1 (555) 123-4567. We're available Mon-Fri, 9AM-6PM EST. 📞💬";
    }
    
    // Default response
    return "That's a great question! I can help you with product recommendations, pricing information, category browsing, AI insights, shipping details, and more. What would you like to know? 😊";
}

/**
 * Handle contact form submission
 */
function handleContactSubmit(event) {
    event.preventDefault();
    showToast('✉️ Message sent! We\'ll get back to you soon.', 'success');
    event.target.reset();
}

/**
 * Get product statistics
 */
async function getStats() {
    try {
        const response = await fetch(`${API_BASE_URL}/stats`);
        
        if (!response.ok) {
            throw new Error('Failed to fetch stats');
        }

        const stats = await response.json();
        console.log('Product Statistics:', stats);
        return stats;

    } catch (error) {
        console.error('Error fetching stats:', error);
        return null;
    }
}

// Export functions for potential use in console or other scripts
window.ecommerceApp = {
    loadProducts,
    filterByCategory,
    getStats,
    toggleChatbot
};

// Made with IBM Bob

// Made with Bob
