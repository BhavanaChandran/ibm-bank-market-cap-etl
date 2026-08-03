import pandas as pd

df = pd.read_csv("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv")
print(df.shape[0])
print(df.columns)
print(df.isnull().sum())
print(df.dtypes)