# Base Crawler Class

import time
import random
import requests
from abc import ABC, abstractmethod
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

from config import SELENIUM_TIMEOUT, HEADLESS

class BaseCrawler(ABC):
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.error_count = 0
        self.success_count = 0
        self.min_delay = 0.5
        self.max_delay = 3.0
    
    def _request_with_retry(self, url, max_retries=3, delay=2):
        """Make an HTTP request with retry mechanism"""
        for attempt in range(max_retries):
            try:
                response = self.session.get(url)
                response.raise_for_status()
                self.success_count += 1
                return response
            except requests.exceptions.RequestException as e:
                self.error_count += 1
                if attempt == max_retries - 1:
                    raise
                self._rate_limit()
                time.sleep(delay)

    def _rate_limit(self):
        """Implement adaptive rate limiting"""
        # Calculate error ratio
        total_requests = self.error_count + self.success_count
        error_ratio = self.error_count / total_requests if total_requests > 0 else 0
        
        # Adjust delay based on error ratio
        if error_ratio > 0.3:
            # High error rate, increase delay
            delay = random.uniform(self.max_delay * 0.7, self.max_delay)
        elif error_ratio > 0.1:
            # Moderate error rate, medium delay
            delay = random.uniform(self.min_delay * 2, self.max_delay * 0.5)
        else:
            # Low error rate, minimal delay
            delay = random.uniform(self.min_delay, self.min_delay * 2)
        
        time.sleep(delay)
    
    def _get_soup(self, url):
        """Get BeautifulSoup object from URL"""
        response = self._request_with_retry(url)
        return BeautifulSoup(response.content, 'lxml')
    
    def _get_driver(self):
        """Get Selenium WebDriver"""
        try:
            chrome_options = Options()
            if HEADLESS:
                chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
            
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            driver.set_page_load_timeout(SELENIUM_TIMEOUT)
            return driver
        except Exception as e:
            print(f"Error initializing driver: {e}")
            return None
    
    @abstractmethod
    def crawl(self, query, max_pages=1):
        """Crawl the platform for products matching the query"""
        pass
    
    @abstractmethod
    def _extract_products(self, soup):
        """Extract products from the page"""
        pass
    
    @abstractmethod
    def _get_next_page_url(self, soup, current_page):
        """Get the URL for the next page"""
        pass
