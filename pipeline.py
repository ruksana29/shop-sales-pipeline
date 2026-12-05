import pandas as pd  
import sqlite3 

df=pd.read_csv("sales_raw.csv")
df.columns=[c.strip().lower() for c in df.columns]
df['customer']= df['customer'].str.strip().str.title()
df['region']=df['region'].str.strip().str.title()
df['date']=pd.to_datetime(df['date'],format='mixed', dayfirst=True)
df=df.drop_duplicates()
df=df.dropna(subset=['customer'])
df['price']=df['price'].fillna(0)
print("Clean data:")
print(df)


conn=sqlite3.connect("shop.db")
df.to_sql("clean_sales", conn, if_exists="replace", index=False)
print("Loaded to shop.db")