import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/jairo/OneDrive/Desktop/Projects/ExamInt/data/CSV/salario-6.csv")


print(df)

plt.figure(figsize=(6,5))
plt.scatter(df["edad"], df["estudio"], color="blue", marker="o")
plt.title("Edad y Años de Estudio")
plt.xlabel("Edad")
plt.ylabel("Estudio (años)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.show()
