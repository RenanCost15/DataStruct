"""Exercício 2.1 — Matriz de adjacência ponderada do grafo fornecido."""

INFINITO = "-"
MATRIZ = [
    [INFINITO, 1, 2, INFINITO, INFINITO],
    [INFINITO, INFINITO, INFINITO, 2, INFINITO],
    [INFINITO, INFINITO, INFINITO, INFINITO, 3],
    [INFINITO, INFINITO, 1, INFINITO, 2],
    [INFINITO, INFINITO, INFINITO, INFINITO, INFINITO],
]

if __name__ == "__main__":
    print("    0  1  2  3  4")
    for label, row in enumerate(MATRIZ):
        print(label, row)
