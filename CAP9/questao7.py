"""Capítulo 9 — Projeto 7.

Função recursiva ``insert`` para listas no estilo Lisp.
"""

from dataclasses import dataclass


THE_EMPTY_LIST = None


@dataclass(frozen=True)
class Pair:
    data: object
    next: object = THE_EMPTY_LIST

    def __repr__(self):
        values = []
        cursor = self
        while cursor is not THE_EMPTY_LIST:
            values.append(repr(cursor.data))
            cursor = cursor.next
        return "(" + " ".join(values) + ")"


def isEmpty(lyst):
    return lyst is THE_EMPTY_LIST


def first(lyst):
    if isEmpty(lyst):
        raise ValueError("Uma lista vazia não possui primeiro item")
    return lyst.data


def rest(lyst):
    if isEmpty(lyst):
        raise ValueError("Uma lista vazia não possui restante")
    return lyst.next


def cons(item, lyst):
    return Pair(item, lyst)


def buildRange(lower, upper):
    if lower > upper:
        raise ValueError("lower deve ser menor ou igual a upper")
    if lower == upper:
        return cons(lower, THE_EMPTY_LIST)
    return cons(lower, buildRange(lower + 1, upper))


def insert(index, item, lyst):
    """Retorna uma nova lista com item inserido na posição index."""
    if index < 0:
        raise IndexError("Índice da lista fora do intervalo")
    if index == 0:
        return cons(item, lyst)
    if isEmpty(lyst):
        raise IndexError("Índice da lista fora do intervalo")
    return cons(first(lyst), insert(index - 1, item, rest(lyst)))


if __name__ == "__main__":
    numbers = buildRange(1, 5)
    print(numbers)
    print(insert(2, 66, numbers))
    print(numbers)
