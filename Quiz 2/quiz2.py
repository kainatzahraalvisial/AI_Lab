import numpy as np
import pandas as pd
import matplotlibt.pyplot as plt

data = pd.read_csv("Data.csv")
print(data.head())
print("Numerical description",data.describe())
print("first column",data.iloc[:, 0])
print("last column", data.iloc[:, -1])
data.isnull().any.values
data.isnull()
data.dropna().sum()

data.figure()
data.histplot()
data.boxplot()
