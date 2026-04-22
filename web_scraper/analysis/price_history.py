# Price History Module

import os
import json
from datetime import datetime
import pandas as pd

from config import DATA_DIR

PRICE_HISTORY_FILE = os.path.join(DATA_DIR, 'price_history.json')


def initialize_price_history():
    """Initialize price history file if it doesn't exist"""
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(PRICE_HISTORY_FILE):
        with open(PRICE_HISTORY_FILE, 'w') as f:
            json.dump({}, f)


def load_price_history():
    """Load price history from file"""
    initialize_price_history()
    with open(PRICE_HISTORY_FILE, 'r') as f:
        return json.load(f)


def save_price_history(price_history):
    """Save price history to file"""
    initialize_price_history()
    with open(PRICE_HISTORY_FILE, 'w') as f:
        json.dump(price_history, f, indent=2)


def add_price_record(product_id, product_name, price, platform, url):
    """Add a price record to the history"""
    # Load existing history
    price_history = load_price_history()
    
    # Create product entry if it doesn't exist
    if product_id not in price_history:
        price_history[product_id] = {
            'name': product_name,
            'platform': platform,
            'url': url,
            'price_records': []
        }
    
    # Add new price record
    timestamp = datetime.now().isoformat()
    price_history[product_id]['price_records'].append({
        'timestamp': timestamp,
        'price': price
    })
    
    # Save updated history
    save_price_history(price_history)
    
    return True


def get_product_price_history(product_id):
    """Get price history for a specific product"""
    price_history = load_price_history()
    return price_history.get(product_id, None)


def get_all_products():
    """Get all products in the price history"""
    price_history = load_price_history()
    return price_history


def convert_price_history_to_dataframe(product_id):
    """Convert product price history to pandas DataFrame"""
    product_history = get_product_price_history(product_id)
    if not product_history:
        return None
    
    # Extract price records
    price_records = product_history['price_records']
    
    # Create DataFrame
    df = pd.DataFrame(price_records)
    
    # Convert timestamp to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Sort by timestamp
    df = df.sort_values('timestamp')
    
    return df