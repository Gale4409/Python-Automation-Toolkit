import requests
from bs4 import BeautifulSoup
import time
from datetime import datetime

def start_monitor(target_url, target_price):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🟢 Starting Monitor Task...")
    print(f"🎯 Target: {target_url.split('/')[-2]}")
    print(f"💸 Target price: Under £{target_price}\n")
    
    attempt = 1
    
    # The While True loop runs the monitor indefinitely until stopped manually
    while True:
        try:
            # Print the log in pure CLI style
            print(f"[{datetime.now().strftime('%H:%M:%S')}] [Task {attempt}] Checking status...", end=" ")
            
            res = requests.get(target_url, headers=headers)
            
            if res.status_code == 200:
                soup = BeautifulSoup(res.text, "html.parser")
                
                # Extract specific data from the single book's page
                title = soup.find("h1").text
                price_text = soup.find("p", class_="price_color").text
                price = float(price_text.replace("Â", "").replace("£", ""))
                stock = soup.find("p", class_="instock availability").text.strip()
                
                print(f"[{stock}] | Price: £{price}")
                
                # Alert Logic (The trigger)
                if price <= target_price:
                    print(f"\n🚨 WEBHOOK ALERT: PRICE DROP DETECTED! 🚨")
                    print(f"-> The book '{title}' dropped to £{price}!")
                    print("-> Forwarding notification to Discord server... (Simulated)\n")
                    break # Exit the loop because we "hit" the target
                
            else:
                print(f"Banned / Error {res.status_code}")
                
        except Exception as e:
            print(f"Network Error: {e}")
            
        attempt += 1
        
        # Task delay to avoid overloading the server or getting banned
        time.sleep(3) 

if __name__ == "__main__":
    # URL of a test book (A Light in the Attic, base price £51.77)
    URL_TEST = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    
    # 1. TEST 1: Set the target to 60. The bot will "hit" on the first try.
    # 2. TEST 2: Change this value to 40 to see the bot idle waiting for the drop.
    start_monitor(URL_TEST, target_price=60.00)