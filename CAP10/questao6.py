"""Capítulo 10 — Projeto 6.

Conjunto ordenado encadeado baseado em árvore e comparação com uma versão
baseada em array.
"""

from bisect import bisect_left, insort
from random import Random
from time import perf_counter
from questao1 import LinkedBST


class ArraySortedSet:
    def __init__(self, source=None):
        self.items = []
        if source is not None:
            for item in source:
                self.add(item)

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __contains__(self, item):
        position = bisect_left(self.items, item)
        return position < len(self.items) and self.items[position] == item

    def add(self, item):
        if item not in self:
            insort(self.items, item)

    def remove(self, item):
        position = bisect_left(self.items, item)
        if position == len(self.items) or self.items[position] != item:
            raise KeyError(item)
        self.items.pop(position)


class TreeSortedSet:
    def __init__(self, source=None):
        self.tree = LinkedBST()
        if source is not None:
            for item in source:
                self.add(item)

    def __len__(self):
        return len(self.tree)

    def __iter__(self):
        return self.tree.inorder()

    def __contains__(self, item):
        return item in self.tree

    def add(self, item):
        if item not in self.tree:
            self.tree.add(item)

    def remove(self, item):
        return self.tree.remove(item)

    def __str__(self):
        return "{" + ", ".join(map(str, self)) + "}"


def comparePerformance(size=3000, seed=7):
    """Retorna tempos observados; os valores variam conforme o computador."""
    values = list(range(size))
    Random(seed).shuffle(values)
    result = {}
    for collectionType in (ArraySortedSet, TreeSortedSet):
        start = perf_counter()
        collection = collectionType(values)
        addTime = perf_counter() - start
        start = perf_counter()
        for item in values[::10]:
            item in collection
        containsTime = perf_counter() - start
        start = perf_counter()
        for item in values[::10]:
            collection.remove(item)
        removeTime = perf_counter() - start
        result[collectionType.__name__] = (addTime, containsTime, removeTime)
    return result


if __name__ == "__main__":
    print(TreeSortedSet([7, 2, 9, 2, 5]))
    for name, times in comparePerformance().items():
        print(name, dict(zip(("add", "in", "remove"), times)))
