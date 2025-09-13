import pandas as pd

df = pd.read_excel("C:/Users/jairo/OneDrive/Desktop/Projects/ExamInt/data/XLSX/personas2-5.xlsx")

missing_percent = df.isnull().mean() * 100

print("Porcentaje de valores faltantes:")
print(missing_percent)
