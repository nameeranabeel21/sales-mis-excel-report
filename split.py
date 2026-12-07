import pandas as pd

df = pd.read_csv("superstore.csv", encoding="latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"])

# keep only the latest year
year = df["Order Date"].dt.year.max()
df = df[df["Order Date"].dt.year == year]

# save one file per month
for month, data in df.groupby(df["Order Date"].dt.strftime("%Y-%m")):
    data.to_csv(f"Monthly_Data/sales_{month}.csv", index=False, date_format="%Y-%m-%d", encoding="utf-8-sig")
    print(month, len(data), "rows")