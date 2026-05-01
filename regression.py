import pandas as pd
import statsmodels.api as sm

df = pd.read_csv("clean_small_sport.csv")

X = df[['Engine size','Cylinders','year']]
Y = df['MPG']

X = sm.add_constant(X)

model = sm.OLS(Y, X).fit()

print(model.summary())