"""Creates a deliberately messy practice sales file (made-up data)."""
import numpy as np, pandas as pd

rng = np.random.default_rng(42)
n = 500
prices = {"Keyboard": 900, "Mouse": 450, "Monitor": 8500, "Webcam": 2200}
product = rng.choice(list(prices), n)
df = pd.DataFrame({
    "Order ID": np.arange(1001, 1001 + n),
    "Date": (pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 360, n), "D")).strftime("%Y-%m-%d"),
    "Region": rng.choice(["North", "South", "East", "West", " north ", "SOUTH"], n),
    "Product": product,
    "Quantity": rng.integers(1, 6, n).astype(float),
    "Price": [prices[p] for p in product],
})
df.loc[rng.choice(n, 15, replace=False), "Quantity"] = np.nan
df.loc[rng.choice(n, 10, replace=False), "Region"] = np.nan
df = pd.concat([df, df.sample(20, random_state=1)])
df.to_csv("messy_sales.csv", index=False)
