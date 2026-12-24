"""Exercício 4.2 — Comparação e mínimo com a representação de infinito."""

INFINITY = "-"


def isLessWithInfinity(first, second):
    if first == INFINITY:
        return False
    if second == INFINITY:
        return True
    return first < second


def minWithInfinity(first, second):
    if first == INFINITY:
        return second
    if second == INFINITY:
        return first
    return min(first, second)


if __name__ == "__main__":
    print(isLessWithInfinity(5, INFINITY))
    print(minWithInfinity(INFINITY, 8))
