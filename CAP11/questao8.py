"""Capítulo 11 — Projeto 8: conjunto ordenado baseado em árvore."""

from dataclasses import dataclass


@dataclass
class TreeNode:
    data: object
    left: object = None
    right: object = None


class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def __len__(self):
        return self.size

    def find(self, item):
        node = self.root
        while node is not None:
            if item == node.data:
                return node.data
            node = node.left if item < node.data else node.right
        return None

    def add(self, item):
        if self.root is None:
            self.root = TreeNode(item)
        else:
            node = self.root
            while True:
                side = "left" if item < node.data else "right"
                child = getattr(node, side)
                if child is None:
                    setattr(node, side, TreeNode(item))
                    break
                node = child
        self.size += 1

    def inorder(self):
        def visit(node):
            if node is not None:
                yield from visit(node.left)
                yield node.data
                yield from visit(node.right)
        return visit(self.root)

    def remove(self, item):
        removed = None

        def delete(node):
            nonlocal removed
            if node is None:
                return None
            if item < node.data:
                node.left = delete(node.left)
            elif item > node.data:
                node.right = delete(node.right)
            else:
                removed = node.data
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                parent, replacement = node, node.left
                while replacement.right is not None:
                    parent, replacement = replacement, replacement.right
                node.data = replacement.data
                if parent is node:
                    parent.left = replacement.left
                else:
                    parent.right = replacement.left
            return node

        self.root = delete(self.root)
        if removed is None:
            raise KeyError(item)
        self.size -= 1
        return removed


class TreeSortedSet:
    def __init__(self, sourceCollection=None):
        self.items = BinarySearchTree()
        if sourceCollection is not None:
            for item in sourceCollection:
                self.add(item)

    def __len__(self):
        return len(self.items)

    def __contains__(self, item):
        return self.items.find(item) is not None

    def __iter__(self):
        return self.items.inorder()

    def __str__(self):
        return "{" + ", ".join(map(str, self)) + "}"

    def add(self, item):
        if item not in self:
            self.items.add(item)

    def remove(self, item):
        return self.items.remove(item)

    def __eq__(self, other):
        return isinstance(other, TreeSortedSet) and list(self) == list(other)

    def __or__(self, other):
        result = TreeSortedSet(self)
        for item in other:
            result.add(item)
        return result

    def __and__(self, other):
        return TreeSortedSet(item for item in self if item in other)

    def __sub__(self, other):
        return TreeSortedSet(item for item in self if item not in other)

    def issubset(self, other):
        return all(item in other for item in self)


if __name__ == "__main__":
    first = TreeSortedSet([7, 2, 9, 2, 5])
    second = TreeSortedSet([5, 8, 9])
    print(first, first | second, first & second, first - second)
