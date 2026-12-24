"""Capítulo 9 — Exercícios, bloco 2, item 1.

Para bags, tanto ArrayList quanto LinkedList podem funcionar, pois a ordem não
é relevante. Para pilhas, ambas funcionam bem se o topo ficar numa extremidade
com inserção e remoção O(1). Para filas, uma LinkedList com acesso direto à
cabeça e à cauda funciona bem; uma ArrayList comum é ruim se remover a frente
exigir deslocar todos os itens. Uma fila circular baseada em array evita esse
problema, mas já é uma implementação especializada.
"""

if __name__ == "__main__":
    print(__doc__)
