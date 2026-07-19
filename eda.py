import pandas as pd

data = pd.read_csv('YearMonthWiseReport.csv')
print(data.head())  
print(data.columns) 
print(data.shape) 
print(data.info())

print(data.iloc[0])

print(data.describe(include='all'))
print(data.isnull().sum())
print(data.duplicated().sum())
print(data.nunique())

data["Market"] = data["Market"].str.replace("View Graph", "", regex=False)