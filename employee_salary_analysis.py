# Step 1: Create Dataset
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "name": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "department": ["HR", "IT", "IT", "HR", "Finance", "Finance", "IT", "HR"],
    "salary": [30000, 60000, 65000, 32000, 70000, 72000, 58000, 31000],
    "experience": [2, 5, 6, 3, 7, 8, 4, 2]
}

df = pd.DataFrame(data)

# Step 2: Basic Exploration
print(df.head())
print(df.shape)
print(df.info())

# Step 3: Data Cleaning (Simulated)
df["salary"] = df["salary"].fillna(df["salary"].mean())
df = df.drop_duplicates()

# Step 4: Key Analysis

# 1. Average salary per department
avg_salary = df.groupby("department")["salary"].mean()
print("\nAverage Salary per Department:\n", avg_salary)

# 2. Total employees per department
employee_count = df.groupby("department").size()
print("\nEmployee Count per Department:\n", employee_count)

# 3. Highest salary per department
max_salary = df.groupby("department")["salary"].max()
print("\nHighest Salary per Department:\n", max_salary)

# 4. Salary deviation
df["salary_diff"] = df["salary"] - df.groupby("department")["salary"].transform("mean")

# 5. High earners (above department average)
high_earners = df[df["salary"] > df.groupby("department")["salary"].transform("mean")]
print("\nHigh Earners:\n", high_earners)

# Step 5: Visualization
avg_salary.plot(kind="bar")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.show()