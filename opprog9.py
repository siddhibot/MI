```python
# Install: pip install pandas matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("students.csv")

print("----- DATASET -----")
print(data)

# Calculate statistics
mean_marks = data["Marks"].mean()
median_marks = data["Marks"].median()
variance_marks = data["Marks"].var()

print("\n----- STATISTICAL ANALYSIS -----")
print("Mean:", mean_marks)
print("Median:", median_marks)
print("Variance:", variance_marks)

# Basic analysis
print("\nHighest Marks:", data["Marks"].max())
print("Lowest Marks:", data["Marks"].min())
print("Average Attendance:", data["Attendance"].mean())

# Bar graph
plt.figure(figsize=(7, 4))
plt.bar(data["Name"], data["Marks"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")
plt.show()

# Histogram
plt.figure(figsize=(7, 4))
plt.hist(data["Marks"], bins=5)
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.title("Distribution of Student Marks")
plt.show()
```
