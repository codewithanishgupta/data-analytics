import pandas as pd 

data = {
    "Name"  : ["Anish","Aayush","Annu","Priya","Simran","Kasvi","Scout","Love"],
    "Marks" : [98,88,56,76,89,96,65,45],
    "Roll"  : [1,2,3,4,5,6,7,8]
}


df = pd.DataFrame(data)

print(df)

print("\nHead methd.\n")
print(df.head())

print("\nInfo methd.\n")
print(df.info())

print("\ndescribe methd.\n")
print(df.describe())

print("\n tail method \n")
print(df.tail())

# Selecting Data

print("\nSelect a column:\n")
print(df["Marks"])

print("\nSelect multiple columns:\n")
print(df[["Marks","Roll"]])