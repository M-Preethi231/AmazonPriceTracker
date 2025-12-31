import requests
from bs4 import BeautifulSoup

def scrape_amazon_product(asin):
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/114.0.0.0 Safari/537.36"
            ),
            "Accept-Language": "en-US,en;q=0.9"
        }

        url = f"https://www.amazon.in/dp/{asin}"
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"Failed to fetch product page. Status code: {response.status_code}")
            return None

        soup = BeautifulSoup(response.content, "html.parser")

        # Get product title
        title = soup.select_one("#productTitle")
        title = title.get_text().strip() if title else "Unknown Product"

        # Get price
        price_selectors = [
            '#priceblock_ourprice',
            '#priceblock_dealprice',
            '#priceblock_saleprice',
            'span.a-price span.a-offscreen'
        ]
        price = None
        for selector in price_selectors:
            element = soup.select_one(selector)
            if element:
                price_text = element.get_text().strip().replace(",", "").replace("₹", "")
                try:
                    price = float(price_text)
                    break
                except ValueError:
                    continue

        # Get image
        image_tag = soup.select_one("#imgTagWrapperId img")
        image_url = image_tag['src'] if image_tag else ""

        return {
            "title": title,
            "price": price,
            "image": image_url,
            "url": url,
            "asin": asin
        }

    except Exception as e:
        print(f"❌ Error scraping product: {e}")
        return None
