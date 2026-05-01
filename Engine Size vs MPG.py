import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("clean_small_sport.csv")

x = df['Engine size']
y = df['MPG']

# regression line
m, b = np.polyfit(x, y, 1)

plt.figure(figsize=(8,5))
plt.scatter(x, y, alpha=0.7)
plt.plot(x, m*x + b)

plt.title("Engine Size vs MPG", fontsize=14)
plt.xlabel("Engine Size (Liters)")
plt.ylabel("MPG")

plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()