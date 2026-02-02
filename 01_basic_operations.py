import pandas as pd
import numpy as np

# 1. Creating a Series
# Series is a one-dimensional labeled array capable of holding any data type.
s = pd.Series([1, 3, 5, np.nan, 6, 8])
print("--- Series ---")
print(s)

# 2. Creating a DataFrame
# DataFrame is a 2-dimensional labeled data structure with columns of potentially different types.

# Creating from a dictionary of lists
data = {
    'Name': ['John', 'Anna', 'Peter', 'Linda'],
    'Age': [28, 24, 35, 32],
    'City': ['New York', 'Paris', 'Berlin', 'London']
}
df = pd.DataFrame(data)

print("\n--- DataFrame from Dictionary ---")
print(df)

# Creating from a numpy array with date index
dates = pd.date_range('20240101', periods=6)
df2 = pd.DataFrame(np.random.randn(6, 4), index=dates, columns=list('ABCD'))

print("\n--- DataFrame with Date Index and Random Data ---")
print(df2)

# 3. Viewing Column Types
print("\n--- Data Types ---")
print(df.dtypes)
