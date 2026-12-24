"""Exercício 2.2 — Consequências de acrescentar itens sem verificar duplicatas."""

RESPOSTA = (
    "add passaria a O(1), mas a estrutura deixaria de ser um conjunto: len e iteração contariam duplicatas; "
    "remove poderia eliminar apenas uma ocorrência; igualdade, união, interseção e diferença poderiam produzir resultados incorretos."
)

if __name__ == "__main__":
    print(RESPOSTA)
