# Price Analysis Module

import pandas as pd
import numpy as np

from .price_history import convert_price_history_to_dataframe


def calculate_moving_average(df, window=7):
    """Calculate moving average for price data"""
    if df is None or df.empty:
        return None
    
    # Calculate moving average
    df['moving_average'] = df['price'].rolling(window=window).mean()
    return df


def detect_price_changes(df, threshold=0.05):
    """Detect significant price changes"""
    if df is None or df.empty:
        return None
    
    # Calculate price change percentage
    df['price_change_pct'] = df['price'].pct_change() * 100
    
    # Identify significant changes
    df['significant_change'] = abs(df['price_change_pct']) >= threshold
    
    return df


def analyze_price_trend(df):
    """Analyze price trend using linear regression"""
    if df is None or df.empty:
        return None
    
    # Add a time index for regression
    df['time_index'] = np.arange(len(df))
    
    # Perform linear regression
    coefficients = np.polyfit(df['time_index'], df['price'], 1)
    slope = coefficients[0]
    
    # Calculate trend direction
    if slope > 0:
        trend = 'increasing'
    elif slope < 0:
        trend = 'decreasing'
    else:
        trend = 'stable'
    
    # Calculate R-squared to measure trend strength
    correlation = np.corrcoef(df['time_index'], df['price'])[0, 1]
    r_squared = correlation ** 2
    
    return {
        'trend': trend,
        'slope': slope,
        'r_squared': r_squared,
        'data': df
    }


def get_price_statistics(df):
    """Get price statistics"""
    if df is None or df.empty:
        return None
    
    stats = {
        'current_price': df['price'].iloc[-1],
        'average_price': df['price'].mean(),
        'max_price': df['price'].max(),
        'min_price': df['price'].min(),
        'price_volatility': df['price'].std(),
        'price_range': df['price'].max() - df['price'].min()
    }
    
    return stats


def analyze_product_price_trend(product_id):
    """Analyze price trend for a specific product"""
    # Get price history as DataFrame
    df = convert_price_history_to_dataframe(product_id)
    
    if df is None:
        return {
            'error': 'Product not found in price history',
            'status': 'error'
        }
    
    # Calculate moving average
    df = calculate_moving_average(df)
    
    # Detect price changes
    df = detect_price_changes(df)
    
    # Analyze trend
    trend_analysis = analyze_price_trend(df)
    
    # Get statistics
    statistics = get_price_statistics(df)
    
    return {
        'product_id': product_id,
        'trend_analysis': trend_analysis,
        'statistics': statistics,
        'price_data': df.to_dict('records'),
        'status': 'success'
    }