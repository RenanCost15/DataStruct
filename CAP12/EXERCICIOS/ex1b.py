"""Exercício 1.2 — Arestas de um grafo não direcionado completo com 6 vértices."""

VERTICES = 6
RESPOSTA = VERTICES * (VERTICES - 1) // 2  # 15

if __name__ == "__main__":
    print(RESPOSTA)
