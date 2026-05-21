import numpy as np
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

def train_iris_classifier():
    print("DSE Models: Loading Iris Taxonomy Dataset...")
    # Load dataset
    iris = datasets.load_iris()
    X = iris.data
    y = iris.target

    # Split into train & test folds
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    print(f"Dataset split completed. Train size: {len(X_train)} | Test size: {len(X_test)}")

    # Initialize SVM Model
    model = SVC(kernel='linear', C=1.0)
    model.fit(X_train, y_train)
    print("Linear Support Vector Machine model training complete.")

    # Calculate model accuracy
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"📊 DSE Model Validation: Accuracy = {accuracy * 100:.2f}%")

    # Sample output predictions
    sample_data = np.array([[5.1, 3.5, 1.4, 0.2]]) # Target: Setosa
    prediction = model.predict(sample_data)
    print(f"Sample Input: {sample_data.tolist()} | Predicted Class Index: {prediction[0]} ({iris.target_names[prediction[0]].upper()})")

if __name__ == '__main__':
    train_iris_classifier()
