import pandas as pd
from sklearn.neighbors import KNeighborsClassifier


data = {
    'Pepper': [1, 1, 0, 0, 1],
    'Ginger': [1, 0, 1, 1, 0],
    'Chilly': [1, 0, 1, 0, 0],
    'Liked': [0, 1, 0, 1, 1]  
}
df = pd.DataFrame(data)


X = df[['Pepper', 'Ginger', 'Chilly']]
y = df['Liked']


test_data = [[0, 1, 1]]

knn_3 = KNeighborsClassifier(n_neighbors=3)
knn_3.fit(X, y)
prediction_3 = knn_3.predict(test_data)

label_3 = 'True' if prediction_3[0] == 1 else 'False'
print(f"Prediction for k=3: {label_3}")


knn_5 = KNeighborsClassifier(n_neighbors=5)
knn_5.fit(X, y)
prediction_5 = knn_5.predict(test_data)
label_5 = 'True' if prediction_5[0] == 1 else 'False'
print(f"Prediction for k=5: {label_5}")