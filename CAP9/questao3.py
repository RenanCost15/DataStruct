"""Capítulo 9 — Projeto 3.

Iteradores para a lista ordenada com array e para a lista comum com array,
seguindo a hierarquia proposta no estudo de caso.
"""

from questao2 import ArraySortedList


class ArraySortedListIterator:
    """Navega por uma lista ordenada e permite apenas remoções."""

    def __init__(self, backingStore):
        self.backingStore = backingStore
        self.modCount = backingStore.getModCount()
        self.first()

    def _checkModification(self):
        if self.modCount != self.backingStore.getModCount():
            raise AttributeError("Modificação ilegal do armazenamento subjacente")

    def first(self):
        self.cursor = 0
        self.lastItemPos = -1

    def last(self):
        self.cursor = len(self.backingStore)
        self.lastItemPos = -1

    def hasNext(self):
        return self.cursor < len(self.backingStore)

    def next(self):
        if not self.hasNext():
            raise ValueError("Não há próximo item no iterador de lista")
        self._checkModification()
        self.lastItemPos = self.cursor
        self.cursor += 1
        return self.backingStore[self.lastItemPos]

    def hasPrevious(self):
        return self.cursor > 0

    def previous(self):
        if not self.hasPrevious():
            raise ValueError("Não há item anterior no iterador de lista")
        self._checkModification()
        self.cursor -= 1
        self.lastItemPos = self.cursor
        return self.backingStore[self.lastItemPos]

    def remove(self):
        if self.lastItemPos == -1:
            raise AttributeError("A posição atual está indefinida")
        self._checkModification()
        item = self.backingStore.pop(self.lastItemPos)
        if self.lastItemPos < self.cursor:
            self.cursor -= 1
        self.modCount += 1
        self.lastItemPos = -1
        return item


class ArrayListIterator(ArraySortedListIterator):
    """Acrescenta inserção e substituição ao iterador de lista ordenada."""

    def replace(self, item):
        if self.lastItemPos == -1:
            raise AttributeError("A posição atual está indefinida")
        self._checkModification()
        self.backingStore[self.lastItemPos] = item
        self.lastItemPos = -1

    def insert(self, item):
        self._checkModification()
        if self.lastItemPos == -1:
            self.backingStore.add(item)
        else:
            self.backingStore.insert(self.lastItemPos, item)
        self.lastItemPos = -1
        self.modCount += 1


class ArrayList(ArraySortedList):
    """Lista comum baseada em array, derivada da lista ordenada."""

    def index(self, item):
        for i in range(len(self)):
            if self.items[i] == item:
                return i
        raise ValueError(f"{item!r} não está na lista")

    def __setitem__(self, i, item):
        if i < 0 or i >= len(self):
            raise IndexError("Índice da lista fora do intervalo")
        self.items[i] = item

    def insert(self, i, item):
        self._ensureCapacity()
        if i < 0:
            i = 0
        elif i > len(self):
            i = len(self)
        for j in range(len(self), i, -1):
            self.items[j] = self.items[j - 1]
        self.items[i] = item
        self.size += 1
        self.incModCount()

    def add(self, item):
        self.insert(len(self), item)

    def listIterator(self):
        return ArrayListIterator(self)


if __name__ == "__main__":
    ordered = ArraySortedList([30, 10, 20])
    iterator = ordered.listIterator()
    print(iterator.next())
    iterator.remove()
    print(ordered)

    regular = ArrayList([30, 10, 20])
    iterator = regular.listIterator()
    print(iterator.next())
    iterator.replace(31)
    iterator.insert(5)
    print(regular)
