"""Practical 28: Bias-variance tradeoff by varying decision tree depth."""
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(n_samples=400, n_features=10, n_informative=4,
                           flip_y=0.15, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)

print(f"{'Depth':<8}{'Train acc':<12}{'Test acc':<10}")
for depth in (1, 2, 3, 5, 8, 12, None):
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)
    print(f"{str(depth):<8}{model.score(X_train, y_train):<12.3f}"
          f"{model.score(X_test, y_test):<10.3f}")

print("\nSmall depth: high bias (both scores low).")
print("Large depth: high variance (train high, test much lower).")
