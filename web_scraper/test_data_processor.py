#!/usr/bin/env python3

from analysis.data_processor import clean_data, deduplicate_products, sort_products_by_price, prepare_data_for_analysis

# Test data with duplicates and messy data
test_data = [
    {
        'name': '  iPhone 13 Pro Max  ',
        'price': '¥8,999.00',
        'platform': 'Taobao',
        'status': 'success',
        'url': 'https://taobao.com/iphone13'
    },
    {
        'name': 'iPhone13 Pro Max',
        'price': '8999',
        'platform': 'JD',
        'status': 'success',
        'url': 'https://jd.com/iphone13'
    },
    {
        'name': 'iPhone 13 ProMax',
        'price': '9099.00',
        'platform': 'Pinduoduo',
        'status': 'success',
        'url': 'https://pinduoduo.com/iphone13'
    },
    {
        'name': '  MacBook Pro 14"  ',
        'price': '¥14,999.00',
        'platform': 'Taobao',
        'status': 'success',
        'url': 'https://taobao.com/macbook'
    },
    {
        'name': 'MacBook Pro 14 inch',
        'price': '14999',
        'platform': 'JD',
        'status': 'success',
        'url': 'https://jd.com/macbook'
    }
]

print("Original test data:")
for item in test_data:
    print(item)
print("\n")

# Test clean_data
print("Testing clean_data:")
cleaned = clean_data(test_data)
for item in cleaned:
    print(item)
print("\n")

# Test deduplicate_products
print("Testing deduplicate_products:")
deduplicated = deduplicate_products(cleaned)
for item in deduplicated:
    print(item)
print("\n")

# Test sort_products_by_price
print("Testing sort_products_by_price:")
sorted_asc = sort_products_by_price(deduplicated, ascending=True)
print("Ascending order:")
for item in sorted_asc:
    print(item)

print("\nDescending order:")
sorted_desc = sort_products_by_price(deduplicated, ascending=False)
for item in sorted_desc:
    print(item)
print("\n")

# Test prepare_data_for_analysis
print("Testing prepare_data_for_analysis:")
prepared = prepare_data_for_analysis(test_data)
for item in prepared:
    print(item)
print("\n")

print("All tests completed successfully!")
