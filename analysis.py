import pandas as pd
import os

print("Loading dataset...\n")

# Ensure we look for the CSV in the same directory as the script
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "books_dataset.csv")

try:
    # Read the CSV file
    df = pd.read_csv(csv_path)
    
    print("📊 DATA ANALYSIS REPORT - BOOK CATALOG")
    print("-" * 50)
    
    # 1. Calculate the average price
    average_price = df["Price (£)"].mean()
    print(f"💰 Average book price: £{average_price:.2f}")
    
    # 2. Find the absolute most expensive book
    most_expensive_book = df.loc[df["Price (£)"].idxmax()]
    print(f"\n💎 The MOST EXPENSIVE book is:")
    print(f"   -> '{most_expensive_book['Title']}' (£{most_expensive_book['Price (£)']})")
    
    # 3. Find the cheapest book
    cheapest_book = df.loc[df["Price (£)"].idxmin()]
    print(f"\n📉 The CHEAPEST book is:")
    print(f"   -> '{cheapest_book['Title']}' (£{cheapest_book['Price (£)']})")
    
    print("-" * 50)

except FileNotFoundError:
    print(f"❌ Error: File not found at path:\n{csv_path}\nPlease run scraper.py first!")