# E-Commerce Price Comparison Tool

A powerful tool for comparing prices across multiple e-commerce platforms in China, including Taobao, JD, and Pinduoduo. This tool crawls product data, analyzes value for money, and provides recommendations based on price and discount analysis.

## Features

- **Multi-platform support**: Compare prices across Taobao, JD, and Pinduoduo
- **Value-for-money analysis**: Calculate value scores based on price and discounts
- **Smart sorting**: Sort results by price, value, or rating
- **Top recommendations**: Get the best value products based on analysis
- **Historical price tracking**: Track price changes over time
- **Visualization**: Generate price trend and distribution charts
- **Web interface**: Interactive web application for easy usage

## Installation

### Prerequisites

- Python 3.7+
- Chrome browser (for Selenium)
- Git

### Step 1: Clone the repository

```bash
git clone <repository-url>
cd <repository-directory>/web_scraper
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure the tool

Edit `config.py` to adjust settings:

```python
# config.py

# Selenium settings
HEADLESS = True  # Run Chrome in headless mode
SELENIUM_TIMEOUT = 30  # Selenium timeout in seconds

# Crawler settings
MAX_RETRIES = 3  # Maximum number of retries for requests
DELAY_BETWEEN_REQUESTS = 2  # Delay between requests in seconds
```

## Usage

### Command Line Interface

```bash
# Basic usage
python cli.py "laptop"

# Custom platforms
python cli.py "smartphone" --platforms taobao jd

# Sort by price
python cli.py "headphones" --sort price

# Show top 20 results
python cli.py "camera" --top 20

# Crawl multiple pages
python cli.py "watch" --pages 3

# Enable verbose output
python cli.py "shoes" --verbose
```

### Web Application

Start the web server:

```bash
python app/app.py
```

Open your browser and navigate to `http://localhost:5000` to use the interactive web interface.

## API Reference

### Core Modules

#### `cli.py`

Main command-line interface for the tool.

- **parse_arguments()**: Parses command-line arguments
- **crawl_products(args)**: Crawls products from specified platforms
- **sort_products(products, sort_by)**: Sorts products based on criteria
- **display_results(products, args)**: Displays search results
- **main()**: Main function that orchestrates the workflow

#### `scrapers/`

Contains crawlers for different e-commerce platforms.

- **BaseCrawler**: Abstract base class for all crawlers
  - `_request_with_retry(url, max_retries=3, delay=2)`: Makes HTTP requests with retry
  - `_get_soup(url)`: Gets BeautifulSoup object from URL
  - `_get_driver()`: Gets Selenium WebDriver
  - `crawl(query, max_pages=1)`: Abstract method to crawl products
  - `_extract_products(soup)`: Abstract method to extract products
  - `_get_next_page_url(soup, current_page)`: Abstract method to get next page URL

- **TaobaoCrawler**: Crawler for Taobao
- **JDCrawler**: Crawler for JD
- **PinduoduoCrawler**: Crawler for Pinduoduo

#### `analysis/`

Contains modules for data analysis and visualization.

- **value_for_money.py**
  - `calculate_value_score(products, weight_price=0.6, weight_discount=0.4)`: Calculates value-for-money scores
  - `generate_recommendation_labels(products)`: Generates recommendation labels
  - `add_value_metrics(products)`: Adds value metrics to products
  - `get_top_value_products(products, top_n=5)`: Gets top value products

- **price_analyzer.py**: Analyzes price trends and distributions
- **price_history.py**: Manages historical price data
- **price_visualizer.py**: Generates price visualization charts

### Data Structure

Products are represented as dictionaries with the following keys:

```python
{
    "name": "Product name",
    "price": 1999.0,  # Float value in yuan
    "rating": 4.5,     # Optional rating
    "sales": "1000+",  # Optional sales volume
    "url": "https://example.com/product",  # Product URL
    "platform": "taobao",  # Platform name
    "value_score": 85.5,  # Calculated value score
    "recommendation_label": "Great Value"  # Recommendation label
}
```

## Testing

Run the test suite to ensure the tool works correctly:

```bash
# Run all tests
python -m pytest

# Run specific test files
python -m pytest test_crawlers.py
python -m pytest test_value_for_money.py
```

## Test Cases

### Core Functionality Tests

1. **Crawler Tests**
   - Test that crawlers can successfully fetch products from each platform
   - Test error handling for network issues
   - Test pagination functionality

2. **Value Analysis Tests**
   - Test value score calculation
   - Test recommendation label generation
   - Test top value product selection

3. **CLI Tests**
   - Test command-line argument parsing
   - Test result sorting
   - Test output formatting

### End-to-End Workflow Test

1. **Complete Workflow Test**
   - Search for a product across multiple platforms
   - Verify data is collected correctly
   - Verify value analysis is performed
   - Verify results are displayed properly

## Example Workflow

1. **Search for products**: User searches for "smartphone" across all platforms
2. **Crawling**: Tool crawls Taobao, JD, and Pinduoduo for smartphone listings
3. **Data processing**: Tool extracts product information and cleans the data
4. **Value analysis**: Tool calculates value scores and generates recommendations
5. **Sorting**: Tool sorts products based on user preference (e.g., value)
6. **Display**: Tool displays the top results with relevant information

## Troubleshooting

### Common Issues

1. **Selenium WebDriver errors**
   - Ensure Chrome is installed
   - Ensure ChromeDriver is compatible with your Chrome version

2. **Rate limiting**
   - The tool includes built-in rate limiting, but excessive requests may still trigger blocks
   - Consider increasing the delay between requests in `config.py`

3. **Empty results**
   - Check your internet connection
   - Verify the product keyword is valid for the selected platforms
   - Try increasing the number of pages to crawl

## Contributing

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Run tests to ensure functionality
5. Submit a pull request

## License

This project is licensed under the MIT License.
