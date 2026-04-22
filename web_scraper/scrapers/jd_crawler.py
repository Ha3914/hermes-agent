# JD.com Crawler

from scrapers.base_crawler import BaseCrawler

class JDCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://search.jd.com")
    
    def crawl(self, query, max_pages=1):
        """Crawl JD.com for products matching the query"""
        products = []
        current_page = 1
        
        while current_page <= max_pages:
            url = f"{self.base_url}/Search?keyword={query}&page={current_page}"
            soup = self._get_soup(url)
            page_products = self._extract_products(soup)
            products.extend(page_products)
            
            next_page_url = self._get_next_page_url(soup, current_page)
            if not next_page_url:
                break
            
            current_page += 1
            self._rate_limit()
        
        return products
    
    def _extract_products(self, soup):
        """Extract products from JD.com search results"""
        products = []
        
        # Find product elements (adjust selector based on actual JD.com structure)
        product_items = soup.select('.gl-item')
        
        for item in product_items:
            # Extract product name
            name_element = item.select_one('.p-name em')
            name = name_element.text.strip() if name_element else ""
            
            # Extract price
            price_element = item.select_one('.p-price i')
            price = price_element.text.strip() if price_element else ""
            
            # Extract sales (comments)
            sales_element = item.select_one('.p-commit a')
            sales = sales_element.text.strip() if sales_element else ""
            
            # Extract rating (JD uses stars, we'll need to convert to a numeric value)
            rating_element = item.select_one('.p-rate i')
            rating = self._parse_rating(rating_element) if rating_element else ""
            
            # Extract URL
            url_element = item.select_one('.p-img a')
            url = url_element['href'] if url_element else ""
            if url and not url.startswith('http'):
                url = f"https:{url}"
            
            products.append({
                'name': name,
                'price': price,
                'sales': sales,
                'rating': rating,
                'url': url,
                'platform': 'JD',
                'status': 'Available'
            })
        
        return products
    
    def _parse_rating(self, rating_element):
        """Parse rating from JD.com's star system"""
        # JD.com uses a class like 'iconfont i-jd' with additional classes for stars
        # This is a simplified implementation
        star_classes = rating_element.get('class', [])
        for cls in star_classes:
            if 'star' in cls:
                # Extract star rating from class name
                try:
                    return cls.split('-')[-1]
                except:
                    pass
        return ""
    
    def _get_next_page_url(self, soup, current_page):
        """Get the URL for the next page on JD.com"""
        # Find next page button
        next_page_element = soup.select_one('.pn-next')
        if next_page_element and 'href' in next_page_element.attrs:
            next_page_url = next_page_element['href']
            if not next_page_url.startswith('http'):
                next_page_url = f"{self.base_url}{next_page_url}"
            return next_page_url
        return None
