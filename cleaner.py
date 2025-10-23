import pandas as pd
import logging as lg
from dateutil import parser


lg.basicConfig(
                filename="outputs/log.log",
                level=lg.INFO,
                format="%(asctime)s - %(levelname)s - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
                )


def name_handler(df):
    names = {
        "customer": "Customer Name",
        "customername": "Customer Name",
        "cust_name": "Customer Name",
        "customer_name": "Customer Name",
        "prod": "Product",
        "item": "Product"
    }

    df = df.rename(columns={k: v for k, v in names.items() if k in df.columns})
    cols = [c for c in ["Customer Name", "Product"] if c in df.columns]
    for col in cols:
        df[col] = df[col].str.strip().str.lower()

    return df


def number_converter(df):
    numbers = {
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
        "none": 0
    }

    number_column = {
        "Units": "Quantity",
        "Rate": "Price",
        "Cost": "Price",
        "Sale": "Discount"
    }

    df = df.rename(columns={k: v for k, v in number_column.items() if k in df.columns})

    cols = [c for c in ["Quantity", "Price", "Discount", "Total"] if c in df.columns]
    for col in cols:
        df[col] = df[col].replace(numbers)

    return df


def number_numerator(df):
    cols = [c for c in ["Quantity", "Price", "Discount", "Total"] if c in df.columns]
    for col in cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


def missing_calculator(df):
    df = df.copy()  # ensure safe assignments
    
    cols = ["Quantity", "Price", "Discount", "Total"]
    if not all(c in df.columns for c in cols):
        return df

    # Fill missing Quantity
    safe = (df["Total"].notna()) & (df["Price"].notna()) & (df["Discount"].notna())
    mask_Q = df["Quantity"].isna() & safe
    # print("Quantity fill rows:", mask_Q.sum())
    df.loc[mask_Q, "Quantity"] = df.loc[mask_Q, "Total"] / (df.loc[mask_Q, "Price"] * (1 - df.loc[mask_Q, "Discount"]))

    # Fill missing Price
    safe = (df["Quantity"].notna()) & (df["Total"].notna()) & (df["Discount"].notna())
    mask_P = df["Price"].isna() & safe
    # print("Price fill rows:", mask_P.sum())
    df.loc[mask_P, "Price"] = df.loc[mask_P, "Total"] / (df.loc[mask_P, "Quantity"] * (1 - df.loc[mask_P, "Discount"]))

    # Fill missing Discount
    safe = (df["Quantity"].notna()) & (df["Price"].notna()) & (df["Total"].notna())
    mask_D = df["Discount"].isna() & safe
    # print("Discount fill rows:", mask_D.sum())
    df.loc[mask_D, "Discount"] = 1 - (df.loc[mask_D, "Total"] / (df.loc[mask_D, "Quantity"] * df.loc[mask_D, "Price"]))

    # Fill missing Total
    safe = (df["Quantity"].notna()) & (df["Price"].notna()) & (df["Discount"].notna())
    mask_T = df["Total"].isna() & safe
    # print("Total fill rows:", mask_T.sum())
    df.loc[mask_T, "Total"] = df.loc[mask_T, "Quantity"] * df.loc[mask_T, "Price"] * (1 - df.loc[mask_T, "Discount"])

    return df


def duplicate_cleaner(df):
    cols = [c for c in ["Customer Name", "Product", "Quantity", "Price", "Date"] if c in df.columns]
    df = df.drop_duplicates(subset=cols)

    return df


def date_fixer(df):
    date_name = {
        "Date": "Date",
        "date": "Date",
        "Dates": "Date",
        "dates": "Date"
    }

    df = df.rename(columns={k: v for k, v in date_name.items() if k in df.columns})
    
    if "Date" in df.columns:
        df["Date"] = df["Date"].astype(str).str.strip().str.replace(r"[/.]", "-", regex=True)
        df["Parsed_date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Parse_date_fail"] = df["Parsed_date"].isna() & df["Date"].notna()
    
    else:
        return df
    
    mask = df["Parsed_date"].isna() & df["Date"].notna()
    df.loc[mask, "Parsed_date"] = df.loc[mask, "Date"].apply(lambda x: parser.parse(x, fuzzy=True) if isinstance(x, str) else pd.NaT)
    df["Parsed_date"] = pd.to_datetime(df["Parsed_date"], errors="coerce")

    return df


def missing_filler(df):
    for col in df.select_dtypes(include=object):
        df[col] = df[col].fillna("Unknown")

    return df


def clean_csv(input_file, output):
    lg.info("Cleaning started.")
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        lg.error("%s does not exist.", input_file)
        print(f"{input_file} does not exist.")
        return

    missing_i = df.isna().sum()
    missing_i_count = df.isna().sum().sum()

    for step in [name_handler, number_converter, number_numerator, missing_calculator,
             duplicate_cleaner, date_fixer, missing_filler]:
        try:
            df = step(df)
        except Exception as e:
            lg.error("%s failed: %s", step, e)
            print(f"⚠️ {step.__name__} failed: {e}")


    # print(df[df.isnull().any(axis=1)])
    # print(df.to_string())

    missing_f = df.isna().sum()
    missing_f_count = df.isna().sum().sum()


    lg.info("initially missing:\n%s\ntotal missing: %s", missing_i, missing_i_count)
    lg.info("finally missing:\n%s\ntotal missing: %s", missing_f, missing_f_count)
    

    print(f"initially missing:\n{missing_i}\ntotal missing: {missing_i_count}")
    print(f"finally missing:\n{missing_f}\ntotal missing: {missing_f_count} ")
    fixed = missing_i_count - missing_f_count
    print(f"fixed values: {fixed}")
    lg.info("fixed values: %d", fixed)
    if missing_f_count > 0:
        lg.warning("%d values still missing", missing_f_count)

    lg.info("Cleaning done.")

    
    df.to_csv(output, index=False, na_rep="")


if __name__ == "__main__":
    clean_csv("data/raw_sales.csv", "data/cleaned_sales.csv")

    df = pd.read_csv("data/cleaned_sales.csv")

    df = df.drop("Parsed_date", axis=1)

    # print(df.to_string())

    missing = df[df.isnull().any(axis=1)]

    # print(missing)
