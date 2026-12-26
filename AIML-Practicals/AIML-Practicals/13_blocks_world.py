"""Practical 13: Blocks World - represent states and check their validity."""


def check_state(on, on_table):
    """on: list of (upper, lower) pairs; on_table: set of blocks."""
    blocks = set(on_table) | {b for pair in on for b in pair}
    for b in sorted(blocks):
        below = [y for x, y in on if x == b]
        above = [x for x, y in on if y == b]
        if len(below) + (b in on_table) != 1:
            return False, f"{b} must be on exactly one block or on the table"
        if len(above) > 1:
            return False, f"more than one block is on {b}"
    for b in sorted(blocks):
        seen, current = set(), b
        while current not in on_table:
            if current in seen:
                return False, "blocks form a cycle"
            seen.add(current)
            current = dict(on)[current]
    return True, "valid state"


def clear_blocks(on, on_table):
    blocks = set(on_table) | {x for x, _ in on}
    return sorted(blocks - {y for _, y in on})


if __name__ == "__main__":
    states = {
        "A on B on C": ([("A", "B"), ("B", "C")], {"C"}),
        "A and B both on C": ([("A", "C"), ("B", "C")], {"C"}),
        "A on B, B on A": ([("A", "B"), ("B", "A")], set()),
    }
    for name, (on, table) in states.items():
        ok, message = check_state(on, table)
        print(f"{name}: {message}")
        if ok:
            print("  Clear blocks:", clear_blocks(on, table))
