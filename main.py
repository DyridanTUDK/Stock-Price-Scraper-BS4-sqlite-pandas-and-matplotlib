import sqlite3
import requests
import time
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.google.com/"
}

conn = sqlite3.connect("stock.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS stock (
        stock TEXT,
        price REAL,
        percentage REAL,
        scraped_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
""")

url = "https://tradingeconomics.com/stocks"

while True:
    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        print("Failed:", response.status_code)
        time.sleep(300)
        continue

    soup = BeautifulSoup(response.content, "html.parser")
    rows = soup.find_all("tr")

    for row in rows[1:10]:  # skip header row
        try:
            symbol = row.find("b").get_text(strip=True)
            price = float(row.find("td", id="p").get_text(strip=True))
            percentage = float(
                row.find("td", id="pch").get_text(strip=True).replace("%", "")
            )

            cur.execute(
                "INSERT INTO stock (stock, price, percentage) VALUES (?, ?, ?)",
                (symbol, price, percentage)
            )

            print(symbol, price, percentage)

        except Exception as e:
            continue

    conn.commit()
    time.sleep(15)
