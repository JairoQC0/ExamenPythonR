import pandas as pd
from sklearn.impute import SimpleImputer

df = pd.read_excel("C:/Users/jairo/OneDrive/Desktop/Projects/ExamInt/data/XLSX/personas2-5.xlsx")

print("Dataframe original:")
print(df.head())

numeric_cols = df.select_dtypes(include='number').columns

imputer = SimpleImputer(strategy='mean')

df[numeric_cols] = imputer.fit_transform(df[numeric_cols])

print("\nDataframe imputado con la media:")
print(df.head())

zeros_percentage = (df[numeric_cols] == 0).sum() / len(df) * 100
print("\nPorcentaje de ceros en las columnas imputadas:")
print(zeros_percentage)
