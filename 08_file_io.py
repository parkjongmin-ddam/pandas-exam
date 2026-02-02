import pandas as pd
import numpy as np
import os

# Create sample data
df = pd.DataFrame(np.random.randn(10, 4), columns=list('ABCD'))

# 1. Writing to CSV
csv_file = 'foo.csv'
df.to_csv(csv_file)
print(f"--- Data written to {csv_file} ---")

# 2. Reading from CSV
print(f"\n--- Reading from {csv_file} ---")
df_read = pd.read_csv(csv_file, index_col=0) # Index_col=0 implies the first column is the index
print(df_read.head())

# Cleanup (optional, keeping it for the user to see the file)
# os.remove(csv_file)

# 3. Writing/Reading Excel (Requires openpyxl)
# try:
#     excel_file = 'foo.xlsx'
#     df.to_excel(excel_file, sheet_name='Sheet1')
#     print(f"\n--- Data written to {excel_file} ---")
#     df_excel = pd.read_excel(excel_file, 'Sheet1', index_col=0)
#     print(f"--- Reading from {excel_file} ---")
#     print(df_excel.head())
# except ImportError:
#     print("\n[NOTE] 'openpyxl' library is needed for Excel operations.")
