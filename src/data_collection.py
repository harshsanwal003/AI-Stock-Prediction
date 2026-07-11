import os
import yfinance as yf

# Download stock data
df = yf.download(
    "AAPL",
    start="2020-01-01",
    end="2025-01-01",
    auto_adjust=True
)

# Flatten MultiIndex columns if present
if hasattr(df.columns, "levels"):
    df.columns = df.columns.get_level_values(0)

# Save Date as a normal column
df.reset_index(inplace=True)

# Create folder if needed
os.makedirs("data/raw", exist_ok=True)

# Save CSV
df.to_csv("data/raw/AAPL_stock_data.csv", index=False)

print(df.head())