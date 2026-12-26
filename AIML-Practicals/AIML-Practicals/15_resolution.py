"""Practical 15: Resolution refutation with unification (First Order Logic).

Literal: (positive, predicate, args). Variables start with '?'.
Prove Mortal(Socrates) from Man(x) -> Mortal(x) and Man(Socrates).
"""
from itertools import count


def is_var(t):
    return t.startswith("?")


def walk(t, s):
    while t in s:
        t = s[t]
    return t


def unify(args1, args2):
    if len(args1) != len(args2):
        return None
    s = {}
    for a, b in zip(args1, args2):
        a, b = walk(a, s), walk(b, s)
        if a == b:
            continue
        if is_var(a):
            s[a] = b
        elif is_var(b):
            s[b] = a
        else:
            return None
    return s


def rename(clause, n):
    return [(p, name, tuple(f"{a}_{n}" if is_var(a) else a for a in args))
            for p, name, args in clause]


def resolve(c1, c2):
    for i, (p1, n1, a1) in enumerate(c1):
        for j, (p2, n2, a2) in enumerate(c2):
            if n1 == n2 and p1 != p2:
                s = unify(a1, a2)
                if s is not None:
                    rest = c1[:i] + c1[i + 1:] + c2[:j] + c2[j + 1:]
                    yield frozenset(
                        (p, n, tuple(walk(a, s) for a in args))
                        for p, n, args in rest)


def show(c):
    return " OR ".join(
        ("" if p else "~") + f"{n}({', '.join(a)})" for p, n, a in c) or "EMPTY"


def prove(kb, goal, limit=200):
    negated = [(not goal[0], goal[1], goal[2])]
    clauses = [frozenset(c) for c in kb + [negated]]
    ids = count()
    i = 0
    while i < len(clauses) and len(clauses) < limit:
        for j in range(i):
            c1 = list(clauses[i])
            c2 = rename(list(clauses[j]), next(ids))
            for r in resolve(c1, c2):
                if r not in clauses:
                    print(f"Resolve [{show(c1)}] with [{show(c2)}] => {show(r)}")
                    clauses.append(r)
                if not r:
                    return True
        i += 1
    return False


if __name__ == "__main__":
    kb = [
        [(False, "Man", ("?x",)), (True, "Mortal", ("?x",))],
        [(True, "Man", ("Socrates",))],
    ]
    proved = prove(kb, (True, "Mortal", ("Socrates",)))
    print("Theorem proved" if proved else "Could not prove")
