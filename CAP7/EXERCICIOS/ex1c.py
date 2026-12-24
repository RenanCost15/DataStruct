"""Capítulo 7 — Exercícios, bloco 1, item 3.

O contador funciona apenas quando há um único tipo de delimitador. Com tipos
misturados, ele não registra a ordem de aninhamento. Por exemplo, ``([)]`` tem
a mesma quantidade de aberturas e fechamentos e nunca precisa tornar um
contador global negativo, mas é inválida: ``)`` tenta fechar ``(`` enquanto
``[`` ainda está aberto. A pilha preserva o tipo e a ordem dos delimitadores.
"""

if __name__ == "__main__":
    print(__doc__)
