import pandas as pd
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score

data = {
    'Outlook': ['Sunny', 'Sunny', 'Overcast', 'Rain', 'Rain', 'Rain', 'Overcast', 
                'Sunny', 'Sunny', 'Rain', 'Sunny', 'Overcast', 'Overcast', 'Rain'],
    'Temperature': ['Hot', 'Hot', 'Hot', 'Mild', 'Cool', 'Cool', 'Cool', 
                    'Mild', 'Cool', 'Mild', 'Mild', 'Mild', 'Hot', 'Mild'],
    'Humidity': ['High', 'High', 'High', 'High', 'Normal', 'Normal', 'Normal', 
                 'High', 'Normal', 'Normal', 'Normal', 'High', 'Normal', 'High'],
    'Wind': ['Weak', 'Strong', 'Weak', 'Weak', 'Weak', 'Strong', 'Strong', 
             'Weak', 'Weak', 'Weak', 'Strong', 'Strong', 'Weak', 'Strong'],
    'PlayTennis': ['No', 'No', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 
                   'No', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No']
}

df = pd.DataFrame(data)

le_outlook = LabelEncoder()
le_temp = LabelEncoder()
le_humidity = LabelEncoder()
le_wind = LabelEncoder()
le_play = LabelEncoder()

df['Outlook_n'] = le_outlook.fit_transform(df['Outlook'])
df['Temperature_n'] = le_temp.fit_transform(df['Temperature'])
df['Humidity_n'] = le_humidity.fit_transform(df['Humidity'])
df['Wind_n'] = le_wind.fit_transform(df['Wind'])
df['PlayTennis_n'] = le_play.fit_transform(df['PlayTennis'])

X = df[['Outlook_n', 'Temperature_n', 'Humidity_n', 'Wind_n']]
y = df['PlayTennis_n']

classifier = GaussianNB()
classifier.fit(X, y)

test_instance = [[
    le_outlook.transform(['Sunny'])[0],
    le_temp.transform(['Cold'])[0] if 'Cold' in le_temp.classes_ else le_temp.transform(['Cool'])[0],
    le_humidity.transform(['High'])[0],
    le_wind.transform(['Strong'])[0]
]]

prediction = classifier.predict(test_instance)
result = le_play.inverse_transform(prediction)[0]

print("Test Instance: Outlook=Sunny, Temperature=Cold, Humidity=High, Wind=Strong")
print(f"Predicted PlayTennis: {result}")