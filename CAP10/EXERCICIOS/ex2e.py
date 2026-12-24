"""Exercício 2.5 — Número de nós no nível L de uma árvore cheia."""


def nodesAtLevel(level):
    if level < 0:
        raise ValueError("O nível não pode ser negativo")
    return 2 ** level


if __name__ == "__main__":
    for level in range(6):
        print(level, nodesAtLevel(level))
