"""Capítulo 9 — Exercícios, bloco 2, item 2.

Vantagem: a herança poderia reutilizar armazenamento, tamanho e alguns métodos
das bags. Desvantagens: uma lista tem ordem e operações posicionais que não
fazem parte do contrato de bag; a relação de subtipo não expressa bem a
abstração. Além disso, LinkedList precisa de nós duplos para iteradores
eficientes, enquanto LinkedBag usa nós simples. Isso força sobrescritas e pode
herdar comportamento inadequado. É melhor compartilhar uma classe abstrata de
coleção e implementar cada representação de acordo com seu contrato.
"""

if __name__ == "__main__":
    print(__doc__)
