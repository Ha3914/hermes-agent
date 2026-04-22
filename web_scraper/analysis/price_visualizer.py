# Price Visualization Module

import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from datetime import datetime

from config import DATA_DIR
from .price_history import get_product_price_history, convert_price_history_to_dataframe
from .price_analyzer import analyze_product_price_trend


def plot_price_history(product_id, save_path=None):
    """Plot price history for a product"""
    # Get product data
    product_data = get_product_price_history(product_id)
    if not product_data:
        return {
            'error': 'Product not found in price history',
            'status': 'error'
        }
    
    # Convert to DataFrame
    df = convert_price_history_to_dataframe(product_id)
    if df is None or df.empty:
        return {
            'error': 'No price data available',
            'status': 'error'
        }
    
    # Create plot
    plt.figure(figsize=(12, 6))
    
    # Plot price history
    plt.plot(df['timestamp'], df['price'], marker='o', linestyle='-', label='Price')
    
    # Add title and labels
    plt.title(f'Price History for {product_data["name"]}')
    plt.xlabel('Date')
    plt.ylabel('Price')
    
    # Format x-axis for dates
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    plt.gca().xaxis.set_major_locator(mdates.DayLocator())
    plt.gcf().autofmt_xdate()  # Rotate dates for better readability
    
    # Add grid and legend
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    
    # Save or show plot
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()
        return {
            'plot_path': save_path,
            'status': 'success'
        }
    else:
        # Return plot data for display
        plt.close()
        return {
            'status': 'success',
            'message': 'Plot generated successfully'
        }


def plot_price_trend(product_id, save_path=None):
    """Plot price trend with moving average"""
    # Analyze product price trend
    analysis = analyze_product_price_trend(product_id)
    if analysis['status'] == 'error':
        return analysis
    
    # Get product data
    product_data = get_product_price_history(product_id)
    df = convert_price_history_to_dataframe(product_id)
    
    # Create plot
    plt.figure(figsize=(12, 6))
    
    # Plot price history
    plt.plot(df['timestamp'], df['price'], marker='o', linestyle='-', label='Price')
    
    # Plot moving average if available
    if 'moving_average' in df.columns:
        plt.plot(df['timestamp'], df['moving_average'], linestyle='--', linewidth=2, label='7-Day Moving Average')
    
    # Add trend line
    if 'time_index' in df.columns:
        # Get trend analysis
        trend_analysis = analysis['trend_analysis']
        slope = trend_analysis['slope']
        
        # Calculate trend line
        x = df['time_index']
        y = df['price']
        z = np.polyfit(x, y, 1)
        p = np.poly1d(z)
        
        # Plot trend line
        plt.plot(df['timestamp'], p(x), linestyle='-', linewidth=2, color='red', label='Trend Line')
    
    # Add title and labels
    plt.title(f'Price Trend for {product_data["name"]}')
    plt.xlabel('Date')
    plt.ylabel('Price')
    
    # Format x-axis for dates
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    plt.gca().xaxis.set_major_locator(mdates.DayLocator())
    plt.gcf().autofmt_xdate()  # Rotate dates for better readability
    
    # Add grid and legend
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    
    # Save or show plot
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()
        return {
            'plot_path': save_path,
            'status': 'success'
        }
    else:
        # Return plot data for display
        plt.close()
        return {
            'status': 'success',
            'message': 'Plot generated successfully'
        }


def plot_price_distribution(product_id, save_path=None):
    """Plot price distribution for a product"""
    # Get product data
    product_data = get_product_price_history(product_id)
    if not product_data:
        return {
            'error': 'Product not found in price history',
            'status': 'error'
        }
    
    # Convert to DataFrame
    df = convert_price_history_to_dataframe(product_id)
    if df is None or df.empty:
        return {
            'error': 'No price data available',
            'status': 'error'
        }
    
    # Create plot
    plt.figure(figsize=(10, 6))
    
    # Plot price distribution
    plt.hist(df['price'], bins=20, alpha=0.7, edgecolor='black')
    
    # Add title and labels
    plt.title(f'Price Distribution for {product_data["name"]}')
    plt.xlabel('Price')
    plt.ylabel('Frequency')
    
    # Add grid
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Save or show plot
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()
        return {
            'plot_path': save_path,
            'status': 'success'
        }
    else:
        # Return plot data for display
        plt.close()
        return {
            'status': 'success',
            'message': 'Plot generated successfully'
        }