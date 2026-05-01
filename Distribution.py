import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("clean_small_sport.csv")

# Compute mean and median
mean_mpg = df['MPG'].mean()
median_mpg = df['MPG'].median()

# Plot MPG Distribution
plt.figure()
sns.histplot(df['MPG'], kde=True)

# Add mean and median lines
plt.axvline(mean_mpg, linestyle='--', color='orange', label=f'Mean = {mean_mpg:.1f}')
plt.axvline(median_mpg, linestyle=':', color='red', label=f'Median = {median_mpg:.1f}')

plt.title('MPG Distribution')
plt.xlabel('MPG')
plt.ylabel('Frequency')

# Show legend
plt.legend()

plt.show()