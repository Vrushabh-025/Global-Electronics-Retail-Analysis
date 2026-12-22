import pandas as pd

Sales = pd.read_csv('Retail & E-Commerce/Sales.csv')
products = pd.read_csv("Retail & E-Commerce/Products.csv")
customers = pd.read_csv("Retail & E-Commerce/Customers.csv", encoding= "latin1", keep_default_na=False)
stores = pd.read_csv("Retail & E-Commerce/Stores.csv")


#Sales.info()
print("################################################")
# # print(Sales)
# print(Sales.head())
# print(Sales.isna().sum())
#print("Dataset shape :",Sales.shape)
# print(" Columns :",Sales.columns)


missing_values = Sales.isnull().sum() #print(sales.isna().sum())
print(missing_values)

print("################################################")

duplicates = Sales.duplicated().sum()
print(duplicates)



print("################################################")
print("#################### Fixing Data Types")

for col in ["Order Date", "Delivery Date"]:
    Sales[col] = pd.to_datetime(Sales[col], format="%m/%d/%Y")

for col in ["Unit Cost USD", "Unit Price USD"]:
    products[col] = products[col].str.replace("[$, ]", "", regex=True).astype(float)

print("######## Merging and creating 1 table ######")

df = (Sales
      .merge(products, on="ProductKey", how="left")
      .merge(customers[["CustomerKey", "Gender", "City", "Country", "Continent", "Birthday"]],
             on="CustomerKey", how="left")
      .merge(stores[["StoreKey", "Country"]].rename(columns={"Country": "Store Country"}),
             on="StoreKey", how="left"))


print("######## Creating New Columns ######")

df["Revenue USD"] = df["Quantity"] * df["Unit Price USD"]
print(df["Revenue USD"])

df["Profit USD"] = df["Revenue USD"] - df["Quantity"] * df["Unit Cost USD"]
df["Channel"] = df["StoreKey"].apply(lambda k: "Online" if k == 0 else "In-store")
df["Delivery Days"] = (df["Delivery Date"] - df["Order Date"]).dt.days  # blank for in-store

print("########### Exporting file")

df.to_csv("Sales_cleaned.csv", index=False)
print("Rows:", len(df))
