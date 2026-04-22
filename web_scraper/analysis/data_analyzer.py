# Data Analysis Module

import pandas as pd
import matplotlib.pyplot as plt
import os

from config import DATA_DIR
from .data_processor import prepare_data_for_analysis

def analyze_data(data):
    """Analyze scraped data"""
    try:
        # Prepare data for analysis (clean, deduplicate, sort)
        processed_data = prepare_data_for_analysis(data)
        
        # Convert data to DataFrame
        df = pd.DataFrame(processed_data)
        
        # Example analysis: count occurrences of each status
        status_counts = df['status'].value_counts()
        
        # Create a bar chart
        plt.figure(figsize=(10, 6))
        status_counts.plot(kind='bar')
        plt.title('Scraping Status Counts')
        plt.xlabel('Status')
        plt.ylabel('Count')
        
        # Save the chart
        os.makedirs(DATA_DIR, exist_ok=True)
        chart_path = os.path.join(DATA_DIR, 'status_counts.png')
        plt.savefig(chart_path)
        plt.close()
        
        return {
            'status_counts': status_counts.to_dict(),
            'chart_path': chart_path,
            'status': 'success'
        }
    except Exception as e:
        return {
            'error': str(e),
            'status': 'error'
        }

def save_data(data, filename):
    """Save data to a CSV file"""
    try:
        # Prepare data for analysis (clean, deduplicate, sort)
        processed_data = prepare_data_for_analysis(data)
        
        # Convert data to DataFrame
        df = pd.DataFrame(processed_data)
        
        # Save to CSV
        os.makedirs(DATA_DIR, exist_ok=True)
        file_path = os.path.join(DATA_DIR, filename)
        df.to_csv(file_path, index=False)
        
        return {
            'file_path': file_path,
            'status': 'success'
        }
    except Exception as e:
        return {
            'error': str(e),
            'status': 'error'
        }
