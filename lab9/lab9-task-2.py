import pandas as pd
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score

df = pd.read_csv('Data.csv', low_memory=False)  


feature_cols = ['cough', 'fever', 'sore_throat', 'shortness_of_breath', 
                'head_ache', 'age_60_and_above', 'gender', 'test_indication']

target_col = 'corona_result'

df = df.dropna(subset=[target_col])

df[feature_cols] = df[feature_cols].fillna('Unknown')

le_dict = {}
for col in feature_cols + [target_col]:
    le = LabelEncoder()
    df[col + '_enc'] = le.fit_transform(df[col].astype(str))
    le_dict[col] = le

X = df[[col + '_enc' for col in feature_cols]]
y = df[target_col + '_enc']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

model = CategoricalNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print(f"\nNaive Bayes (Categorical) Accuracy: {accuracy:.4f}")
print("Confusion Matrix:")
print(cm)

label_mapping = dict(zip(le_dict[target_col].classes_, range(len(le_dict[target_col].classes_))))

new_patient = {
    'cough': 1.0, 'fever': 1.0, 'sore_throat': 1.0, 'shortness_of_breath': 1.0,
    'head_ache': 1.0, 'age_60_and_above': 'Yes', 'gender': 'male', 'test_indication': 'Contact with confirmed'
}

test_encoded = []
for col in feature_cols:
    val = new_patient[col]
    le = le_dict[col]
    if val in le.classes_:
        test_encoded.append(le.transform([val])[0])
    else:
        test_encoded.append(0)  # fallback

pred = model.predict([test_encoded])
result = le_dict[target_col].inverse_transform(pred)[0]

print(f"\nTest Patient Prediction → corona_result: {result}")
