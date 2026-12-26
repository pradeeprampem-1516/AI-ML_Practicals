"""Practical 20: Burglary-Alarm Bayesian network using probability tables."""
from itertools import product

P_B, P_E = 0.001, 0.002
P_A = {(True, True): 0.95, (True, False): 0.94,
       (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}
NAMES = ("B", "E", "A", "J", "M")


def pr(p, value):
    return p if value else 1 - p


def joint(b, e, a, j, m):
    return (pr(P_B, b) * pr(P_E, e) * pr(P_A[b, e], a)
            * pr(P_J[a], j) * pr(P_M[a], m))


def probability(evidence):
    total = 0.0
    for values in product([True, False], repeat=5):
        world = dict(zip(NAMES, values))
        if all(world[k] == v for k, v in evidence.items()):
            total += joint(*values)
    return total


if __name__ == "__main__":
    print(f"P(J, M, A, ~B, ~E) = {joint(False, False, True, True, True):.6f}")
    seen = {"J": True, "M": True}
    posterior = probability({**seen, "B": True}) / probability(seen)
    print(f"P(Burglary | John and Mary call) = {posterior:.4f}")
