"""Capítulo 9 — Projeto 9.

Função recursiva ``removeAll`` para listas no estilo Lisp.
"""

from questao7 import (THE_EMPTY_LIST, cons, first, isEmpty, rest)


def removeAll(item, lyst):
    """Retorna uma nova lista sem nenhuma ocorrência de item."""
    if isEmpty(lyst):
        return THE_EMPTY_LIST
    if item == first(lyst):
        return removeAll(item, rest(lyst))
    return cons(first(lyst), removeAll(item, rest(lyst)))


if __name__ == "__main__":
    numbers = cons(2, cons(2, cons(3, THE_EMPTY_LIST)))
    print(numbers)
    print(removeAll(2, numbers))
    print(removeAll(3, numbers))
