import pandas as pd

df = pd.read_csv("data.csv")
# print(df)

# print(df.head())
# df.info()

# df = pd.read_csv("data.csv", sep=";")
# print(df)


# print(pd.read_csv("data.csv", skiprows=2))

# print(pd.read_csv("data.csv", usecols=["customer_name", "product"]))


# df2 = pd.read_excel("read_file.xlsx")
# print(df2)
# pd.read_excel("data.xlsx", sheet_name="Sheet1")
# pd.ExcelFile("data.xlsx").sheet_names



# print(pd.read_csv("data.csv", na_values=["NA", "missing", "-"]))


pd.read_csv(
    "data.csv",
    dtype={"price": float, "quantity": int}
)



pd.read_csv("data.csv", chunksize=10000)

