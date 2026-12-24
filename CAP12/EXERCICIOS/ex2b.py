"""Exercício 2.2 — Lista de adjacência ordenada pelo custo."""

LISTA_ADJACENCIA = {
    0: [(1, 1), (2, 2)],
    1: [(3, 2)],
    2: [(4, 3)],
    3: [(2, 1), (4, 2)],
    4: [],
}

if __name__ == "__main__":
    for source, edges in LISTA_ADJACENCIA.items():
        print(source, "->", edges)
