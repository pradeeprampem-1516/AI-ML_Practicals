"""Practical 22: Predict rain from humidity and temperature (Naive Bayes)."""

# (humidity, temperature, rain)
DATA = [
    ("high", "low", "yes"), ("high", "mild", "yes"), ("high", "low", "yes"),
    ("high", "hot", "no"), ("normal", "hot", "no"), ("normal", "mild", "no"),
    ("high", "mild", "yes"), ("normal", "low", "no"), ("normal", "hot", "no"),
    ("high", "hot", "yes"),
]


def predict(humidity, temperature):
    scores = {}
    for label in ("yes", "no"):
        rows = [r for r in DATA if r[2] == label]
        p_h = (sum(r[0] == humidity for r in rows) + 1) / (len(rows) + 2)
        p_t = (sum(r[1] == temperature for r in rows) + 1) / (len(rows) + 3)
        scores[label] = len(rows) / len(DATA) * p_h * p_t
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}


if __name__ == "__main__":
    h = input("Humidity (high/normal): ").strip().lower()
    t = input("Temperature (hot/mild/low): ").strip().lower()
    if h not in ("high", "normal") or t not in ("hot", "mild", "low"):
        print("Invalid input")
    else:
        p = predict(h, t)
        print(f"Chance of rain: {p['yes']:.1%}")
        print("Prediction:", "Rain" if p["yes"] > 0.5 else "No rain")
