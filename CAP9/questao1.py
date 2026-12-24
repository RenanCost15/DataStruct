"""Capítulo 9 — Projeto 1.

Iterador de lista para uma implementação encadeada. A estrutura circular
duplamente encadeada com nó sentinela permite que todas as operações do
iterador sejam executadas em tempo constante.
"""


class TwoWayNode:
    """Nó de uma estrutura duplamente encadeada."""

    def __init__(self, data=None, previous=None, next=None):
        self.data = data
        self.previous = previous
        self.next = next


class LinkedList:
    """Lista baseada em uma estrutura circular duplamente encadeada."""

    def __init__(self, sourceCollection=None):
        self.head = TwoWayNode()
        self.head.previous = self.head.next = self.head
        self.size = 0
        self.modCount = 0
        if sourceCollection is not None:
            for item in sourceCollection:
                self.add(item)

    def __len__(self):
        return self.size

    def __iter__(self):
        cursor = self.head.next
        while cursor is not self.head:
            yield cursor.data
            cursor = cursor.next

    def __str__(self):
        return str(list(self))

    def getModCount(self):
        return self.modCount

    def incModCount(self):
        self.modCount += 1

    def getNode(self, i):
        """Retorna o nó na posição i; i pode ser len(self) para a sentinela."""
        if i < 0 or i > len(self):
            raise IndexError("Índice da lista fora do intervalo")
        if i == len(self):
            return self.head
        if i == len(self) - 1:
            return self.head.previous
        probe = self.head.next
        while i > 0:
            probe = probe.next
            i -= 1
        return probe

    def __getitem__(self, i):
        if i < 0 or i >= len(self):
            raise IndexError("Índice da lista fora do intervalo")
        return self.getNode(i).data

    def __setitem__(self, i, item):
        if i < 0 or i >= len(self):
            raise IndexError("Índice da lista fora do intervalo")
        self.getNode(i).data = item

    def insert(self, i, item):
        if i < 0:
            i = 0
        elif i > len(self):
            i = len(self)
        node = self.getNode(i)
        newNode = TwoWayNode(item, node.previous, node)
        node.previous.next = newNode
        node.previous = newNode
        self.size += 1
        self.incModCount()

    def add(self, item):
        self.insert(len(self), item)

    def pop(self, i=None):
        if i is None:
            i = len(self) - 1
        if i < 0 or i >= len(self):
            raise IndexError("Índice da lista fora do intervalo")
        node = self.getNode(i)
        node.previous.next = node.next
        node.next.previous = node.previous
        self.size -= 1
        self.incModCount()
        return node.data

    def index(self, item):
        for i, current in enumerate(self):
            if current == item:
                return i
        raise ValueError(f"{item!r} não está na lista")

    def remove(self, item):
        return self.pop(self.index(item))

    def listIterator(self):
        return LinkedListIterator(self)


class LinkedListIterator:
    """Iterador posicional de tempo constante para ``LinkedList``."""

    def __init__(self, backingStore):
        self.backingStore = backingStore
        self.modCount = backingStore.getModCount()
        self.first()

    def _checkModification(self):
        if self.modCount != self.backingStore.getModCount():
            raise AttributeError("Modificação ilegal do armazenamento subjacente")

    def first(self):
        self.cursor = self.backingStore.head.next
        self.lastNode = None
        self.lastMove = None

    def last(self):
        self.cursor = self.backingStore.head
        self.lastNode = None
        self.lastMove = None

    def hasNext(self):
        return self.cursor is not self.backingStore.head

    def next(self):
        if not self.hasNext():
            raise ValueError("Não há próximo item no iterador de lista")
        self._checkModification()
        self.lastNode = self.cursor
        self.cursor = self.cursor.next
        self.lastMove = "next"
        return self.lastNode.data

    def hasPrevious(self):
        return self.cursor.previous is not self.backingStore.head

    def previous(self):
        if not self.hasPrevious():
            raise ValueError("Não há item anterior no iterador de lista")
        self._checkModification()
        self.cursor = self.cursor.previous
        self.lastNode = self.cursor
        self.lastMove = "previous"
        return self.lastNode.data

    def replace(self, item):
        if self.lastNode is None:
            raise AttributeError("A posição atual está indefinida")
        self._checkModification()
        self.lastNode.data = item
        self.lastNode = None
        self.lastMove = None

    def insert(self, item):
        self._checkModification()
        if self.lastNode is None:
            # Com posição indefinida, acrescenta ao final, como no iterador
            # baseado em array discutido no capítulo.
            sentinel = self.backingStore.head
            newNode = TwoWayNode(item, sentinel.previous, sentinel)
            sentinel.previous.next = newNode
            sentinel.previous = newNode
            if self.cursor is sentinel:
                self.cursor = newNode
        else:
            target = self.lastNode
            newNode = TwoWayNode(item, target.previous, target)
            target.previous.next = newNode
            target.previous = newNode
            # Mantém a mesma posição lógica do cursor da versão com array.
            if self.lastMove == "next":
                self.cursor = target
            else:
                self.cursor = newNode
        self.backingStore.size += 1
        self.backingStore.incModCount()
        self.modCount += 1
        self.lastNode = None
        self.lastMove = None

    def remove(self):
        if self.lastNode is None:
            raise AttributeError("A posição atual está indefinida")
        self._checkModification()
        node = self.lastNode
        if self.cursor is node:
            self.cursor = node.next
        node.previous.next = node.next
        node.next.previous = node.previous
        self.backingStore.size -= 1
        self.backingStore.incModCount()
        self.modCount += 1
        self.lastNode = None
        self.lastMove = None


if __name__ == "__main__":
    numbers = LinkedList([10, 20, 30])
    iterator = numbers.listIterator()
    print(iterator.next())
    iterator.replace(11)
    print(iterator.next())
    iterator.insert(15)
    print(numbers)
    iterator.last()
    print(iterator.previous())
    iterator.remove()
    print(numbers)
