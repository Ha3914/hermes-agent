#!/usr/bin/env python3
# Test file for value-for-money analysis

import sys
sys.path.insert(0, '/workspace/web_scraper')

from analysis.value_for_money import calculate_value_score, generate_recommendation_labels, add_value_metrics, get_top_value_products

def test_value_score_calculation():
    """Test value score calculation"""
    test_products = [
        {'name': 'Product A', 'price': 100, 'platform': 'Platform 1'},
        {'name': 'Product B', 'price': 50, 'platform': 'Platform 2'},
        {'name': 'Product C', 'price': 75, 'platform': 'Platform 3'},
    ]
    
    result = calculate_value_score(test_products)
    
    print("Test 1: Value Score Calculation")
    print(f"Number of products with score: {len(result)}")
    for product in result:
        print(f"{product['name']}: ${product['price']} - Score: {product['value_score']:.2f}")
    print()
    
    # Verify scores are calculated correctly
    assert len(result) == 3
    # Product B should have the highest score since it's the cheapest
    scores = [p['value_score'] for p in result]
    assert max(scores) == result[1]['value_score']  # Product B at index 1

def test_recommendation_labels():
    """Test recommendation label generation"""
    test_products = [
        {'name': 'Product A', 'price': 100, 'value_score': 95},
        {'name': 'Product B', 'price': 50, 'value_score': 80},
        {'name': 'Product C', 'price': 75, 'value_score': 65},
        {'name': 'Product D', 'price': 120, 'value_score': 45},
        {'name': 'Product E', 'price': 150, 'value_score': 20},
    ]
    
    result = generate_recommendation_labels(test_products)
    
    print("Test 2: Recommendation Labels")
    for product in result:
        print(f"{product['name']}: Score {product['value_score']:.2f} - Label: {product['recommendation_label']}")
    print()
    
    # Verify labels are assigned correctly
    assert result[0]['recommendation_label'] == 'Best Value'  # 95
    assert result[1]['recommendation_label'] == 'Great Value'  # 80
    assert result[2]['recommendation_label'] == 'Good Value'  # 65
    assert result[3]['recommendation_label'] == 'Fair Value'  # 45
    assert result[4]['recommendation_label'] == 'Low Value'  # 20

def test_add_value_metrics():
    """Test adding value metrics to products"""
    test_products = [
        {'name': 'Product A', 'price': 100, 'platform': 'Platform 1'},
        {'name': 'Product B', 'price': 50, 'platform': 'Platform 2'},
        {'name': 'Product C', 'price': 75, 'platform': 'Platform 3'},
    ]
    
    result = add_value_metrics(test_products)
    
    print("Test 3: Add Value Metrics")
    for product in result:
        print(f"{product['name']}: ${product['price']} - Score: {product['value_score']:.2f} - Label: {product['recommendation_label']}")
    print()
    
    # Verify all products have value_score and recommendation_label
    for product in result:
        assert 'value_score' in product
        assert 'recommendation_label' in product

def test_get_top_value_products():
    """Test getting top value products"""
    test_products = [
        {'name': 'Product A', 'price': 100, 'value_score': 95},
        {'name': 'Product B', 'price': 50, 'value_score': 80},
        {'name': 'Product C', 'price': 75, 'value_score': 90},
        {'name': 'Product D', 'price': 120, 'value_score': 70},
        {'name': 'Product E', 'price': 150, 'value_score': 60},
    ]
    
    result = get_top_value_products(test_products, top_n=3)
    
    print("Test 4: Get Top Value Products")
    for i, product in enumerate(result, 1):
        print(f"{i}. {product['name']}: Score {product['value_score']:.2f}")
    print()
    
    # Verify top 3 products are returned in correct order
    assert len(result) == 3
    assert result[0]['value_score'] >= result[1]['value_score'] >= result[2]['value_score']
    assert result[0]['name'] == 'Product A'  # Highest score
    assert result[1]['name'] == 'Product C'  # Second highest
    assert result[2]['name'] == 'Product B'  # Third highest

def test_with_discounts():
    """Test value score calculation with discounts"""
    test_products = [
        {'name': 'Product A', 'price': 100, 'discount': 20, 'platform': 'Platform 1'},
        {'name': 'Product B', 'price': 50, 'discount': 10, 'platform': 'Platform 2'},
        {'name': 'Product C', 'price': 75, 'discount': 15, 'platform': 'Platform 3'},
    ]
    
    result = calculate_value_score(test_products)
    
    print("Test 5: Value Score with Discounts")
    for product in result:
        print(f"{product['name']}: ${product['price']} (Discount: {product['discount']}%) - Score: {product['value_score']:.2f}")
    print()
    
    # Verify all products have scores
    assert len(result) == 3

def main():
    """Run all tests"""
    print("Running value-for-money analysis tests...\n")
    
    test_value_score_calculation()
    test_recommendation_labels()
    test_add_value_metrics()
    test_get_top_value_products()
    test_with_discounts()
    
    print("All tests passed successfully!")

if __name__ == "__main__":
    main()
