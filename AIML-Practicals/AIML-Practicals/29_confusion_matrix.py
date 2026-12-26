"""Practical 29: Accuracy of a classifier from a confusion matrix."""


def accuracy(tp, tn, fp, fn):
    total = tp + tn + fp + fn
    return (tp + tn) / total * 100 if total else 0.0


if __name__ == "__main__":
    tp = int(input("True Positive: "))
    tn = int(input("True Negative: "))
    fp = int(input("False Positive: "))
    fn = int(input("False Negative: "))
    print("\n           Pred Yes  Pred No")
    print(f"Actual Yes  {tp:<9} {fn}")
    print(f"Actual No   {fp:<9} {tn}")
    print(f"\nAccuracy: {accuracy(tp, tn, fp, fn):.2f}%")
