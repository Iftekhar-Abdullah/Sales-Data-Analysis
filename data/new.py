import pandas as pd

df = pd.read_csv("data/cleaned_sales.csv")
print(df["Parsed_date"].dtype)