# Test Script for Crawlers

from scrapers import JDCrawler, TaobaoCrawler, PinduoduoCrawler

def test_jd_crawler():
    print("Testing JD.com Crawler...")
    crawler = JDCrawler()
    products = crawler.crawl("laptop", max_pages=1)
    print(f"Found {len(products)} products on JD.com")
    if products:
        print("Sample product:")
        print(products[0])
    print()

def test_taobao_crawler():
    print("Testing Taobao Crawler...")
    crawler = TaobaoCrawler()
    products = crawler.crawl("laptop", max_pages=1)
    print(f"Found {len(products)} products on Taobao")
    if products:
        print("Sample product:")
        print(products[0])
    print()

def test_pinduoduo_crawler():
    print("Testing Pinduoduo Crawler...")
    crawler = PinduoduoCrawler()
    products = crawler.crawl("laptop", max_pages=1)
    print(f"Found {len(products)} products on Pinduoduo")
    if products:
        print("Sample product:")
        print(products[0])
    print()

if __name__ == "__main__":
    test_jd_crawler()
    test_taobao_crawler()
    test_pinduoduo_crawler()
