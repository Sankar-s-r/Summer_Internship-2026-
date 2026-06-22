import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression

# 1. Prepare the data
salary = pd.read_csv(r"Datasets\Salary_dataset.csv")
print(salary.head(10))
X = np.array(salary["YearsExperience"]).reshape(-1,1)
Y = np.array(salary["Salary"])
# 2. Train the model
model = LinearRegression()
model.fit(X, Y)

# 3. Print the formula (y = mx + b)
print(f"Slope (Coefficient): {model.coef_[0]:.2f}")
print(f"Intercept: {model.intercept_:.2f}")
predicted_salary = model.predict([[2.5]])
print(f"Predicted salary for 2.5 years of experience: ${predicted_salary[0]:.2f}")