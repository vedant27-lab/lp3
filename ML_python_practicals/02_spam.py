import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv('emails.csv').dropna()
X = df.drop(columns=['Email No.', 'Prediction'])
y = df['Prediction']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
for classifier in [KNeighborsClassifier(n_neighbors=5), SVC(kernel='linear')]:
    model = make_pipeline(StandardScaler(), classifier)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(type(classifier).__name__)
    print('Accuracy:', accuracy_score(y_test, pred))
    print('Confusion matrix:\n', confusion_matrix(y_test, pred))
    print(classification_report(y_test, pred, zero_division=0))
