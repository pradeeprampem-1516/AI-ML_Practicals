"""Practical 19: Conditional and posterior probability using Bayes' theorem."""


def bayes(prior, sensitivity, false_positive):
    evidence = sensitivity * prior + false_positive * (1 - prior)
    return evidence, sensitivity * prior / evidence


if __name__ == "__main__":
    prior, sensitivity, false_positive = 0.01, 0.95, 0.05
    evidence, posterior = bayes(prior, sensitivity, false_positive)
    print(f"P(Disease) = {prior}")
    print(f"P(Positive | Disease) = {sensitivity}")
    print(f"P(Positive | No Disease) = {false_positive}")
    print(f"P(Positive) = {evidence:.4f}")
    print(f"P(Disease | Positive) = {posterior:.4f}")
