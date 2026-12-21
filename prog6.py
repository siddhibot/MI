```python
# Install: pip install scikit-learn

# Import libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Step 1: Load dataset
iris = load_iris()
X = iris.data
y = iris.target

print("Dataset Loaded Successfully")
print("Total Records:", len(X))
print("Number of Features:", X.shape[1])

# Step 2: Preprocess data
print("\nPreprocessing Data...")
print("Input features and target values separated.")

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# Step 4: Train the model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

print("\nModel Training Completed")

# Step 5: Predict test data
y_pred = model.predict(X_test)

# Step 6: Evaluate performance
accuracy = accuracy_score(y_test, y_pred)

print("\n----- MODEL EVALUATION -----")
print("Actual Values:", y_test)
print("Predicted Values:", y_pred)
print("Accuracy:", accuracy * 100, "%")

print("\nClassification Report:")
print(classification_report(
    y_test, y_pred,
    target_names=iris.target_names
))
```
