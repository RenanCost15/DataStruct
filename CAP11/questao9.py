"""Capítulo 11 — Projeto 9: dicionário ordenado baseado em árvore."""

from dataclasses import dataclass
from questao8 import BinarySearchTree


@dataclass
class Entry:
    key: object
    value: object = None

    def __lt__(self, other):
        return self.key < other.key

    def __eq__(self, other):
        return isinstance(other, Entry) and self.key == other.key


class TreeSortedDict:
    def __init__(self, sourceCollection=None):
        self.items = BinarySearchTree()
        if sourceCollection is not None:
            for key, value in sourceCollection:
                self[key] = value

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return (entry.key for entry in self.items.inorder())

    def __contains__(self, key):
        return self.items.find(Entry(key)) is not None

    def __getitem__(self, key):
        entry = self.items.find(Entry(key))
        if entry is None:
            raise KeyError(key)
        return entry.value

    def __setitem__(self, key, value):
        entry = self.items.find(Entry(key))
        if entry is None:
            self.items.add(Entry(key, value))
        else:
            entry.value = value

    def pop(self, key, default=None):
        entry = self.items.find(Entry(key))
        if entry is None:
            return default
        self.items.remove(Entry(key))
        return entry.value

    def keys(self):
        return iter(self)

    def values(self):
        return (self[key] for key in self)

    def entries(self):
        return ((key, self[key]) for key in self)

    def __str__(self):
        return "{" + ", ".join(f"{key!r}: {self[key]!r}" for key in self) + "}"

    def __add__(self, other):
        result = TreeSortedDict(self.entries())
        for key, value in other.entries():
            result[key] = value
        return result


if __name__ == "__main__":
    dictionary = TreeSortedDict([("C", 3), ("A", 1), ("B", 2)])
    dictionary["B"] = 20
    print(dictionary)
    print(list(dictionary.keys()), list(dictionary.values()))
