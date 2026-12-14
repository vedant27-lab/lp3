import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv('sales_data_sample.csv', encoding='latin1')
cols = ['QUANTITYORDERED', 'PRICEEACH', 'SALES']
data = df[cols].dropna().copy()
X = StandardScaler().fit_transform(data)
# Elbow method: plot within-cluster sum of squares
ks = range(1, 11)
inertia = []
for k in ks:
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(X)
    inertia.append(model.inertia_)
plt.plot(list(ks), inertia, marker='o')
plt.xlabel('Number of clusters (k)')
plt.ylabel('WCSS')
plt.title('Elbow method')
plt.show()
k = int(input('Enter elbow k from the plot: '))
model = KMeans(n_clusters=k, random_state=42, n_init=10)
data['Cluster'] = model.fit_predict(X)
print(data.groupby('Cluster')[cols].mean())
plt.scatter(data['QUANTITYORDERED'], data['SALES'], c=data['Cluster'], cmap='viridis')
plt.xlabel('Quantity ordered')
plt.ylabel('Sales')
plt.show()
