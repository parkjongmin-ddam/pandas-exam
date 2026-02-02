import pandas as pd
import numpy as np

dates = pd.date_range('20240101', periods=6)
df = pd.DataFrame(np.random.randn(6, 4), index=dates, columns=list('ABCD'))

print("--- Original DataFrame ---")
print(df)

# 1. Selection by Label (loc)
print("\n--- Select by Label (loc) - First Row ---")
print(df.loc[dates[0]])

print("\n--- Select by Label (loc) - Multi-axis selection ---")
print(df.loc[:, ['A', 'B']])

# 2. Selection by Position (iloc)
print("\n--- Select by Position (iloc) - Row 3 ---")
print(df.iloc[3])

print("\n--- Select by Position (iloc) - Slices ---")
print(df.iloc[3:5, 0:2])

# 3. Boolean Indexing
print("\n--- Boolean Indexing (Values in A > 0) ---")
print(df[df['A'] > 0])

print("\n--- Boolean Indexing (Values > 0) ---")
print(df[df > 0])

# 4. Setting values
df2 = df.copy()
df2['E'] = ['one', 'one', 'two', 'three', 'four', 'three']
print("\n--- Adding a new column ---")
print(df2)

print("\n--- Filtering with 'isin' ---")
print(df2[df2['E'].isin(['two', 'four'])])
