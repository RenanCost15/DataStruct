"""Exercício 4.1 — Como inserções podem prejudicar buscas em uma BST."""

RESPOSTA = (
    "Inserções em ordem crescente ou decrescente podem formar um único ramo. "
    "A altura passa de aproximadamente log2(n) para n - 1, e a busca degrada de O(log n) para O(n)."
)

if __name__ == "__main__":
    print(RESPOSTA)
