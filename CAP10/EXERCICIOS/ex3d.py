"""Exercício 3.4 — Árvores das expressões; tupla = (operador, esquerda, direita)."""

ARVORES = {
    "3 * 5 + 6": ("+", ("*", 3, 5), 6),
    "3 + 5 * 6": ("+", 3, ("*", 5, 6)),
    "3 * 5 * 6": ("*", ("*", 3, 5), 6),
}

if __name__ == "__main__":
    for expression, tree in ARVORES.items():
        print(expression, "->", tree)
