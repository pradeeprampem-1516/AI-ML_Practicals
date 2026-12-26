"""Practical 16: Semantic network with forward chaining."""

facts = {
    ("canary", "is_a", "bird"),
    ("bird", "is_a", "animal"),
    ("bird", "can", "fly"),
    ("bird", "has", "feathers"),
    ("animal", "can", "breathe"),
}


def forward_chain(known):
    known = set(known)
    while True:
        new = set()
        for x, r1, y in known:
            if r1 != "is_a":
                continue
            for y2, r2, z in known:
                if y2 == y:          # x inherits every property of its parent
                    new.add((x, r2, z))
        new -= known
        if not new:
            return known
        known |= new


if __name__ == "__main__":
    result = forward_chain(facts)
    print("Inferred facts:")
    for fact in sorted(result - facts):
        print("  ", *fact)
