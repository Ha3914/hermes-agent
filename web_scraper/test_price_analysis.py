#!/usr/bin/env python3
# Test script for price analysis functionality

import os
import sys
from datetime import datetime, timedelta

# Add the project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from web_scraper.analysis import (
    initialize_price_history,
    add_price_record,
    get_product_price_history,
    analyze_product_price_trend,
    plot_price_history,
    plot_price_trend,
    plot_price_distribution
)


def test_price_history_storage():
    """Test price history storage functionality"""
    print("\n=== Testing Price History Storage ===")
    
    # Initialize price history
    initialize_price_history()
    print("✓ Price history initialized")
    
    # Add test price records
    product_id = "test_product_1"
    product_name = "Test Product"
    platform = "Test Platform"
    url = "https://example.com/test-product"
    
    # Add multiple price records with different timestamps
    base_price = 100.0
    for i in range(10):
        price = base_price - (i * 2.5)
        add_price_record(product_id, product_name, price, platform, url)
        print(f"✓ Added price record {i+1}: ${price:.2f}")
    
    # Get product price history
    product_history = get_product_price_history(product_id)
    if product_history:
        print(f"✓ Retrieved product history: {product_history['name']}")
        print(f"✓ Number of price records: {len(product_history['price_records'])}")
    else:
        print("✗ Failed to retrieve product history")
    
    return product_id


def test_price_analysis(product_id):
    """Test price analysis functionality"""
    print("\n=== Testing Price Analysis ===")
    
    # Analyze product price trend
    analysis = analyze_product_price_trend(product_id)
    if analysis['status'] == 'success':
        print("✓ Price trend analysis completed successfully")
        print(f"  Trend: {analysis['trend_analysis']['trend']}")
        print(f"  Slope: {analysis['trend_analysis']['slope']:.4f}")
        print(f"  R-squared: {analysis['trend_analysis']['r_squared']:.4f}")
        print(f"  Current price: ${analysis['statistics']['current_price']:.2f}")
        print(f"  Average price: ${analysis['statistics']['average_price']:.2f}")
        print(f"  Price range: ${analysis['statistics']['price_range']:.2f}")
    else:
        print(f"✗ Price trend analysis failed: {analysis['error']}")


def test_price_visualization(product_id):
    """Test price visualization functionality"""
    print("\n=== Testing Price Visualization ===")
    
    # Create output directory for plots
    output_dir = os.path.join('data', 'plots')
    os.makedirs(output_dir, exist_ok=True)
    
    # Test price history plot
    history_plot_path = os.path.join(output_dir, 'price_history.png')
    result = plot_price_history(product_id, history_plot_path)
    if result['status'] == 'success':
        print(f"✓ Price history plot saved to: {result['plot_path']}")
    else:
        print(f"✗ Price history plot failed: {result['error']}")
    
    # Test price trend plot
    trend_plot_path = os.path.join(output_dir, 'price_trend.png')
    result = plot_price_trend(product_id, trend_plot_path)
    if result['status'] == 'success':
        print(f"✓ Price trend plot saved to: {result['plot_path']}")
    else:
        print(f"✗ Price trend plot failed: {result['error']}")
    
    # Test price distribution plot
    distribution_plot_path = os.path.join(output_dir, 'price_distribution.png')
    result = plot_price_distribution(product_id, distribution_plot_path)
    if result['status'] == 'success':
        print(f"✓ Price distribution plot saved to: {result['plot_path']}")
    else:
        print(f"✗ Price distribution plot failed: {result['error']}")


def main():
    """Run all tests"""
    print("Testing Price Analysis Functionality")
    print("=" * 50)
    
    # Test price history storage
    product_id = test_price_history_storage()
    
    # Test price analysis
    test_price_analysis(product_id)
    
    # Test price visualization
    test_price_visualization(product_id)
    
    print("\n" + "=" * 50)
    print("Test completed!")


if __name__ == "__main__":
    main()