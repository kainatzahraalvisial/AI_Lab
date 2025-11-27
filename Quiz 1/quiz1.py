import numpy as np
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

data = pd.read_csv("emails.csv")
print(data.head())
print(data.info())
X = data.drop("Prediction", axis =1)
y = data["Prediction"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size= 0.3, random_state=0)
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

y_pred = knn.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print("ACC: ", acc*100)

cm = confusion_matrix(y_test, y_pred)
print("confusion matirc", cm)