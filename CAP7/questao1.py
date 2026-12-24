"""Capítulo 7 — Projeto 1: implementações completa de pilha."""


class AbstractStack:
    def __init__(self, sourceCollection=None):
        self.size = 0
        if sourceCollection:
            for item in sourceCollection:
                self.push(item)

    def __len__(self):
        return self.size

    def isEmpty(self):
        return len(self) == 0

    def add(self, item):
        self.push(item)

    def __str__(self):
        return "[" + ", ".join(map(str, self)) + "]"


class ArrayStack(AbstractStack):
    DEFAULT_CAPACITY = 10

    def __init__(self, sourceCollection=None):
        self.items = [None] * self.DEFAULT_CAPACITY
        super().__init__(sourceCollection)

    def __iter__(self):
        for index in range(len(self)):
            yield self.items[index]

    def clear(self):
        self.items = [None] * self.DEFAULT_CAPACITY
        self.size = 0

    def peek(self):
        if self.isEmpty():
            raise KeyError("A pilha está vazia.")
        return self.items[len(self) - 1]

    def push(self, item):
        if len(self) == len(self.items):
            self.items.extend([None] * len(self.items))
        self.items[len(self)] = item
        self.size += 1

    def pop(self):
        if self.isEmpty():
            raise KeyError("A pilha está vazia.")
        item = self.items[len(self) - 1]
        self.size -= 1
        self.items[len(self)] = None
        if (len(self) <= len(self.items) // 4
                and len(self.items) >= self.DEFAULT_CAPACITY * 2):
            self.items = self.items[:max(self.DEFAULT_CAPACITY,
                                         len(self.items) // 2)]
        return item


class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class LinkedStack(AbstractStack):
    def __init__(self, sourceCollection=None):
        self.items = None
        super().__init__(sourceCollection)

    def __iter__(self):
        values = []
        probe = self.items
        while probe is not None:
            values.append(probe.data)
            probe = probe.next
        return iter(reversed(values))

    def clear(self):
        self.items = None
        self.size = 0

    def peek(self):
        if self.isEmpty():
            raise KeyError("A pilha está vazia.")
        return self.items.data

    def push(self, item):
        self.items = Node(item, self.items)
        self.size += 1

    def pop(self):
        if self.isEmpty():
            raise KeyError("A pilha está vazia.")
        item = self.items.data
        self.items = self.items.next
        self.size -= 1
        return item


if __name__ == "__main__":
    for stackType in (ArrayStack, LinkedStack):
        stack = stackType(range(1, 12))
        print(stackType.__name__, stack, "topo:", stack.peek())
        print("retirada:", [stack.pop() for _ in range(11)])
        try:
            stack.pop()
        except KeyError as error:
            print("Exceção esperada:", error)
