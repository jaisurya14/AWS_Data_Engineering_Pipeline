import pandas as pd

def transform(df):
    df["total_price"] = df["price"] * df["quantity"]

    df["date"] = pd.to_datetime(df["date"])

    df = df.drop_duplicates()

    print("Data transformed")
    return df
