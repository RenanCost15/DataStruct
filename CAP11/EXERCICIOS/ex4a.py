"""Exercício 4.1 — Uso do fator de carga em ``HashDict.__setitem__``."""

RESPOSTA = (
    "Ao inserir uma chave nova, __setitem__ pode calcular (size + 1) / capacity. "
    "Se o resultado ultrapassar um limite, como 0,8, deve salvar as entradas, duplicar o array, "
    "zerar o tamanho e reinserir cada entrada para recalcular seus índices; só então insere a nova chave. "
    "A substituição do valor de uma chave já existente não exige rehash."
)

if __name__ == "__main__":
    print(RESPOSTA)
