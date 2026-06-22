import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import sklearn.linear_model 
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

salary = pd.read_csv(r"Datasets\Salary_dataset.csv")
print(salary.head(10))
X = np.array(salary["YearsExperience"]).reshape(-1,1)
Y = np.array(salary["Salary"])
plt.scatter(X, Y)
plt.title("Years vs Salary")
plt.xlabel("Years")
plt.ylabel("Salary")


model = sklearn.linear_model.LinearRegression()
model.fit(X,Y)
print(f"Slope (Coefficient): {model.coef_[0]:.2f}")
print(f"Intercept: {model.intercept_:.2f}")
Y_pred = model.predict(X)
plt.plot(X, Y_pred, color="red", linewidth=2, label="Regression Line")
plt.show()

# Calculate metrics
rmse = np.sqrt(mean_squared_error(Y, Y_pred))
mae = mean_absolute_error(Y, Y_pred)
r2 = r2_score(Y, Y_pred)

print(f"Root Mean Squared Error: {rmse:.2f}")
print(f"Mean Absolute Error: {mae:.2f}")
print(f"R-squared Score: {r2:.4f}")

x_new = 2.5
print(model.predict([[x_new]]))

#for classification

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


salary = pd.read_csv(r"Datasets\Salary_dataset.csv")


median_salary = salary["Salary"].median()

salary["HighSalary"] = (
    salary["Salary"] > median_salary
).astype(int)

print("Dataset with Classification Label:")
print(salary.head())

X = salary[["YearsExperience"]]
y = salary["HighSalary"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = LogisticRegression()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Predict New Employee
new_employee = pd.DataFrame({
    "YearsExperience": [2.5]
})

prediction = model.predict(new_employee)

if prediction[0] == 1:
    print("\nPrediction for 2.5 years experience: High Salary")
else:
    print("\nPrediction for 2.5 years experience: Low Salary")

# Visualization
plt.figure(figsize=(8, 5))

plt.scatter(
    X["YearsExperience"],
    y,
    label="Actual Data"
)

x_range = np.linspace(
    X["YearsExperience"].min(),
    X["YearsExperience"].max(),
    100
).reshape(-1, 1)

probabilities = model.predict_proba(x_range)[:, 1]

plt.plot(
    x_range,
    probabilities,
    linewidth=2,
    label="Logistic Curve"
)

plt.xlabel("Years of Experience")
plt.ylabel("Probability of High Salary")
plt.title("Logistic Regression Classification")
plt.legend()
plt.grid(True)

plt.show()