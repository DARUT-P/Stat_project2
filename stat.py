import pandas as pd

# Load dataset
df = pd.read_csv("clean_small_sport.csv")

# Select columns
cols = ['MPG', 'Engine size', 'Cylinders', 'year']

# Summary statistics
summary = df[cols].describe()
print("Summary Statistics:\n")
print(summary)

# Additional stats (skewness + variance)
print("\nAdditional Statistics:\n")
for col in cols:
    print(f"{col}:")
    print(f"  Mean = {df[col].mean():.2f}")
    print(f"  Median = {df[col].median():.2f}")
    print(f"  Std Dev = {df[col].std():.2f}")
    print(f"  Variance = {df[col].var():.2f}")
    print(f"  Min = {df[col].min()}")
    print(f"  Max = {df[col].max()}")
    print(f"  Skewness = {df[col].skew():.2f}")
    print()