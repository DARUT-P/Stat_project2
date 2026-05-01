import pandas as pd
import statsmodels.api as sm

# Load data
df = pd.read_csv("clean_small_sport.csv")
print(df.columns)
# -----------------------
# SIMPLE REGRESSION
# -----------------------
X = df[['Engine size']]
X = sm.add_constant(X)  # add intercept
y = df['MPG']

model1 = sm.OLS(y, X).fit()
print("\n=== SIMPLE REGRESSION ===")
print(model1.summary())

# -----------------------
# MULTIPLE REGRESSION
# -----------------------
X2 = df[['Engine size', 'Cylinders', 'year']]
X2 = sm.add_constant(X2)

model2 = sm.OLS(y, X2).fit()
print("\n=== MULTIPLE REGRESSION ===")
print(model2.summary())
import numpy as np

rmse1 = np.sqrt(model1.mse_resid)
rmse2 = np.sqrt(model2.mse_resid)

print("RMSE (Simple):", rmse1)
print("RMSE (Multiple):", rmse2)