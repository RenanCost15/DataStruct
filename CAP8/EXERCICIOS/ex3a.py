"""Capítulo 8 — Exercícios, bloco 3, item 1."""


def advanceRear(rear, items):
    if rear == len(items) - 1:
        rear = 0
    else:
        rear += 1
    return rear


if __name__ == "__main__":
    print(advanceRear(4, [None] * 5), advanceRear(2, [None] * 5))
