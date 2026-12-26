"""Practical 30: Rule-based loan approval with precision, recall and F1."""

# (monthly income, credit score, existing EMI, actual approval)
DATA = [
    (50000, 750, 5000, 1), (20000, 600, 8000, 0), (80000, 800, 10000, 1),
    (30000, 720, 20000, 0), (45000, 690, 5000, 1), (60000, 640, 10000, 0),
    (35000, 710, 5000, 1), (25000, 760, 2000, 1), (90000, 710, 50000, 0),
    (40000, 705, 15000, 0),
]


def approve(income, score, emi):
    return int(income >= 30000 and score >= 700 and emi / income <= 0.4)


def evaluate(actual, predicted):
    pairs = list(zip(actual, predicted))
    tp = pairs.count((1, 1))
    fp = pairs.count((0, 1))
    fn = pairs.count((1, 0))
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = (2 * precision * recall / (precision + recall)
          if precision + recall else 0)
    return precision, recall, f1


if __name__ == "__main__":
    actual = [row[3] for row in DATA]
    predicted = [approve(*row[:3]) for row in DATA]
    for row, p in zip(DATA, predicted):
        print(row[:3], "Approved" if p else "Rejected")
    precision, recall, f1 = evaluate(actual, predicted)
    print(f"\nPrecision: {precision:.2f}\nRecall: {recall:.2f}\nF1-score: {f1:.2f}")
