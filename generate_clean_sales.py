import pandas as pd
import numpy as np
import random

# reproducible randomness
random.seed(42)
np.random.seed(42)

names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hank", "Ivy", "Jake"]
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Chair", "Desk", "Cable", "Headset"]

data = {
    "Customer Name": np.random.choice(names, 500),
    "Product": np.random.choice(products, 500),
    "Quantity": np.random.randint(1, 5, 500),
    "Price": np.random.choice([10, 15, 20, 25, 30, 35, 40], 500),
    "Discount": np.random.choice([0, 0.05, 0.1, 0.2], 500),
}

df = pd.DataFrame(data)
df["Total"] = df["Quantity"] * df["Price"] * (1 - df["Discount"])

# add random date range
df["Date"] = pd.date_range("2024-01-01", periods=500, freq="D")

df.to_csv("sales_clean_new12.csv", index=False)
print("✅ Generated sales_clean.csv")
