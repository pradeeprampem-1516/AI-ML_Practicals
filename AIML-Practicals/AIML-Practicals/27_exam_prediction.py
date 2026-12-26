"""Practical 27: Predict exam result from attendance and internal marks."""
from sklearn.linear_model import LogisticRegression

# [attendance %, internal marks out of 30]
X = [[40, 8], [50, 12], [55, 10], [60, 11], [65, 18], [75, 20],
     [80, 22], [85, 25], [90, 27], [95, 29]]
y = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]

model = LogisticRegression(max_iter=1000).fit(X, y)

if __name__ == "__main__":
    attendance = float(input("Attendance %: "))
    internal = float(input("Internal marks (out of 30): "))
    p = model.predict_proba([[attendance, internal]])[0][1]
    print(f"Pass probability: {p:.1%}")
    print("Prediction:", "Pass" if p >= 0.5 else "Fail")
