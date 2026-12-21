```python
# Install: pip install pandas scikit-learn

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load the dataset
data = pd.read_csv("knn.csv")

print("Dataset:")
print(data.head())

# Select input and output
X = data[['Weight(x2)', 'Height(y2)']]
y = data['Class']

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2,
    random_state=42, stratify=y
)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Test different K values
k_values = [1, 3, 5, 7]

for k in k_values:

    # Create K-NN classifier
    knn = KNeighborsClassifier(n_neighbors=k)

    # Train the model
    knn.fit(X_train, y_train)

    # Predict the output
    y_pred = knn.predict(X_test)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)

    print("\nValue of K:", k)
    print("Accuracy:", round(accuracy * 100, 2), "%")

# Confusion matrix for K = 5
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
y_pred = knn.predict(X_test)

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test, y_pred,
    labels=['Underweight', 'Normal', 'Overweight']
))
```
