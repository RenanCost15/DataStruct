"""Capítulo 11 — Projeto 6: fator de carga e rehash de um HashSet."""

from questao5 import HashSet


class RehashingHashSet(HashSet):
    def __init__(self, sourceCollection=None, capacity=None):
        self.occupiedCount = 0
        super().__init__(None, capacity)
        if sourceCollection is not None:
            for item in sourceCollection:
                self.add(item)
            while self.loadFactor() > 0.8:
                self.rehash()

    def clear(self):
        super().clear()
        self.occupiedCount = 0

    def add(self, item):
        index = abs(hash(item)) % len(self.items)
        wasEmpty = self.items[index] is None
        oldSize = len(self)
        super().add(item)
        if len(self) > oldSize and wasEmpty:
            self.occupiedCount += 1

    def remove(self, item):
        index = abs(hash(item)) % len(self.items)
        removed = super().remove(item)
        if self.items[index] is None:
            self.occupiedCount -= 1
        return removed

    def loadFactor(self):
        return self.occupiedCount / len(self.items)

    def rehash(self):
        data = list(self)
        self.items = [None] * (len(self.items) * 2)
        self.size = 0
        self.occupiedCount = 0
        for item in data:
            self.add(item)


if __name__ == "__main__":
    values = list(range(9))
    collection = RehashingHashSet(values, capacity=10)
    print("Capacidade:", len(collection.items))
    print("Fator de carga:", collection.loadFactor())
    print(collection)
