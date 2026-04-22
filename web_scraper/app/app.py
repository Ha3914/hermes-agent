# Flask App for Web Scraper

from flask import Flask, render_template, request, jsonify
import sys
import os

# Add the project root to the path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import FLASK_HOST, FLASK_PORT, DEBUG
from scrapers.taobao_crawler import TaobaoCrawler
from scrapers.jd_crawler import JDCrawler
from scrapers.pinduoduo_crawler import PinduoduoCrawler
from analysis.data_processor import prepare_data_for_analysis
from analysis.price_visualizer import plot_price_distribution

app = Flask(__name__)
app.config['DEBUG'] = DEBUG

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scrape', methods=['POST'])
def scrape():
    try:
        data = request.json
        query = data.get('query')
        
        if not query:
            return jsonify({'status': 'error', 'message': 'Query is required'})
        
        # Initialize crawlers
        taobao_crawler = TaobaoCrawler()
        jd_crawler = JDCrawler()
        pdd_crawler = PinduoduoCrawler()
        
        # Crawl data
        print(f"Crawling Taobao for: {query}")
        taobao_data = taobao_crawler.crawl(query, max_pages=1)
        
        print(f"Crawling JD for: {query}")
        jd_data = jd_crawler.crawl(query, max_pages=1)
        
        print(f"Crawling Pinduoduo for: {query}")
        pdd_data = pdd_crawler.crawl(query, max_pages=1)
        
        # Combine data from all platforms
        all_data = taobao_data + jd_data + pdd_data
        
        # Process data
        processed_data = prepare_data_for_analysis(all_data)
        
        # Generate price distribution plot
        if processed_data:
            # For demonstration, we'll use the first product's name as the product_id
            product_id = processed_data[0]['name'][:50]  # Truncate to avoid filename issues
            plot_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'plots', f'price_distribution_{product_id.replace(" ", "_")}.png')
            plot_price_distribution(product_id, save_path=plot_path)
        
        return jsonify({
            'status': 'success',
            'message': 'Scraping completed successfully',
            'data': processed_data
        })
    except Exception as e:
        print(f"Error during scraping: {e}")
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(host=FLASK_HOST, port=FLASK_PORT)
