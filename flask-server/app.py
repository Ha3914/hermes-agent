from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import io
import base64
import numpy as np

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/api/process', methods=['POST'])
def process_keyword():
    data = request.json
    keyword = data.get('keyword', '')
    
    # Simulate processing based on keyword
    # In a real application, this would be your actual processing logic
    
    # Generate sample data for demonstration
    np.random.seed(len(keyword))  # Seed based on keyword for consistent results
    
    # Create sample data for table
    table_data = []
    for i in range(5):
        table_data.append({
            'id': i + 1,
            'item': f'{keyword.capitalize()} Item {i + 1}',
            'value': np.random.randint(10, 100),
            'status': np.random.choice(['Active', 'Inactive', 'Pending'])
        })
    
    # Create sample chart data
    categories = [f'Category {i + 1}' for i in range(5)]
    values = np.random.randint(10, 100, size=5)
    
    # Generate bar chart
    plt.figure(figsize=(6, 4))
    plt.bar(categories, values, color='skyblue')
    plt.title(f'{keyword.capitalize()} Analysis')
    plt.xlabel('Categories')
    plt.ylabel('Values')
    plt.tight_layout()
    
    # Convert chart to base64
    img_buf = io.BytesIO()
    plt.savefig(img_buf, format='png')
    img_buf.seek(0)
    chart_data = base64.b64encode(img_buf.getvalue()).decode('utf-8')
    plt.close()
    
    # Generate pie chart
    plt.figure(figsize=(6, 4))
    plt.pie(values, labels=categories, autopct='%1.1f%%')
    plt.title(f'{keyword.capitalize()} Distribution')
    plt.tight_layout()
    
    # Convert pie chart to base64
    pie_buf = io.BytesIO()
    plt.savefig(pie_buf, format='png')
    pie_buf.seek(0)
    pie_data = base64.b64encode(pie_buf.getvalue()).decode('utf-8')
    plt.close()
    
    # Return results
    return jsonify({
        'keyword': keyword,
        'table_data': table_data,
        'chart_data': chart_data,
        'pie_data': pie_data
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)