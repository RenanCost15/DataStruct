"""Exercício 6.1 — Operações de heap versus BST."""

RESPOSTA = (
    "O heap garante add e pop em O(log n) e consulta ao menor item em O(1), mas busca arbitrária é O(n). "
    "Uma BST balanceada oferece busca, inserção e remoção em O(log n), porém pode degenerar para O(n)."
)

if __name__ == "__main__":
    print(RESPOSTA)
