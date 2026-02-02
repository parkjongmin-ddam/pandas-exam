import pandas as pd
import numpy as np

df = pd.DataFrame({
    'A': ['foo', 'bar', 'foo', 'bar', 'foo', 'bar', 'foo', 'foo'],
    'B': ['one', 'one', 'two', 'three', 'two', 'two', 'one', 'three'],
    'C': np.random.randn(8),
    'D': np.random.randn(8)
})

print("--- Original DataFrame ---")
print(df)

# 1. Grouping and then applying the sum function to the resulting groups
print("\n--- Group by 'A' and sum ---")
# Explicitly selecting numeric columns for sum to avoid future errors if strings exist
print(df.groupby('A')[['C', 'D']].sum())

# 2. Grouping by multiple columns form a hierarchical index
print("\n--- Group by 'A' and 'B' and sum ---")
print(df.groupby(['A', 'B'])[['C', 'D']].sum())

# 3. Applying multiple aggregation functions
print("\n--- Group by 'A' with mean and max ---")
print(df.groupby('A')[['C', 'D']].agg(['mean', 'max']))
