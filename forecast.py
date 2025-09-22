import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
df = pd.read_csv('data/synthetic/pharma_sales.csv', parse_dates=['date'])
df = df.set_index('date')
model = SARIMAX(df['sales'], order=(1,1,1), seasonal_order=(1,1,1,52))
res = model.fit(disp=False)
print(res.summary())
pred = res.get_forecast(steps=26).predicted_mean
pred.to_csv('forecast.csv', header=['forecast'])