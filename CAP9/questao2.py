"""Capítulo 9 — Projeto 2.

Implementação completa de uma lista ordenada baseada em array.
"""


class ArraySortedList:
    """Lista ordenada que usa busca binária nas operações de conteúdo."""

    DEFAULT_CAPACITY = 10

    def __init__(self, sourceCollection=None):
        self.items = [None] * self.DEFAULT_CAPACITY
        self.size = 0
        self.modCount = 0
        if sourceCollection is not None:
            for item in sourceCollection:
                self.add(item)

    def __len__(self):
        return self.size

    def __iter__(self):
        for i in range(self.size):
            yield self.items[i]

    def __str__(self):
        return str(list(self))

    def getModCount(self):
        return self.modCount

    def incModCount(self):
        self.modCount += 1

    def _ensureCapacity(self):
        if self.size == len(self.items):
            self.items.extend([None] * max(1, len(self.items)))

    def _shrinkIfNeeded(self):
        capacity = len(self.items)
        if (capacity > self.DEFAULT_CAPACITY and
                self.size <= capacity // 4):
            newCapacity = max(self.DEFAULT_CAPACITY, capacity // 2)
            self.items = self.items[:self.size] + [None] * (
                newCapacity - self.size)

    def clear(self):
        self.items = [None] * self.DEFAULT_CAPACITY
        self.size = 0
        self.incModCount()

    def __getitem__(self, i):
        if i < 0 or i >= len(self):
            raise IndexError("Índice da lista fora do intervalo")
        return self.items[i]

    def _leftInsertionPoint(self, item):
        low, high = 0, len(self)
        while low < high:
            middle = (low + high) // 2
            if self.items[middle] < item:
                low = middle + 1
            else:
                high = middle
        return low

    def index(self, item):
        """Retorna a posição da primeira ocorrência usando busca binária."""
        position = self._leftInsertionPoint(item)
        if position == len(self) or self.items[position] != item:
            raise ValueError(f"{item!r} não está na lista")
        return position

    def __contains__(self, item):
        try:
            self.index(item)
            return True
        except ValueError:
            return False

    def add(self, item):
        """Insere o item na posição que mantém a ordem da lista."""
        position = self._leftInsertionPoint(item)
        self._ensureCapacity()
        for i in range(len(self), position, -1):
            self.items[i] = self.items[i - 1]
        self.items[position] = item
        self.size += 1
        self.incModCount()

    def pop(self, i=None):
        if i is None:
            i = len(self) - 1
        if i < 0 or i >= len(self):
            raise IndexError("Índice da lista fora do intervalo")
        item = self.items[i]
        for j in range(i, len(self) - 1):
            self.items[j] = self.items[j + 1]
        self.size -= 1
        self.items[self.size] = None
        self.incModCount()
        self._shrinkIfNeeded()
        return item

    def remove(self, item):
        return self.pop(self.index(item))

    def listIterator(self):
        """O iterador é concluído no Projeto 3."""
        from questao3 import ArraySortedListIterator
        return ArraySortedListIterator(self)


if __name__ == "__main__":
    numbers = ArraySortedList([30, 10, 20, 20])
    print(numbers)
    print(numbers.index(20))
    print(30 in numbers)
    numbers.remove(20)
    print(numbers)
