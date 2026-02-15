import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

def scrape_books(pages_to_scrape=3):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "books_dataset.csv")
    all_books = []
    base_url = "https://books.toscrape.com/catalogue/page-{}.html"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    print(f"🚀 Starting scraping of {pages_to_scrape} pages...")

    for page in range(1, pages_to_scrape + 1):
        url = base_url.format(page)
        print(f"Scanning page {page}...")
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code != 200:
                print(f"⚠️ Error on page {page}: Status {response.status_code}")
                continue
                
            soup = BeautifulSoup(response.text, "html.parser")
            books = soup.find_all("article", class_="product_pod")

            for book in books:
                title = book.h3.a["title"]
                price_text = book.find("p", class_="price_color").text
                
                # 🛠️ FIX: Clean the string from BOTH symbols (encoding artifacts and currency)
                price = float(price_text.replace("Â", "").replace("£", ""))
                
                stock_text = book.find("p", class_="instock availability").text.strip()
                
                all_books.append({
                    "Title": title,
                    "Price (£)": price,
                    "Availability": stock_text,
                    "Page": page
                })
            
            time.sleep(0.5)

        except Exception as e:
            print(f"❌ Error during scraping: {e}")

    df = pd.DataFrame(all_books)
    df.to_csv(csv_path, index=False)
    print(f"\n✅ Scraping completed! Saved {len(df)} books in:\n{csv_path}")
    return df

if __name__ == "__main__":
    result_df = scrape_books(5)
    print("\nExtracted data preview:")
    print(result_df.head())