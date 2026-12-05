#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt # visualizing data
get_ipython().run_line_magic('matplotlib', 'inline')
import seaborn as sns


# In[2]:


df = pd.read_csv(r'C:\Users\LENOVO\OneDrive\Desktop\palak\PROJECT 2\archive (1)\Sample - Superstore.csv', encoding= 'unicode_escape')


# In[3]:


df.info()


# In[4]:


df.head()


# In[5]:


df.columns


# In[6]:


df.shape


# In[7]:


df.describe()


# In[8]:


df.isnull().sum()


# In[9]:


df.duplicated().sum()


# In[10]:


df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])


# In[11]:


df.dtypes


# In[12]:


total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_quantity = df['Quantity'].sum()
print("Total Quantity", total_quantity)
print("Total Profit", total_profit)
print("Total Sales:", total_sales)


# In[13]:


category_sales = df.groupby('Category') ['Sales'].sum()
print(category_sales)


# In[14]:


category_sales.plot(kind='bar', figsize=(8,5))

plt.title('Total Sales by Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.show()


# In[15]:


category_profit = df.groupby('Category')['Profit'].sum()
print(category_profit)


# In[16]:


category_profit.plot(kind='bar', figsize=(8,5))
plt.title('Total Profit By Category')
plt.ylabel('Total Profit')
plt.xlabel('Category')
plt.xticks(rotation=0)
plt.show()


# In[18]:


region_sales = df.groupby('Region')['Sales'].sum()
print(region_sales)


# In[19]:


region_sales.plot(kind = 'bar',figsize = (8,5))
plt.title('Total Sales By Region')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.xticks(rotation = 0)
plt.show()


# In[21]:


region_profit = df.groupby('Region')['Profit'].sum()
region_profit.plot(kind = 'bar' , figsize = (8,5))
plt.title('Total Profit By Region')
plt.xlabel('Region')
plt.ylabel('Total Profit')
plt.xticks(rotation = 0)
plt.show()


# In[22]:


region_analysis = df.groupby('Region').agg({'Sales': 'sum','Profit': 'sum'})

region_analysis['Profit Margin'] = (region_analysis['Profit'] /region_analysis['Sales']) * 100

print(region_analysis)


# In[23]:


region_analysis['Profit Margin'].plot(kind='bar',figsize=(8,5))

plt.title('Profit Margin by Region')
plt.xlabel('Region')
plt.ylabel('Profit Margin (%)')
plt.xticks(rotation=0)
plt.show()


# In[24]:


df['Month'] = df['Order Date'].dt.month
df['Year'] = df['Order Date'].dt.year


# In[25]:


monthly_sales = df.groupby('Month')['Sales'].sum()

print(monthly_sales)


# In[26]:


monthly_sales.plot(kind='line',figsize=(10,5),marker='o')

plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(range(1,13))
plt.grid(True)
plt.show()


# In[27]:


subcategory_sales = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False)

print(subcategory_sales)


# In[28]:


subcategory_sales.plot(kind='bar', figsize=(12,6))

plt.title('Sales by Sub-Category')
plt.xlabel('Sub-Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.show()


# In[29]:


subcategory_profit = df.groupby('Sub-Category')['Profit'].sum().sort_values(ascending=False)

print(subcategory_profit)


# In[30]:


subcategory_profit.plot(kind='bar', figsize=(12,6))

plt.title('Profit by Sub-Category')
plt.xlabel('Sub-Category')
plt.ylabel('Total Profit')
plt.xticks(rotation=45)
plt.show()


# In[31]:


loss_products = subcategory_profit[subcategory_profit < 0]

print(loss_products)


# In[32]:


df['Discount'].value_counts().sort_index()


# In[33]:


discount_analysis = df.groupby('Discount').agg({'Sales': 'sum','Profit': 'sum','Quantity': 'sum'})
print(discount_analysis)


# In[34]:


discount_analysis['Profit Margin'] = (discount_analysis['Profit'] /discount_analysis['Sales']) * 100
print(discount_analysis)


# In[35]:


discount_analysis['Profit'].plot(kind='bar',figsize=(10,5))
plt.title('Impact of Discount on Profit')
plt.xlabel('Discount Percentage')
plt.ylabel('Total Profit')
plt.show()


# In[36]:


discount_analysis = df.groupby('Discount').agg({'Sales': 'sum','Profit': 'sum','Quantity': 'sum','Order ID': 'count'})
discount_analysis['Average Profit'] = (discount_analysis['Profit'] /discount_analysis['Order ID'])
discount_analysis['Profit Margin'] = (discount_analysis['Profit'] /discount_analysis['Sales']) * 100
print(discount_analysis)


# In[37]:


discount_analysis['Average Profit'].plot(kind='bar',figsize=(10,5))
plt.title('Average Profit by Discount Level')
plt.xlabel('Discount')
plt.ylabel('Average Profit')
plt.axhline(y=0, color='red', linestyle='--')
plt.show()


# In[38]:


segment_analysis = df.groupby('Segment').agg({'Sales': 'sum','Profit': 'sum','Quantity': 'sum','Customer ID': 'nunique'})
print(segment_analysis)


# In[39]:


df['Customer ID'].nunique()


# In[40]:


segment_analysis['Sales'].plot(kind='bar',figsize=(8,5))
plt.title('Sales by Customer Segment')
plt.xlabel('Customer Segment')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.show()


# In[41]:


segment_analysis['Profit'].plot(kind='bar',figsize=(8,5))
plt.title('Profit by Customer Segment')
plt.xlabel('Customer Segment')
plt.ylabel('Total Profit')
plt.xticks(rotation=0)
plt.show()


# In[42]:


top_customers = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
print(top_customers)


# In[43]:


top_profit_customers = (df.groupby('Customer ID')['Profit'].sum().sort_values(ascending=False).head(10))
print(top_profit_customers)


# In[44]:


top_profit_customers.plot(kind='bar',figsize=(10,5))
plt.title('Top 10 Customers by Profit')
plt.xlabel('Customer ID')
plt.ylabel('Total Profit')
plt.xticks(rotation=45)
plt.show()


# In[45]:


total_orders = df['Order ID'].nunique()

aov = df['Sales'].sum() / total_orders

print("Total Orders:", total_orders)
print("Average Order Value:", round(aov, 2))


# In[46]:


order_analysis = df.groupby('Order ID').agg({'Sales': 'sum','Profit': 'sum','Quantity': 'sum','Customer ID': 'first','Order Date': 'first','Region': 'first','Segment': 'first'}).reset_index()
order_analysis.head()


# In[47]:


print("Total Sales:", df['Sales'].sum())

print("Total Profit:", df['Profit'].sum())

print("Total Orders:", df['Order ID'].nunique())

print("Total Customers:", df['Customer ID'].nunique())

print("Total Products:", df['Product ID'].nunique())

print("Profit Margin:",
      round(df['Profit'].sum() / df['Sales'].sum() * 100, 2), "%")


# In[49]:


df.to_csv('superstore_cleaned.csv', index=False)
order_analysis.to_csv('superstore_orders.csv', index=False)


# In[50]:


import os

print(os.path.abspath('superstore_cleaned.csv'))


# In[ ]:




