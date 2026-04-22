#!/usr/bin/env python3
# Script to generate sample product dataset with realistic data from JD.com, Taobao, and Pinduoduo

import json
import os
import random
from datetime import datetime, timedelta

from analysis.value_for_money import add_value_metrics
from analysis.price_visualizer import plot_price_history, plot_price_trend, plot_price_distribution

# Generate realistic product data
products = [
    {
        "id": "jd_smartphone_1",
        "name": "iPhone 15 Pro Max",
        "platform": "JD.com",
        "url": "https://item.jd.com/100061472104.html",
        "price": 8999.0,
        "discount": 10,
        "brand": "Apple",
        "category": "Smartphones",
        "rating": 4.9,
        "reviews": 12580
    },
    {
        "id": "taobao_smartphone_1",
        "name": "iPhone 15 Pro Max",
        "platform": "Taobao",
        "url": "https://item.taobao.com/item.htm?id=745823967890",
        "price": 8799.0,
        "discount": 15,
        "brand": "Apple",
        "category": "Smartphones",
        "rating": 4.8,
        "reviews": 8920
    },
    {
        "id": "pdd_smartphone_1",
        "name": "iPhone 15 Pro Max",
        "platform": "Pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1234567890",
        "price": 8599.0,
        "discount": 20,
        "brand": "Apple",
        "category": "Smartphones",
        "rating": 4.7,
        "reviews": 6540
    },
    {
        "id": "jd_laptop_1",
        "name": "MacBook Pro 14 M3",
        "platform": "JD.com",
        "url": "https://item.jd.com/100056789012.html",
        "price": 15999.0,
        "discount": 5,
        "brand": "Apple",
        "category": "Laptops",
        "rating": 4.9,
        "reviews": 4320
    },
    {
        "id": "taobao_laptop_1",
        "name": "MacBook Pro 14 M3",
        "platform": "Taobao",
        "url": "https://item.taobao.com/item.htm?id=745823967891",
        "price": 15799.0,
        "discount": 8,
        "brand": "Apple",
        "category": "Laptops",
        "rating": 4.8,
        "reviews": 2890
    },
    {
        "id": "pdd_laptop_1",
        "name": "MacBook Pro 14 M3",
        "platform": "Pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1234567891",
        "price": 15499.0,
        "discount": 12,
        "brand": "Apple",
        "category": "Laptops",
        "rating": 4.6,
        "reviews": 1980
    },
    {
        "id": "jd_headphones_1",
        "name": "AirPods Pro 2",
        "platform": "JD.com",
        "url": "https://item.jd.com/100045678901.html",
        "price": 1899.0,
        "discount": 15,
        "brand": "Apple",
        "category": "Audio",
        "rating": 4.8,
        "reviews": 18760
    },
    {
        "id": "taobao_headphones_1",
        "name": "AirPods Pro 2",
        "platform": "Taobao",
        "url": "https://item.taobao.com/item.htm?id=745823967892",
        "price": 1799.0,
        "discount": 20,
        "brand": "Apple",
        "category": "Audio",
        "rating": 4.7,
        "reviews": 14530
    },
    {
        "id": "pdd_headphones_1",
        "name": "AirPods Pro 2",
        "platform": "Pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1234567892",
        "price": 1699.0,
        "discount": 25,
        "brand": "Apple",
        "category": "Audio",
        "rating": 4.6,
        "reviews": 11240
    }
]

# Generate price history for each product
def generate_price_history(base_price, days=30):
    """Generate realistic price history for a product"""
    price_records = []
    current_price = base_price
    
    # Start date: 30 days ago
    start_date = datetime.now() - timedelta(days=days)
    
    for i in range(days):
        date = start_date + timedelta(days=i)
        
        # Add some price variation
        price_change = random.uniform(-5, 5)  # Random price change between -5% and +5%
        current_price *= (1 + price_change / 100)
        current_price = round(current_price, 2)
        
        # Add some special promotions
        if i % 7 == 0:  # Every 7 days, add a bigger discount
            current_price *= 0.95  # 5% discount
            current_price = round(current_price, 2)
        
        price_records.append({
            "timestamp": date.isoformat(),
            "price": current_price
        })
    
    return price_records

# Generate price history for all products
price_history_data = {}
for product in products:
    price_history_data[product["id"]] = {
        "name": product["name"],
        "platform": product["platform"],
        "url": product["url"],
        "price_records": generate_price_history(product["price"])
    }

# Save price history to JSON file
output_dir = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(output_dir, exist_ok=True)
price_history_file = os.path.join(output_dir, "price_history.json")

with open(price_history_file, "w", encoding="utf-8") as f:
    json.dump(price_history_data, f, ensure_ascii=False, indent=2)

print(f"Price history data saved to {price_history_file}")

# Generate value-for-money analysis
products_with_value_metrics = add_value_metrics(products)

# Save value-for-money analysis
value_analysis_file = os.path.join(output_dir, "value_analysis.json")
with open(value_analysis_file, "w", encoding="utf-8") as f:
    json.dump(products_with_value_metrics, f, ensure_ascii=False, indent=2)

print(f"Value-for-money analysis saved to {value_analysis_file}")

# Generate price trend charts
plots_dir = os.path.join(output_dir, "plots")
os.makedirs(plots_dir, exist_ok=True)

# Generate charts for a few representative products
representative_products = ["jd_smartphone_1", "taobao_smartphone_1", "pdd_smartphone_1"]

for product_id in representative_products:
    # Plot price history
    history_plot_path = os.path.join(plots_dir, f"{product_id}_price_history.png")
    plot_price_history(product_id, save_path=history_plot_path)
    print(f"Price history plot saved to {history_plot_path}")
    
    # Plot price trend
    trend_plot_path = os.path.join(plots_dir, f"{product_id}_price_trend.png")
    plot_price_trend(product_id, save_path=trend_plot_path)
    print(f"Price trend plot saved to {trend_plot_path}")
    
    # Plot price distribution
    distribution_plot_path = os.path.join(plots_dir, f"{product_id}_price_distribution.png")
    plot_price_distribution(product_id, save_path=distribution_plot_path)
    print(f"Price distribution plot saved to {distribution_plot_path}")

print("\nSample dataset generation completed!")
print("\nGenerated files:")
print(f"1. Price history: {price_history_file}")
print(f"2. Value-for-money analysis: {value_analysis_file}")
print(f"3. Price trend charts: {plots_dir}")

# Print sample comparison results
print("\nSample Comparison Results:")
print("==========================")

# Group products by name for comparison
products_by_name = {}
for product in products_with_value_metrics:
    name = product["name"]
    if name not in products_by_name:
        products_by_name[name] = []
    products_by_name[name].append(product)

# Print comparison for each product type
for product_name, product_list in products_by_name.items():
    print(f"\n{product_name}:")
    print("-" * 60)
    print(f"{'Platform':<12} {'Price':<10} {'Discount':<10} {'Value Score':<12} {'Recommendation':<15}")
    print("-" * 60)
    
    # Sort by value score
    sorted_products = sorted(product_list, key=lambda x: x.get('value_score', 0), reverse=True)
    
    for product in sorted_products:
        print(f"{product['platform']:<12} ¥{product['price']:<9.2f} {product['discount']}%{'':<5} {product.get('value_score', 0):<11.2f} {product.get('recommendation_label', 'N/A'):<15}")
