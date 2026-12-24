"""Capítulo 11 — Projeto 7: implementação completa de dicionário com hashing."""

from dataclasses import dataclass
from questao5 import Node


@dataclass
class Entry:
    key: object
    value: object


class HashDict:
    DEFAULT_CAPACITY = 11

    def __init__(self, sourceCollection=None, capacity=None):
        self.items = [None] * (capacity or self.DEFAULT_CAPACITY)
        self.size = 0
        self.index = -1
        self.foundNode = self.priorNode = None
        if sourceCollection is not None:
            for key, value in sourceCollection:
                self[key] = value

    def __len__(self):
        return self.size

    def __iter__(self):
        for chain in self.items:
            node = chain
            while node is not None:
                yield node.data.key
                node = node.next

    def __contains__(self, key):
        self.index = abs(hash(key)) % len(self.items)
        self.priorNode = None
        self.foundNode = self.items[self.index]
        while self.foundNode is not None:
            if self.foundNode.data.key == key:
                return True
            self.priorNode = self.foundNode
            self.foundNode = self.foundNode.next
        return False

    def __getitem__(self, key):
        if key not in self:
            raise KeyError(key)
        return self.foundNode.data.value

    def get(self, key, default=None):
        return self[key] if key in self else default

    def __setitem__(self, key, value):
        if key in self:
            self.foundNode.data.value = value
        else:
            self.items[self.index] = Node(Entry(key, value), self.items[self.index])
            self.size += 1

    def pop(self, key, default=None):
        if key not in self:
            return default
        value = self.foundNode.data.value
        if self.priorNode is None:
            self.items[self.index] = self.foundNode.next
        else:
            self.priorNode.next = self.foundNode.next
        self.size -= 1
        return value

    def keys(self):
        return iter(self)

    def values(self):
        return (self[key] for key in self)

    def entries(self):
        return ((key, self[key]) for key in self)

    def __str__(self):
        return "{" + ", ".join(f"{key!r}: {self[key]!r}" for key in self) + "}"


if __name__ == "__main__":
    dictionary = HashDict([("A", 1), ("B", 2)])
    dictionary["C"] = 3
    dictionary["B"] = 20
    print(dictionary)
    print(dictionary.pop("A"), list(dictionary.values()))
