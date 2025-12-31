from scraper import scrape_amazon_product

asin = "B0C9J7VPLP" # You can change this to test other ASINs
result = scrape_amazon_product(asin)

if result:
    print("✅ Product Fetched Successfully:")
    print(f"Title: {result['title']}")
    print(f"Price: ₹{result['price']}")
    print(f"Image URL: {result['image']}")
    print(f"Product URL: {result['url']}")
else:
    print("❌ Failed to fetch product details.")