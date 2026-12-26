"""Practical 25: Naive Bayes classifier using scikit-learn."""
import numpy as np
from sklearn.naive_bayes import GaussianNB

# [study hours, sleep hours] -> 1 = pass, 0 = fail
X = np.array([[1, 4], [2, 5], [2, 8], [3, 6], [5, 6], [6, 7], [7, 8], [8, 6]])
y = np.array([0, 0, 0, 0, 1, 1, 1, 1])

model = GaussianNB().fit(X, y)
for sample in ([2, 6], [6, 6]):
    probs = model.predict_proba([sample])[0]
    print(f"Sample {sample}: P(fail)={probs[0]:.3f}, P(pass)={probs[1]:.3f}, "
          f"class={'pass' if model.predict([sample])[0] else 'fail'}")
