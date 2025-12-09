import pandas as pd # type: ignore

# 1. Load dataset
df=pd.read_csv("sales.csv")

# 2. Remove duplicates
df=df.drop_duplicates()

# 3. Handle missing prices → fill with average price per product
df['price'] = df.groupby('product')['price'].transform(
    lambda x: x.fillna(x.mean())
)

# If still missing (e.g., product appears once): fill with overall mean
df['price'] = df['price'].fillna(df['price'].mean())

# 4. Handle missing dates → fill with most common date

df["date"] = df["date"].replace(" ",pd.NA)

df["date"] = pd.to_datetime(df["date"], errors='coerce')

df["date"] = df["date"].fillna(df["date"].mode()[0])

# 5. Create total revenue column
df['total'] = df['quantity'] * df['price']

# 6. Sort by highest total
df_sorted = df.sort_values('total', ascending=False)

# 7. Save cleaned file

df_sorted.to_csv("cleaned_sales.csv", index=False)

print(df_sorted)
