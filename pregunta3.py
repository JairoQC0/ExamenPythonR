import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/jairo/OneDrive/Desktop/Projects/ExamInt/data/CSV/salario-6.csv")

print(df)

plt.figure(figsize=(6,5))
plt.scatter(df["estudio"], df["ingreso"], color="green", marker="o")
plt.title("Relación entre Estudio e Ingreso")
plt.xlabel("Estudio (años)")
plt.ylabel("Ingreso")
plt.grid(True, linestyle="--", alpha=0.6)
plt.show()
