"""Practical 21: Uncertain reasoning with confidence factors (MYCIN style)."""

RULES = [
    ({"fever", "cough"}, "flu", 0.7),
    ({"body_ache"}, "flu", 0.5),
    ({"sneezing", "cough"}, "cold", 0.6),
]


def combine(a, b):
    return a + b * (1 - a)        # for two positive confidence factors


def infer(evidence):
    result = {}
    for conditions, conclusion, rule_cf in RULES:
        if conditions <= evidence.keys():
            cf = min(evidence[c] for c in conditions) * rule_cf
            result[conclusion] = combine(result.get(conclusion, 0), cf)
    return result


if __name__ == "__main__":
    evidence = {"fever": 0.9, "cough": 0.8, "body_ache": 0.6, "sneezing": 0.3}
    for disease, cf in sorted(infer(evidence).items(), key=lambda x: -x[1]):
        print(f"{disease}: confidence {cf:.2f}")
