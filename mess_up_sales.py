import pandas as pd
import numpy as np
import random

df = pd.read_csv("sales_clean_new12.csv")

# introduce missing values
for col in ["Customer Name", "Product", "Quantity", "Price", "Discount", "Total"]:
    df.loc[df.sample(frac=0.05).index, col] = np.nan

# mess up casing and spacing
df["Customer Name"] = df["Customer Name"].apply(lambda x: f"  {x.lower()} " if isinstance(x, str) and random.random() < 0.4 else x)
df["Product"] = df["Product"].apply(lambda x: x.upper() if isinstance(x, str) and random.random() < 0.3 else x)

# replace some prices and quantities with words
df.loc[df.sample(frac=0.02).index, "Quantity"] = "two"
df.loc[df.sample(frac=0.02).index, "Price"] = "ten"

# random date formats
df["Date"] = df["Date"].astype(str)
df.loc[df.sample(frac=0.05).index, "Date"] = df["Date"].apply(
    lambda x: x.replace("-", "/") if random.random() < 0.5 else x.replace("-", ".")
)
df.loc[df.sample(frac=0.01).index, "Date"] = "March 17 2024"

df.to_csv("sales_messy_new12.csv", index=False)
print("⚠️ Generated messy sales_messy.csv (lots of issues!)")
