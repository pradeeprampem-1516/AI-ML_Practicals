"""Practical 23: Tic-Tac-Toe with a Min-Max agent. You are O, computer is X."""
from functools import lru_cache

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]


def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None


def place(b, i, p):
    return b[:i] + p + b[i + 1:]


@lru_cache(maxsize=None)
def minimax(b, player):
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if " " not in b:
        return 0
    other = "O" if player == "X" else "X"
    scores = [minimax(place(b, i, player), other)
              for i, c in enumerate(b) if c == " "]
    return max(scores) if player == "X" else min(scores)


def best_move(b):
    return max((i for i, c in enumerate(b) if c == " "),
               key=lambda i: minimax(place(b, i, "X"), "O"))


def show(b):
    cells = [c if c != " " else str(i + 1) for i, c in enumerate(b)]
    for r in range(0, 9, 3):
        print(" | ".join(cells[r:r + 3]))
    print()


def main():
    b, turn = " " * 9, "O"
    while not winner(b) and " " in b:
        if turn == "O":
            show(b)
            move = input("Your move (1-9): ").strip()
            if move not in list("123456789") or b[int(move) - 1] != " ":
                print("Invalid move")
                continue
            b, turn = place(b, int(move) - 1, "O"), "X"
        else:
            b, turn = place(b, best_move(b), "X"), "O"
    show(b)
    print(f"{winner(b)} wins" if winner(b) else "Draw")


if __name__ == "__main__":
    main()
