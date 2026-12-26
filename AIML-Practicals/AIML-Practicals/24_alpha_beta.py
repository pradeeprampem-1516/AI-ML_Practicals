"""Practical 24: Alpha-Beta pruning compared with plain Min-Max."""


def minimax(node, maximizing, counter):
    if isinstance(node, int):
        counter[0] += 1
        return node
    values = [minimax(c, not maximizing, counter) for c in node]
    return max(values) if maximizing else min(values)


def alphabeta(node, maximizing, alpha, beta, counter):
    if isinstance(node, int):
        counter[0] += 1
        return node
    best = float("-inf") if maximizing else float("inf")
    for child in node:
        value = alphabeta(child, not maximizing, alpha, beta, counter)
        if maximizing:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if alpha >= beta:
            break
    return best


if __name__ == "__main__":
    tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
    a, b = [0], [0]
    v1 = minimax(tree, True, a)
    v2 = alphabeta(tree, True, float("-inf"), float("inf"), b)
    print(f"Min-Max:    value={v1}, leaves checked={a[0]}")
    print(f"Alpha-Beta: value={v2}, leaves checked={b[0]}")
