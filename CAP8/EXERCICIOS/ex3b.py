"""Capítulo 8 — Exercícios, bloco 3, item 2."""


def advanceRear(rear, items):
    return (rear + 1) % len(items)


if __name__ == "__main__":
    print(advanceRear(4, [None] * 5), advanceRear(2, [None] * 5))
