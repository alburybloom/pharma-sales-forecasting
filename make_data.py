import pandas as pd, numpy as np, os
os.makedirs('data/synthetic', exist_ok=True)
idx = pd.date_range('2021-01-01','2024-12-31', freq='W')
season = 10*np.sin(2*np.pi*idx.month/12)
trend = 0.5*pd.Series(range(len(idx)), index=idx)
noise = np.random.normal(0,5,len(idx))
sales = 200 + season + trend + noise
df = pd.DataFrame({'date': idx, 'sales': sales})
df.to_csv('data/synthetic/pharma_sales.csv', index=False)
print('Wrote data/synthetic/pharma_sales.csv')