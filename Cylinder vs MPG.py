import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# โหลดข้อมูลก่อน
df = pd.read_csv("clean_small_sport.csv")

# กำหนดตัวแปร
x = df['Cylinders']
y = df['MPG']

# regression line
m, b = np.polyfit(x, y, 1)

# plot
plt.figure(figsize=(8,5))
plt.scatter(x, y, alpha=0.7)
plt.plot(x, m*x + b)

plt.xlabel("Cylinders")
plt.ylabel("MPG")
plt.title("Cylinders vs MPG")

plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()