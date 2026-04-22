#!/usr/bin/env python3
# E-commerce Price Comparison CLI Tool

import argparse
import sys
import time
from datetime import datetime
import concurrent.futures

# Add the web_scraper directory to the path alongside other imports
sys.path.insert(0, '/workspace/web_scraper')

from scrapers.taobao_crawler import TaobaoCrawler
from scrapers.jd_crawler import JDCrawler
from scrapers.pinduoduo_crawler import PinduoduoCrawler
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


def crawl_products(args):
    """Crawl products from specified platforms"""
    all_products = []
    crawlers = {
        'taobao': TaobaoCrawler(),
        'jd': JDCrawler(),
        'pinduoduo': PinduoduoCrawler()
    }
    
    def crawl_platform(platform):
        """Crawl a single platform"""
        platform_products = []
        if args.verbose:
            print(f"Crawling {platform} for '{args.query}'...")
        
        try:
            crawler = crawlers[platform]
            products = crawler.crawl(args.query, max_pages=args.pages)
            
            # Add platform information to each product
            for product in products:
                product['platform'] = platform
                # Convert price to float if possible
                if 'price' in product and product['price']:
                    try:
                        # Remove currency symbols and commas
                        price_str = product['price'].replace('¥', '').replace(',', '').strip()
                        product['price'] = float(price_str)
                    except (ValueError, AttributeError):
                        product['price'] = 0.0
            
            platform_products.extend(products)
            if args.verbose:
                print(f"Found {len(products)} products on {platform}")
        
        except Exception as e:
            print(f"Error crawling {platform}: {e}")
        
        return platform_products
    
    # Use ThreadPoolExecutor for parallel crawling
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(args.platforms)) as executor:
        # Submit tasks for each platform
        future_to_platform = {executor.submit(crawl_platform, platform): platform for platform in args.platforms}
        
        # Collect results as they complete
        for future in concurrent.futures.as_completed(future_to_platform):
            platform_products = future.result()
            all_products.extend(platform_products)
    
    return all_products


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
    
    # Crawl products
    products = crawl_products(args)
    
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
