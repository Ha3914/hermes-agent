#!/usr/bin/env python3
# E-commerce Price Comparison CLI Tool (Test Version with Mock Data)

import argparse
import sys
import time
from datetime import datetime

# Add the web_scraper directory to the path
sys.path.insert(0, '/workspace/web_scraper')

from analysis.value_for_money import add_value_metrics, get_top_value_products


def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description='E-commerce Price Comparison Tool',
        epilog='Example: python cli.py "laptop" --sort price --top 10 --platforms taobao jd'
    )
    
    parser.add_argument('query', help='Product keyword to search for')
    parser.add_argument('--platforms', nargs='+', choices=['taobao', 'jd', 'pinduoduo'], 
                       default=['taobao', 'jd', 'pinduoduo'],
                       help='E-commerce platforms to search (default: all)')
    parser.add_argument('--sort', choices=['price', 'value', 'rating'], default='value',
                       help='Sort results by (default: value)')
    parser.add_argument('--top', type=int, default=10,
                       help='Number of top results to display (default: 10)')
    parser.add_argument('--pages', type=int, default=1,
                       help='Number of pages to crawl per platform (default: 1)')
    parser.add_argument('--verbose', action='store_true',
                       help='Enable verbose output')
    
    return parser.parse_args()


def get_mock_products(query, platforms):
    """Generate mock products for testing"""
    mock_products = []
    
    # Mock products for each platform
    platform_products = {
        'taobao': [
            {'name': 'MacBook Pro 14 inch', 'price': 12999.0, 'rating': 4.8, 'sales': '1.2k sold', 'url': 'https://taobao.com/product1'}, 
            {'name': 'Dell XPS 13', 'price': 8999.0, 'rating': 4.7, 'sales': '800 sold', 'url': 'https://taobao.com/product2'},
            {'name': 'HP Spectre x360', 'price': 7999.0, 'rating': 4.6, 'sales': '500 sold', 'url': 'https://taobao.com/product3'}
        ],
        'jd': [
            {'name': 'Lenovo ThinkPad X1 Carbon', 'price': 9999.0, 'rating': 4.9, 'sales': '1.5k sold', 'url': 'https://jd.com/product1'},
            {'name': 'ASUS ZenBook Pro', 'price': 10999.0, 'rating': 4.7, 'sales': '900 sold', 'url': 'https://jd.com/product2'},
            {'name': 'Microsoft Surface Laptop 4', 'price': 7499.0, 'rating': 4.6, 'sales': '600 sold', 'url': 'https://jd.com/product3'}
        ],
        'pinduoduo': [
            {'name': 'Acer Swift 3', 'price': 4999.0, 'rating': 4.5, 'sales': '2k sold', 'url': 'https://pinduoduo.com/product1'},
            {'name': 'Lenovo IdeaPad 5', 'price': 5499.0, 'rating': 4.4, 'sales': '1.8k sold', 'url': 'https://pinduoduo.com/product2'},
            {'name': 'HP Pavilion', 'price': 4499.0, 'rating': 4.3, 'sales': '1.5k sold', 'url': 'https://pinduoduo.com/product3'}
        ]
    }
    
    for platform in platforms:
        if platform in platform_products:
            for product in platform_products[platform]:
                product['platform'] = platform
                mock_products.append(product)
    
    return mock_products


def sort_products(products, sort_by):
    """Sort products based on specified criteria"""
    if sort_by == 'price':
        return sorted(products, key=lambda x: x.get('price', float('inf')))
    elif sort_by == 'value':
        return sorted(products, key=lambda x: x.get('value_score', 0), reverse=True)
    elif sort_by == 'rating':
        return sorted(products, key=lambda x: x.get('rating', 0), reverse=True)
    return products


def display_results(products, args):
    """Display search results"""
    if not products:
        print("No products found.")
        return
    
    print(f"\n{'='*80}")
    print(f"E-Commerce Price Comparison Results for '{args.query}'")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total products found: {len(products)}")
    print(f"Sorting by: {args.sort}")
    print(f"{'='*80}\n")
    
    for i, product in enumerate(products[:args.top], 1):
        print(f"{i}. {product.get('name', 'N/A')}")
        print(f"   Platform: {product.get('platform', 'N/A')}")
        print(f"   Price: ¥{product.get('price', 'N/A')}")
        if 'rating' in product and product['rating']:
            print(f"   Rating: {product.get('rating')}")
        if 'sales' in product and product['sales']:
            print(f"   Sales: {product.get('sales')}")
        if 'recommendation_label' in product:
            print(f"   Value: {product.get('recommendation_label')}")
        if 'value_score' in product:
            print(f"   Value Score: {product.get('value_score', 0):.1f}/100")
        if 'url' in product and product['url']:
            print(f"   URL: {product.get('url')}")
        print()
    
    print(f"{'='*80}")
    print(f"Showing top {min(args.top, len(products))} out of {len(products)} products")
    print(f"{'='*80}")


def main():
    """Main function"""
    args = parse_arguments()
    
    if args.verbose:
        print(f"Starting search for '{args.query}' on platforms: {', '.join(args.platforms)}")
    
    # Get mock products (simulating crawling)
    products = get_mock_products(args.query, args.platforms)
    
    if not products:
        print("No products found. Exiting.")
        return
    
    # Add value metrics
    products_with_value = add_value_metrics(products)
    
    # Sort products
    sorted_products = sort_products(products_with_value, args.sort)
    
    # Display results
    display_results(sorted_products, args)


if __name__ == '__main__':
    main()
