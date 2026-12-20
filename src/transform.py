
def transform_customers(df):

    # Remove duplicate customers
    cleaned_df = df.drop_duplicates(subset=["customer_id"]).copy()

    # Remove missing mandatory values
    cleaned_df = cleaned_df.dropna(
        subset=["customer_id", "customer_name"]
    )

    # Remove unwanted spaces
    cleaned_df["customer_id"] = cleaned_df["customer_id"].str.strip()
    cleaned_df["customer_name"] = cleaned_df["customer_name"].str.strip()
    cleaned_df["city"] = cleaned_df["city"].str.strip()

    return cleaned_df


def transform_products(df):

    # Remove duplicate products
    cleaned_df = df.drop_duplicates(subset=["product_name"]).copy()

    # Remove missing mandatory values
    cleaned_df = cleaned_df.dropna(
        subset=["product_name", "current_price"]
    )

    # Remove unwanted spaces
    cleaned_df["product_name"] = cleaned_df["product_name"].str.strip()
    cleaned_df["category"] = cleaned_df["category"].str.strip()
    cleaned_df["brand"] = cleaned_df["brand"].str.strip()

    # Remove invalid prices
    cleaned_df = cleaned_df[cleaned_df["current_price"] >= 0]

    return cleaned_df
