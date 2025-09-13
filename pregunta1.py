import matplotlib.pyplot as plt


x = [2012, 2022, 2025, 2028] 
y = [42, 43, 45, 47]         


x2 = [2012, 2022, 2025, 2028] 
y2 = [42, 48, 49, 50]         


plt.figure(figsize=(8, 5))
plt.plot(x, y, marker='o', color='blue', label='Perú')       
plt.plot(x2, y2, marker='s', color='green', label='Colombia') 


plt.title("Población proyectada: Perú - Colombia")
plt.xlabel("Año")
plt.ylabel("Población (millones)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)


plt.show()
