import pandas as pd

df = pd.read_csv("data/sales.csv")

print(df)

print("Total records:", len(df))

print("Columns:", df.columns.tolist())