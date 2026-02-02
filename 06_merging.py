import pandas as pd
import numpy as np

# 1. Concat
df1 = pd.DataFrame(np.random.randn(10, 4))
pieces = [df1[:3], df1[3:7], df1[7:]]

print("--- Pieces to concat ---")
for i, piece in enumerate(pieces):
    print(f"Piece {i}:\n{piece}")

print("\n--- Concatenated DataFrame ---")
print(pd.concat(pieces))

# 2. Merge (Join)
left = pd.DataFrame({'key': ['foo', 'bar'], 'lval': [1, 2]})
right = pd.DataFrame({'key': ['foo', 'bar'], 'rval': [4, 5]})

print("\n--- Left DataFrame ---")
print(left)
print("\n--- Right DataFrame ---")
print(right)

print("\n--- Merged DataFrame (Inner Join on 'key') ---")
print(pd.merge(left, right, on='key'))

# 3. Merge with specific keys
left = pd.DataFrame({'key': ['foo', 'bar'], 'lval': [1, 2]})
right = pd.DataFrame({'key': ['foo', 'bar'], 'rval': [4, 5]})

print("\n--- Merge Example 2 ---")
print(pd.merge(left, right, on='key'))
