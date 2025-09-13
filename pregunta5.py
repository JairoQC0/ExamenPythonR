import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

data = {
    '-1': [1, 2, 8, 4, 1, 6],
    '-2': [100, 2, 3, 1, 2, 7],
    '-3': [34, np.nan, np.nan, np.nan, 27, 44],
    '-4': [102, 121, 343, np.nan, 121, 125]
}

df = pd.DataFrame(data)

print("Dataframe original:")
print(df)

imputer = SimpleImputer(strategy='median')

df_imputado = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)

print("\nDataframe con datos imputados (mediana):")
print(df_imputado)
