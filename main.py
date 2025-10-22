import logging as lg
import pandas as pd
import matplotlib.pyplot as plt
from cleaner import clean_csv


lg.basicConfig(
                filename="outputs/log.log",
                level=lg.INFO,
                format="%(asctime)s - %(levelname)s - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
                )

input_file = "data/raw_sales.csv"

output_file = "data/cleaned_sales.csv"

clean_csv(input_file, output_file)

df = pd.read_csv(output_file)

lg.info("Summarization started: ")

total = df["Total"].sum()
lg.info("Total sales: %f", total)
print(f"Total Sale: {total}$")

transaction_number = len(df["Total"])
lg.info("Total transactions: %d", transaction_number)
print(f"Total transactions: {transaction_number}")

average_order_value = total / transaction_number
lg.info("Average order value: %f$", average_order_value)
print(f"Average order value: {average_order_value}$")

unique_products = df["Product"].unique()
lg.info("Unique products: %s", unique_products)
lg.info("Number of unique products: %d", len(unique_products))
print(f"Unique products: {unique_products}")
print(f"Number of unique products: {len(unique_products)}")

product_total = df.groupby("Product")["Total"].sum().sort_values(ascending=False)
lg.info("Top selling products:\n %s", product_total.head(5))
print(f"Top selling products:\n {product_total.head(5)}")


with open("outputs/summary.txt", "w", encoding="utf-8") as f:
    f.write(f"Total Sale: {total}$\n")
    f.write(f"Total transactions: {transaction_number}\n")
    f.write(f"Average order value: {average_order_value}$\n")
    f.write(f"Unique products: {unique_products}\n")
    f.write(f"Number of unique products: {len(unique_products)}\n")
    f.write(f"Top selling products:\n {product_total.head(5)}")
            


x = unique_products
y = product_total
z = df["Product"].value_counts()


plt.figure(figsize=(10, 6))

plt.bar(y.index, y.values)

plt.title("Top sales", 
          fontsize=20,
          fontweight="bold"
          )

plt.xlabel("Product", 
           fontsize=10
           )

plt.ylabel("Total sales", 
           fontsize=10
           )

plt.tight_layout()

plt.xticks(rotation=45)

plt.grid(axis="y", linestyle="dashed", alpha=0.8)

lg.info("Visualization started.")

plt.savefig("outputs/chart.png")

lg.info("Visualization saved.")

plt.show()
