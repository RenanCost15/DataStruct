"""Exercício 3.8 — Como funciona o encadeamento?"""

RESPOSTA = (
    "Cada célula do array é um bucket que referencia uma cadeia de itens com o mesmo índice de origem. "
    "A inserção acrescenta o item à cadeia; busca e remoção calculam o bucket e percorrem somente essa cadeia."
)

if __name__ == "__main__":
    print(RESPOSTA)
