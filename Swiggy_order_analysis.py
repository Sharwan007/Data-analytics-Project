import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


file_path = 'swiggy_data.xlsx'
df = pd.read_excel(file_path)

Total_Sales = df['Price (INR)'].sum()
print('Total Sales (INR):', round(Total_Sales, 2))
Average_Rating = df['Rating'].mean()
print('Average Rating:', round(Average_Rating, 2))
Average_Order_Value = df['Price (INR)'].mean()
print('Average Order Value (INR):', round(Average_Order_Value, 2))
Total_Orders = df.shape[0]
print('Total Orders:', Total_Orders)


### Chart 1: Monthly Sales Trend

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month'] = df['Order Date'].dt.to_period('M').astype(str)
monthly_sales = df.groupby('Month')['Price (INR)'].sum().reset_index()

plt.figure()
plt.plot(monthly_sales['Month'].astype(str), monthly_sales['Price (INR)'])
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales (INR)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

### Chart 2: Daily Sales Trend
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Day'] = df['Order Date'].dt.day_name()
daily_sales = (df.groupby('Day')['Price (INR)'].sum().reindex(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]))

plt.figure(figsize=(10,5))
plt.bar(daily_sales.index, daily_sales.values)
plt.title('Daily Sales Trend')
plt.xlabel('Day')
plt.ylabel('Total Sales (INR)')
plt.xticks(rotation=30)

plt.show()

### Total Sales by Cuisine

Non_veg_food_Keywords = ['chicken', 'mutton', 'fish', 'egg', 'prawn', 'meat', 'biryani', 'kabab','kebab','non veg','non-veg ','nonveg']

df['Cuisine'] = np.where(df['Item Name'].str.lower().str.contains('|'.join(Non_veg_food_Keywords)), 'Non-Veg', 'Veg')