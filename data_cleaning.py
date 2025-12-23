import pandas as pd
import numpy as np

# read the data
df = pd.read_csv('dirty_cafe_sales.csv')
df.head()

#shape of the data
df.shape

# info of the data
df.info()

# describe of the data
df.describe()

# data type
print('-- Before --', df.dtypes)

df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Price Per Unit'] = pd.to_numeric(df['Price Per Unit'], errors='coerce')
df['Total Spent'] = pd.to_numeric(df['Total Spent'], errors='coerce')
df['Transaction Date'] = pd.to_datetime(df['Transaction Date'], errors='coerce')

print('-- After --', df.dtypes)

# Find missing value 
print('-- Before --', df.isnull().sum())


# -- Item --

price_map = {
    1.0: 'Cookie',
    1.5: 'Tea',
    2.0: 'Coffee',
    3.0: 'Juice',   # Most common item for $3
    4.0: 'Sandwich',# Most common item for $4
    5.0: 'Salad'
}

mask_broken = df['Item'].isna() | df['Item'].isin(['UNKNOWN', 'ERROR', 'nan'])
df.loc[mask_broken, 'Item'] = df.loc[mask_broken, 'Price Per Unit'].map(price_map)
df['Item'] = df['Item'].fillna('Unknown')

# -- Quantity --

mask = df['Quantity'].isna() & df['Total Spent'].notna() & df['Price Per Unit'].notna()
df.loc[mask, 'Quantity'] = df.loc[mask, 'Total Spent'] / df.loc[mask, 'Price Per Unit']

# -- Price Per Unit --

mask = df['Price Per Unit'].isna() & df['Total Spent'].notna() & df['Quantity'].notna()
df.loc[mask, 'Price Per Unit'] = df.loc[mask, 'Total Spent'] / df.loc[mask, 'Quantity']

# -- Total Spent --

mask = df['Total Spent'].isna() & df['Quantity'].notna() & df['Price Per Unit'].notna()
df.loc[mask, 'Total Spent'] = df.loc[mask, 'Quantity'] * df.loc[mask, 'Price Per Unit']

# -- Payment Method --

df['Payment Method'] = df['Payment Method'].replace(['ERROR', 'UNKNOWN'], 'Unknown')
df['Payment Method'] = df['Payment Method'].fillna('Unknown')

# -- Location --

df['Location'] = df['Location'].replace(['ERROR', 'UNKNOWN'], 'Unknown')
df['Location'] = df['Location'].fillna('Unknown')

# -- Transaction Date --

df['Transaction Date'] = df['Transaction Date'].replace(['ERROR', 'UNKNOWN'], 'Unknown')
df['Transaction Date'] = df['Transaction Date'].fillna('Unknown')

# -- Drop the reamin missing vlaues --
df.dropna(subset=['Quantity', 'Price Per Unit', 'Total Spent'], inplace=True)

print('-- After --', df.isnull().sum())

# find the duplicate
print(f"Duplicates found: {df.duplicated().sum()}")

# Remove them
df.drop_duplicates(inplace=True)

# Look for negative numbers or zero
print(df[df['Total Spent'] <= 0])

# Look for crazy high quantities (e.g., more than 10)
print(df[df['Quantity'] > 10])

# Final look
df.head()

# Create new copy
df.to_csv('clean_cafe_sales.csv')