import pandas as pd

# Load your dataset
df = pd.read_csv("car_data.csv")

# ---- FILTER ----
df_suv = df[df['class'].str.lower() == 'small sport utility vehicle']

# ---- SELECT VARIABLES ----
clean_df = df_suv[['displacement', 'cylinders', 'combination_mpg','model','year']].copy()

# Rename columns
clean_df.rename(columns={
    'model':'model',
    'year':'year',
    'displacement': 'Engine size',
    'cylinders': 'Cylinders',
    'combination_mpg': 'MPG'
}, inplace=True)

# Reorder columns (use correct names after rename)
clean_df = clean_df[['model','year','Engine size', 'Cylinders', 'MPG']]

# ---- EXPORT ----
clean_df.to_csv("clean_small_sport.csv", index=False)

print("✅ Done!")
print(clean_df.head())