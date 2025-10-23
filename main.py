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

total_sales = df["Total"].sum()
lg.info("Total sales: %f", total_sales)
print(f"Total Sale: {total_sales:.2f}$")

transaction_number = len(df["Total"])
lg.info("Total transactions: %d", transaction_number)
print(f"Total transactions: {transaction_number}")

average_order_value = total_sales / transaction_number
lg.info("Average order value: %f$", average_order_value)
print(f"Average order value: {average_order_value:.2f}$")

unique_products = df["Product"].unique()
lg.info("Unique products: %s", unique_products)
lg.info("Number of unique products: %d", len(unique_products))
print(f"Unique products: {unique_products}")
print(f"Number of unique products: {len(unique_products)}")

product_total = df.groupby("Product")["Total"].sum().sort_values(ascending=False)
lg.info("Top selling products:\n %s", product_total.head(5))
print(f"Top selling products:\n {product_total.head(5)}")


with open("outputs/summary.txt", "w", encoding="utf-8") as f:
    f.write(f"Total Sale: {total_sales}$\n")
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

plt.savefig("outputs/sales_by_product.png")

plt.show()

df["Parsed_date"] = pd.to_datetime(df["Parsed_date"], errors="coerce")
monthly_sales = df.groupby(df["Parsed_date"].dt.to_period("M"))["Total"].sum()
monthly_sales.index = monthly_sales.index.to_timestamp()
monthly_sales.plot(marker=".", markersize=10, figsize=(10,5), title="Sales by month")

plt.ylabel("Total Sales ($)")
plt.xlabel("Month")
plt.tight_layout()
plt.savefig("outputs/sales_by_month.png")

lg.info("Visualization saved.")

plt.show()
