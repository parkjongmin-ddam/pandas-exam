import pandas as pd
import numpy as np

# Create a sample DataFrame
dates = pd.date_range('20240101', periods=6)
df = pd.DataFrame(np.random.randn(6, 4), index=dates, columns=list('ABCD'))

print("--- Original DataFrame ---")
print(df)

# 1. Viewing the top and bottom rows
print("\n--- Head (First 2 rows) ---")
print(df.head(2))

print("\n--- Tail (Last 2 rows) ---")
print(df.tail(2))

# 2. Display the index and columns
print("\n--- Index ---")
print(df.index)

print("\n--- Columns ---")
print(df.columns)

# 3. Quick statistic summary of your data
print("\n--- Describe (Statistics) ---")
print(df.describe())

# 4. Transposing your data
print("\n--- Transposed Data ---")
print(df.T)

# 5. Sorting by an axis and by values
print("\n--- Sort by Axis (Descending columns) ---")
print(df.sort_index(axis=1, ascending=False))

print("\n--- Sort by Values (Column B) ---")
print(df.sort_values(by='B'))
