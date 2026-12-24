"""Capítulo 9 — Projeto 8.

Função booleana recursiva ``equals`` para listas no estilo Lisp.
"""

from questao7 import THE_EMPTY_LIST, buildRange, first, isEmpty, rest


def equals(firstList, secondList):
    """Retorna True exatamente quando as duas listas são iguais."""
    if isEmpty(firstList) and isEmpty(secondList):
        return True
    if isEmpty(firstList) or isEmpty(secondList):
        return False
    return (first(firstList) == first(secondList) and
            equals(rest(firstList), rest(secondList)))


if __name__ == "__main__":
    numbers = buildRange(1, 5)
    print(equals(numbers, buildRange(1, 5)))
    print(equals(numbers, buildRange(1, 4)))
    print(equals(THE_EMPTY_LIST, THE_EMPTY_LIST))
