import pandas as pd
import numpy as np

# 1. Resampling
rng = pd.date_range('1/1/2024', periods=100, freq='S')
ts = pd.Series(np.random.randint(0, 500, len(rng)), index=rng)

print("--- Original Time Series (First 5) ---")
print(ts.head())

print("\n--- Resampled (Sum every 5 minutes - simulated here as 10s for brevity) ---")
# Resample to 10 seconds and sum
print(ts.resample('10s').sum())

# 2. Time Zone Representation
rng = pd.date_range('3/6/2024 00:00', periods=5, freq='D')
ts = pd.Series(np.random.randn(len(rng)), index=rng)
print("\n--- Time Zone (UTC) ---")
ts_utc = ts.tz_localize('UTC')
print(ts_utc)

print("\n--- Time Zone Conversion (US/Eastern) ---")
print(ts_utc.tz_convert('US/Eastern'))
