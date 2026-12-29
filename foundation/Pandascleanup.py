
import pandas as pd
import numpy as np

data = pd.read_csv(r"cleanup file\orders_messy.csv" , index_col="order_id")

#update the product and categories with the correct values
fdata = data[data["product"].notnull() & data["category"].notnull()]
fdata["product"] = fdata["product"].str.lower().str.strip()
fdata["category"] = fdata["category"].str.lower().str.strip()
fdata["status"] = fdata["status"].str.lower().str.strip()

#group the data by product and category and sum the quantity
gdata = fdata.groupby(["product", "category"])["quantity"].sum().reset_index()
#print(gdata.head())

#update the date wirh the correct format
fdata["order_date"] = pd.to_datetime(fdata["order_date"], format="mixed")
#print(fdata["order_date"].head())  print the date with the correct format same formate

#prinnt the occurence of each category in the data
#print(fdata["category"].value_counts())
#print(fdata.groupby("category")["category"].count())

#print the rows with missing values in the discount_pct and payment_method columns
print(fdata[fdata["discount_pct"].isna() | fdata["payment_method"].isna()])

#clean up the missing values by filling them with the mean for discount_pct and "Unknown" for payment_method
fdata.fillna({"discount_pct": fdata["discount_pct"].mean(), "payment_method": "Unknown"}, inplace=True)
print(fdata[fdata["discount_pct"].isna() | fdata["payment_method"].isna()])

print(fdata.isna().sum())  
#print the number of missing values in each column


