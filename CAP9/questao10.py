"""Capítulo 9 — Projeto 10.

Versões recursivas de ``map`` e ``filter`` para listas no estilo Lisp.
"""

from questao7 import (THE_EMPTY_LIST, buildRange, cons, first, isEmpty, rest)


def lispMap(function, lyst):
    """Aplica function a cada item e retorna uma nova lista Lisp."""
    if isEmpty(lyst):
        return THE_EMPTY_LIST
    return cons(function(first(lyst)), lispMap(function, rest(lyst)))


def lispFilter(predicate, lyst):
    """Retorna uma nova lista apenas com os itens aceitos por predicate."""
    if isEmpty(lyst):
        return THE_EMPTY_LIST
    filteredRest = lispFilter(predicate, rest(lyst))
    if predicate(first(lyst)):
        return cons(first(lyst), filteredRest)
    return filteredRest


if __name__ == "__main__":
    numbers = buildRange(1, 4)
    print(lispMap(lambda x: x ** 2, numbers))
    print(lispFilter(lambda x: x % 2 == 0, numbers))
