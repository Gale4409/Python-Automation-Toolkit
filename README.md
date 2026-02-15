# 🤖 Python Automation & Data Engineering Toolkit

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)
![Pandas](https://img.shields.io/badge/Data_Science-Pandas-150458?style=flat-square)
![Automation](https://img.shields.io/badge/Automation-Web_Scraping-red?style=flat-square)

A modular Python suite designed for automated mass data extraction, dataset analysis, and real-time price monitoring. 

This project demonstrates proficiency in HTTP request handling, DOM parsing, Data Engineering with Pandas, and CLI-based botting logic.

---

## 🚀 Toolkit Modules

1. **`scraper.py` (Data Extraction Engine):** Navigates through multi-page directories, bypasses standard protections using custom User-Agents, handles network exceptions, parses HTML via BeautifulSoup, and structures raw data into a clean CSV dataset using Pandas.
2. **`analysis.py` (Data Analytics):** Interrogates the generated CSV dataset to calculate aggregated metrics (e.g., average prices) and locate data extremes (max/min values) using Pandas DataFrame filtering.
3. **`monitor.py` (Real-Time Tracker):** A CLI-based automation loop that continuously monitors a specific target URL. It utilizes custom delays to respect rate limits and triggers a simulated webhook alert when a predefined condition (e.g., price drop) is met.

---

## 💻 Usage & Outputs

### 1. Mass Scraping (`scraper.py`)
Extracts the catalog and sanitizes encoding artifacts and currency symbols.
```console
$ python scraper.py
🚀 Starting scraping of 5 pages...
Scanning page 1...
Scanning page 2...
Scanning page 3...
Scanning page 4...
Scanning page 5...

✅ Scraping completed! Saved 100 books in:
C:\...\Python-Automation-Toolkit\books_dataset.csv
```

### 2. Data Analysis (`analysis.py`)
Reads the dataset and generates a quick business report.
```console
$ python analysis.py
Loading dataset...

📊 DATA ANALYSIS REPORT - BOOK CATALOG
--------------------------------------------------
💰 Average book price: £34.56

💎 The MOST EXPENSIVE book is:
   -> 'The Death of Humanity: and the Case for Life' (£58.11)

📉 The CHEAPEST book is:
   -> 'Patience' (£10.16)
--------------------------------------------------
```

### 3. Real-Time Price Monitoring (`monitor.py`)
Tracks a target and triggers an alert based on custom threshold logic.
```console
$ python monitor.py
[17:36:15] 🟢 Starting Monitor Task...
🎯 Target: a-light-in-the-attic_1000
💸 Target price: Under £60.0

[17:36:15] [Task 1] Checking status... [In stock (22 available)] | Price: £51.77

🚨 WEBHOOK ALERT: PRICE DROP DETECTED! 🚨
-> The book 'A Light in the Attic' dropped to £51.77!
-> Forwarding notification to Discord server... (Simulated)
```

---

## 🛠️ Installation

Ensure you have Python installed, then install the required dependencies:
```bash
pip install requests beautifulsoup4 pandas
```
