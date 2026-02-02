import pandas as pd
import numpy as np

# Create dataframe with missing values
dates = pd.date_range('20240101', periods=6)
df = pd.DataFrame(np.random.randn(6, 4), index=dates, columns=list('ABCD'))

# Reindexing allows you to change/add/delete the index on a specified axis.
df1 = df.reindex(index=dates[0:4], columns=list(df.columns) + ['E'])
df1.loc[dates[0]:dates[1], 'E'] = 1

print("--- DataFrame with Missing Data ---")
print(df1)

# 1. Drop rows with missing data
print("\n--- Dropna (Drop rows with any NaNs) ---")
print(df1.dropna(how='any'))

# 2. Fill missing data
print("\n--- Fillna (Fill NaNs with value 5) ---")
print(df1.fillna(value=5))

# 3. Get boolean mask where values are nan
print("\n--- Isna (Boolean mask) ---")
print(pd.isna(df1))
