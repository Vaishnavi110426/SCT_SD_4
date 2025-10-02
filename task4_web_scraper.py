import requests
from bs4 import BeautifulSoup
import csv

def scrape_products(url, output_file="products.csv"):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    # Example Flipkart selector (adjust depending on site)
    for item in soup.find_all("div", class_="_1AtVbE"):
        name = item.find("a", class_="IRpwTa")
        price = item.find("div", class_="_30jeq3")
        rating = item.find("div", class_="_3LWZlK")

        if name and price:
            products.append({
                "Name": name.text.strip(),
                "Price": price.text.strip(),
                "Rating": rating.text.strip() if rating else "N/A"
            })

    # Save to CSV
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Name", "Price", "Rating"])
        writer.writeheader()
        writer.writerows(products)

    print(f"✅ Data saved to {output_file}")


if __name__ == "__main__":
    # Example: scrape products
    url = "https://www.flipkart.com/search?q=mobiles"
    scrape_products(url)
