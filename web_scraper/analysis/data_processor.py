"""Data Processing Module

This module provides functions for cleaning, deduplicating, and sorting product data.
"""

import re
from difflib import SequenceMatcher
import pandas as pd


def clean_data(data):
    """Clean and preprocess the scraped data"""
    if not data:
        return []

    cleaned_data = []

    for item in data:
        cleaned_item = {}

        # Clean product name
        if 'name' in item:
            cleaned_item['name'] = _clean_text(item['name'])

        # Clean price
        if 'price' in item:
            cleaned_item['price'] = _clean_price(item['price'])

        # Clean other fields if present
        if 'platform' in item:
            cleaned_item['platform'] = item['platform'].strip()

        if 'status' in item:
            cleaned_item['status'] = item['status'].strip()

        if 'url' in item:
            cleaned_item['url'] = item['url'].strip()

        cleaned_data.append(cleaned_item)

    return cleaned_data


def _clean_text(text):
    """Clean text by removing extra whitespace and special characters"""
    if not text:
        return ''

    # Remove extra whitespace
    text = ' '.join(text.split())

    # Remove special characters
    text = re.sub(r'[^\w\s\-\.\(\)]', '', text)

    return text.strip()


def _clean_price(price):
    """Clean price and convert to float"""
    if not price:
        return None

    # Extract numbers and decimal point
    price_str = re.sub(r'[^\d\.]', '', str(price))

    try:
        return float(price_str)
    except ValueError:
        return None


def deduplicate_products(products, threshold=0.8):
    """Deduplicate products across platforms using fuzzy matching"""
    if not products:
        return []

    # Convert to DataFrame for easier processing
    df = pd.DataFrame(products)

    # Drop rows with missing names or prices
    df = df.dropna(subset=['name', 'price'])

    # Create a list to hold deduplicated products
    deduplicated = []
    processed_indices = set()

    # Iterate through each product
    for i in range(len(df)):
        if i in processed_indices:
            continue

        # Get current product
        current_product = df.iloc[i].to_dict()
        similar_products = [current_product]
        processed_indices.add(i)

        # Compare with other products
        for j in range(i + 1, len(df)):
            if j in processed_indices:
                continue

            # Calculate similarity between product names
            similarity = _calculate_similarity(current_product['name'], df.iloc[j]['name'])

            # If similarity is above threshold, consider them the same product
            if similarity >= threshold:
                similar_products.append(df.iloc[j].to_dict())
                processed_indices.add(j)

        # For similar products, keep the one with the lowest price
        if similar_products:
            # Sort by price
            similar_products.sort(key=lambda x: x['price'])
            # Add the cheapest one to deduplicated list
            deduplicated.append(similar_products[0])

    return deduplicated


def _calculate_similarity(str1, str2):
    """Calculate similarity between two strings"""
    return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()


def sort_products_by_price(products, ascending=True):
    """Sort products by price"""
    if not products:
        return []

    # Filter out products with no price
    products_with_price = [p for p in products if p.get('price') is not None]

    # Sort by price
    sorted_products = sorted(products_with_price, key=lambda x: x['price'], reverse=not ascending)

    return sorted_products


def prepare_data_for_analysis(data):
    """Prepare data for analysis by cleaning, deduplicating, sorting, and adding value metrics"""
    # Clean data
    cleaned_data = clean_data(data)

    # Deduplicate products
    deduplicated_data = deduplicate_products(cleaned_data)

    # Sort by price
    sorted_data = sort_products_by_price(deduplicated_data)

    # Add value-for-money metrics
    from .value_for_money import add_value_metrics
    products_with_value = add_value_metrics(sorted_data)

    return products_with_value
