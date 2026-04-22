# Value for Money Analysis Module


def calculate_value_score(products, weight_price=0.6, weight_discount=0.4):
    """
    Calculate value-for-money score for products
    
    Args:
        products (list): List of product dictionaries
        weight_price (float): Weight for price component (0-1)
        weight_discount (float): Weight for discount component (0-1)
        
    Returns:
        list: Products with value score added
    """
    if not products:
        return []
    
    # Filter out products with no price or invalid price
    valid_products = [p for p in products if 'price' in p and p['price'] > 0]
    
    if not valid_products:
        return []
    
    # Calculate price range
    prices = [p['price'] for p in valid_products]
    min_price = min(prices)
    max_price = max(prices)
    price_range = max_price - min_price if max_price > min_price else 1
    
    # Calculate discount range if available
    has_discount = any('discount' in p for p in valid_products)
    max_discount = 0
    if has_discount:
        discounts = []
        for p in valid_products:
            if 'discount' in p:
                try:
                    discount = float(p['discount'])
                    discounts.append(discount)
                except (ValueError, TypeError):
                    pass
        if discounts:
            max_discount = max(discounts)
    
    # Calculate scores for each product
    scores = []
    for product in valid_products:
        # Calculate price score (lower price = higher score)
        price_score = 1 - ((product['price'] - min_price) / price_range)
        
        # Calculate discount score if available
        discount_score = 0
        if has_discount and max_discount > 0 and 'discount' in product:
            try:
                discount = float(product['discount'])
                discount_score = discount / max_discount
            except (ValueError, TypeError):
                pass
        
        # Calculate final value score
        value_score = (price_score * weight_price) + (discount_score * weight_discount)
        scores.append(value_score)
    
    # Normalize scores to 0-100 scale
    if scores:
        min_score = min(scores)
        max_score = max(scores)
        score_range = max_score - min_score if max_score > min_score else 1
        
        # Add normalized score to products
        for i, product in enumerate(valid_products):
            normalized_score = ((scores[i] - min_score) / score_range) * 100
            product['value_score'] = normalized_score
    
    return valid_products


def generate_recommendation_labels(products):
    """
    Generate recommendation labels based on value score
    
    Args:
        products (list): List of product dictionaries with value_score
        
    Returns:
        list: Products with recommendation label added
    """
    if not products:
        return []
    
    for product in products:
        score = product.get('value_score', 0)
        
        # Generate label based on score
        if score >= 90:
            product['recommendation_label'] = 'Best Value'
        elif score >= 75:
            product['recommendation_label'] = 'Great Value'
        elif score >= 60:
            product['recommendation_label'] = 'Good Value'
        elif score >= 40:
            product['recommendation_label'] = 'Fair Value'
        else:
            product['recommendation_label'] = 'Low Value'
    
    return products


def add_value_metrics(products):
    """
    Add value metrics to products including value score and recommendation label
    
    Args:
        products (list): List of product dictionaries
        
    Returns:
        list: Products with value metrics added
    """
    # Calculate value scores
    products_with_score = calculate_value_score(products)
    
    # Generate recommendation labels
    products_with_labels = generate_recommendation_labels(products_with_score)
    
    return products_with_labels


def get_top_value_products(products, top_n=5):
    """
    Get top value-for-money products
    
    Args:
        products (list): List of product dictionaries with value_score
        top_n (int): Number of top products to return
        
    Returns:
        list: Top value products
    """
    if not products:
        return []
    
    # Sort by value score descending
    sorted_products = sorted(products, key=lambda x: x.get('value_score', 0), reverse=True)
    
    # Return top N products
    return sorted_products[:top_n]
