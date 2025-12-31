import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

DB_PATH = "stock.db"
STOCK_NAME = "US500"
REFRESH_SECONDS = 1

# -------------------------------
# Function to fetch latest data
# -------------------------------
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(
        "SELECT stock, price, percentage, scraped_at FROM stock WHERE stock = ?",
        conn,
        params=(STOCK_NAME,)
    )
    conn.close()

    if df.empty:
        return df

    df["scraped_at"] = pd.to_datetime(df["scraped_at"])
    df = df.sort_values("scraped_at")
    return df


# -------------------------------
# Matplotlib setup
# -------------------------------
fig, ax = plt.subplots()

def update(frame):
    df = load_data()
    if df.empty:
        return

    ax.clear()
    ax.plot(df["scraped_at"], df["price"])
    ax.set_title(f"{STOCK_NAME} Price (Live)")
    ax.set_xlabel("Time")
    ax.set_ylabel("Price")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()


# -------------------------------
# Start animation
# -------------------------------
ani = FuncAnimation(
    fig,
    update,
    interval=REFRESH_SECONDS * 1000
)

plt.show()
