import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Clean data and extract time features
df = pd.read_csv('uber.csv').dropna().drop_duplicates()
df = df[df.fare_amount > 0].copy()
for c in ['pickup_latitude', 'dropoff_latitude']:
    df = df[df[c].between(-90, 90)]
for c in ['pickup_longitude', 'dropoff_longitude']:
    df = df[df[c].between(-180, 180)]
# Haversine distance in kilometres
lat1, lat2 = np.radians(df.pickup_latitude), np.radians(df.dropoff_latitude)
dlat = lat2 - lat1
dlon = np.radians(df.dropoff_longitude - df.pickup_longitude)
a = np.sin(dlat/2)**2 + np.cos(lat1)*np.cos(lat2)*np.sin(dlon/2)**2
df['distance'] = 6371 * 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))
t = pd.to_datetime(df.pickup_datetime, errors='coerce', utc=True)
df['hour'], df['weekday'] = t.dt.hour, t.dt.dayofweek
cols = ['distance', 'hour', 'weekday', 'passenger_count']
df = df[cols + ['fare_amount']].dropna()
train, test = train_test_split(df, test_size=0.2, random_state=42)
# Identify fare outliers using training-set IQR; retain test set unchanged
q1, q3 = train.fare_amount.quantile([0.25, 0.75])
iqr = q3 - q1
mask = train.fare_amount.between(q1-1.5*iqr, q3+1.5*iqr)
print('Training outliers:', (~mask).sum())
train = train[mask]
print('Correlation:\n', train.corr())
for model in [LinearRegression(), RandomForestRegressor(n_estimators=50, random_state=42, n_jobs=-1)]:
    model.fit(train[cols], train.fare_amount)
    pred = model.predict(test[cols])
    print(type(model).__name__, 'R2:', r2_score(test.fare_amount, pred),
          'RMSE:', np.sqrt(mean_squared_error(test.fare_amount, pred)),
          'MAE:', mean_absolute_error(test.fare_amount, pred))
