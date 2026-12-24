"""Capítulo 8 — Exercício sobre fila de prioridade baseada em array.

Uma estratégia é manter o array ordenado por prioridade, com o próximo item a
sair em sua extremidade lógica. ``add`` procura a posição e desloca itens:
O(n). ``peek`` e ``pop`` na extremidade custam O(1), exceto quando há
redimensionamento. A versão encadeada do capítulo também tem ``add`` O(n) e
``peek``/``pop`` O(1). O array tem melhor localidade e, quando suficientemente
cheio, usa menos memória; porém mantém capacidade ociosa e sofre picos de cópia
ao redimensionar. A versão encadeada cresce nó a nó, mas paga um vínculo extra
por item.
"""

if __name__ == "__main__":
    print(__doc__)
