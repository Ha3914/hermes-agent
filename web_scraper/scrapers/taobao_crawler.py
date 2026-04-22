# Taobao Crawler

from scrapers.base_crawler import BaseCrawler

class TaobaoCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://s.taobao.com")
    
    def crawl(self, query, max_pages=1):
        """Crawl Taobao for products matching the query"""
        products = []
        current_page = 1
        
        while current_page <= max_pages:
            url = f"{self.base_url}/search?q={query}&s={(current_page-1)*44}"
            # Taobao might require Selenium due to anti-scraping measures
            driver = self._get_driver()
            if driver:
                try:
                    driver.get(url)
                    # Wait for page to load
                    import time
                    time.sleep(3)
                    page_source = driver.page_source
                    from bs4 import BeautifulSoup
                    soup = BeautifulSoup(page_source, 'html.parser')
                    page_products = self._extract_products(soup)
                    products.extend(page_products)
                finally:
                    driver.quit()
            else:
                print("Failed to initialize driver for Taobao")
                break
            
            current_page += 1
            self._rate_limit()
        
        return products
    
    def _extract_products(self, soup):
        """Extract products from Taobao search results"""
        products = []
        
        # Find product elements (adjust selector based on actual Taobao structure)
        product_items = soup.select('.grid-item')
        
        for item in product_items:
            # Extract product name
            name_element = item.select_one('.title')
            name = name_element.text.strip() if name_element else ""
            
            # Extract price
            price_element = item.select_one('.price')
            price = price_element.text.strip() if price_element else ""
            
            # Extract sales
            sales_element = item.select_one('.deal-cnt')
            sales = sales_element.text.strip() if sales_element else ""
            
            # Extract rating (Taobao might not show rating directly)
            rating = ""  # Taobao might require additional requests to get rating
            
            # Extract URL
            url_element = item.select_one('.title a')
            url = url_element['href'] if url_element else ""
            if url and not url.startswith('http'):
                url = f"https:{url}"
            
            products.append({
                'name': name,
                'price': price,
                'sales': sales,
                'rating': rating,
                'url': url,
                'platform': 'Taobao',
                'status': 'Available'
            })
        
        return products
    
    def _get_next_page_url(self, soup, current_page):
        """Get the URL for the next page on Taobao"""
        # Taobao uses page numbers in the URL, so we can generate it directly
        return None  # We'll generate the next page URL in the crawl method
