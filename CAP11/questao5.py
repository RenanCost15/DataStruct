"""Capítulo 11 — Projeto 5: implementação completa de conjunto com hashing."""

from dataclasses import dataclass


@dataclass
class Node:
    data: object
    next: object = None


class HashSet:
    DEFAULT_CAPACITY = 11

    def __init__(self, sourceCollection=None, capacity=None):
        self.items = [None] * (capacity or self.DEFAULT_CAPACITY)
        self.size = 0
        self.foundNode = self.priorNode = None
        self.index = -1
        if sourceCollection is not None:
            for item in sourceCollection:
                self.add(item)

    def __len__(self):
        return self.size

    def __iter__(self):
        for chain in self.items:
            node = chain
            while node is not None:
                yield node.data
                node = node.next

    def __str__(self):
        return "{" + ", ".join(map(str, self)) + "}"

    def __contains__(self, item):
        self.index = abs(hash(item)) % len(self.items)
        self.priorNode = None
        self.foundNode = self.items[self.index]
        while self.foundNode is not None:
            if self.foundNode.data == item:
                return True
            self.priorNode = self.foundNode
            self.foundNode = self.foundNode.next
        return False

    def clear(self):
        self.items = [None] * len(self.items)
        self.size = 0
        self.foundNode = self.priorNode = None
        self.index = -1

    def add(self, item):
        if item not in self:
            self.items[self.index] = Node(item, self.items[self.index])
            self.size += 1

    def remove(self, item):
        if item not in self:
            raise KeyError(f"{item!r} não está no conjunto")
        if self.priorNode is None:
            self.items[self.index] = self.foundNode.next
        else:
            self.priorNode.next = self.foundNode.next
        self.size -= 1
        return item

    def __or__(self, other):
        result = HashSet(self, max(len(self.items), len(other.items)))
        for item in other:
            result.add(item)
        return result

    def __and__(self, other):
        return HashSet((item for item in self if item in other), len(self.items))

    def __sub__(self, other):
        return HashSet((item for item in self if item not in other), len(self.items))

    def issubset(self, other):
        return all(item in other for item in self)

    def __eq__(self, other):
        return isinstance(other, HashSet) and len(self) == len(other) and self.issubset(other)


if __name__ == "__main__":
    first = HashSet([1, 2, 3, 3])
    second = HashSet([3, 4])
    print(first, first | second, first & second, first - second)
    first.remove(2)
    print(first)
