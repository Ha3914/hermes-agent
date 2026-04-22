#!/usr/bin/env python3
# End-to-End Test for E-commerce Price Comparison Tool

import unittest
import sys
import os

# Add the web_scraper directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cli import parse_arguments, crawl_products, sort_products, display_results
from analysis.value_for_money import add_value_metrics, get_top_value_products


class TestEndToEndWorkflow(unittest.TestCase):
    """Test the complete workflow of the e-commerce price comparison tool"""

    def test_argument_parsing(self):
        """Test that command-line arguments are parsed correctly"""
        # Test basic argument parsing
        sys.argv = ['cli.py', 'laptop']
        args = parse_arguments()
        self.assertEqual(args.query, 'laptop')
        self.assertEqual(args.platforms, ['taobao', 'jd', 'pinduoduo'])
        self.assertEqual(args.sort, 'value')
        self.assertEqual(args.top, 10)
        self.assertEqual(args.pages, 1)
        self.assertFalse(args.verbose)

        # Test custom arguments
        sys.argv = ['cli.py', 'smartphone', '--platforms', 'taobao', 'jd', '--sort', 'price', '--top', '5', '--pages', '2', '--verbose']
        args = parse_arguments()
        self.assertEqual(args.query, 'smartphone')
        self.assertEqual(args.platforms, ['taobao', 'jd'])
        self.assertEqual(args.sort, 'price')
        self.assertEqual(args.top, 5)
        self.assertEqual(args.pages, 2)
        self.assertTrue(args.verbose)

    def test_value_analysis(self):
        """Test the value analysis functionality"""
        # Create sample products
        sample_products = [
            {'name': 'Product 1', 'price': 100.0, 'platform': 'taobao'},
            {'name': 'Product 2', 'price': 200.0, 'platform': 'jd'},
            {'name': 'Product 3', 'price': 150.0, 'platform': 'pinduoduo'}
        ]

        # Test value metrics addition
        products_with_value = add_value_metrics(sample_products)
        self.assertEqual(len(products_with_value), 3)
        for product in products_with_value:
            self.assertIn('value_score', product)
            self.assertIn('recommendation_label', product)
            self.assertGreaterEqual(product['value_score'], 0)
            self.assertLessEqual(product['value_score'], 100)

        # Test top value products
        top_products = get_top_value_products(products_with_value, top_n=2)
        self.assertEqual(len(top_products), 2)
        self.assertGreaterEqual(top_products[0]['value_score'], top_products[1]['value_score'])

    def test_product_sorting(self):
        """Test product sorting functionality"""
        # Create sample products with value scores
        sample_products = [
            {'name': 'Product 1', 'price': 100.0, 'value_score': 80, 'rating': 4.5},
            {'name': 'Product 2', 'price': 200.0, 'value_score': 60, 'rating': 4.0},
            {'name': 'Product 3', 'price': 150.0, 'value_score': 70, 'rating': 4.8}
        ]

        # Test sorting by price
        sorted_by_price = sort_products(sample_products, 'price')
        self.assertEqual(sorted_by_price[0]['price'], 100.0)
        self.assertEqual(sorted_by_price[-1]['price'], 200.0)

        # Test sorting by value
        sorted_by_value = sort_products(sample_products, 'value')
        self.assertEqual(sorted_by_value[0]['value_score'], 80)
        self.assertEqual(sorted_by_value[-1]['value_score'], 60)

        # Test sorting by rating
        sorted_by_rating = sort_products(sample_products, 'rating')
        self.assertEqual(sorted_by_rating[0]['rating'], 4.8)
        self.assertEqual(sorted_by_rating[-1]['rating'], 4.0)

    def test_empty_results_handling(self):
        """Test handling of empty results"""
        # Test value analysis with empty list
        empty_result = add_value_metrics([])
        self.assertEqual(empty_result, [])

        # Test top value products with empty list
        empty_top = get_top_value_products([], top_n=5)
        self.assertEqual(empty_top, [])

        # Test sorting with empty list
        empty_sorted = sort_products([], 'price')
        self.assertEqual(empty_sorted, [])


if __name__ == '__main__':
    unittest.main()
