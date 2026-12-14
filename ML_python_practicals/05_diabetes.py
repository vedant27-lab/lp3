import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score

df = pd.read_csv('diabetes.csv')
X = df.drop(columns=['Outcome']).copy()
y = df['Outcome']
# Zero is invalid for these medical measurements
cols = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
X[cols] = X[cols].replace(0, np.nan)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), KNeighborsClassifier(n_neighbors=5))
model.fit(X_train, y_train)
pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)
print('Confusion matrix:\n', confusion_matrix(y_test, pred))
print('Accuracy:', acc)
print('Error rate:', 1-acc)
print('Precision:', precision_score(y_test, pred, zero_division=0))
print('Recall:', recall_score(y_test, pred, zero_division=0))
