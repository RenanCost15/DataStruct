"""Exercício 2.3 — Vantagens e desvantagens das representações de grafos."""

RESPOSTA = (
    "A matriz de adjacência testa uma aresta em O(1), mas sempre ocupa O(V²) memória e percorre uma linha inteira para obter vizinhos. "
    "A lista de adjacência usa O(V + E) memória e percorre vizinhos diretamente, mas a busca de uma aresta pode ser linear no grau do vértice."
)

if __name__ == "__main__":
    print(RESPOSTA)
