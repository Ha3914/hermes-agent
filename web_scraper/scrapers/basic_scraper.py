# Basic Web Scraper

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

from config import SELENIUM_TIMEOUT, HEADLESS

def scrape_with_bs4(url):
    """Scrape a webpage using BeautifulSoup"""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Example: Extract title and first paragraph
        title = soup.title.string if soup.title else 'No title found'
        paragraphs = soup.find_all('p')
        first_paragraph = paragraphs[0].text if paragraphs else 'No paragraphs found'
        
        return {
            'title': title,
            'first_paragraph': first_paragraph,
            'status': 'success'
        }
    except Exception as e:
        return {
            'error': str(e),
            'status': 'error'
        }

def scrape_with_selenium(url):
    """Scrape a webpage using Selenium"""
    try:
        # Configure Chrome options
        chrome_options = Options()
        if HEADLESS:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        
        # Initialize WebDriver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.set_page_load_timeout(SELENIUM_TIMEOUT)
        
        # Load the URL
        driver.get(url)
        
        # Example: Extract title and first paragraph
        title = driver.title
        paragraphs = driver.find_elements('tag name', 'p')
        first_paragraph = paragraphs[0].text if paragraphs else 'No paragraphs found'
        
        # Close the driver
        driver.quit()
        
        return {
            'title': title,
            'first_paragraph': first_paragraph,
            'status': 'success'
        }
    except Exception as e:
        return {
            'error': str(e),
            'status': 'error'
        }
