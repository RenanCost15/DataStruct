"""Capítulo 10 — Projeto 1.

Implementação completa da coleção árvore de busca binária encadeada.
"""

from collections import deque
from dataclasses import dataclass


@dataclass
class BSTNode:
    data: object
    left: object = None
    right: object = None


class LinkedBST:
    """Árvore de busca binária com nós encadeados."""

    def __init__(self, sourceCollection=None):
        self.root = None
        self.size = 0
        if sourceCollection is not None:
            for item in sourceCollection:
                self.add(item)

    def __len__(self):
        return self.size

    def isEmpty(self):
        return len(self) == 0

    def clear(self):
        self.root = None
        self.size = 0

    def __iter__(self):
        """Percurso padrão em pré-ordem, como definido no capítulo."""
        yield from self.preorder()

    def preorder(self):
        def visit(node):
            if node is not None:
                yield node.data
                yield from visit(node.left)
                yield from visit(node.right)
        return visit(self.root)

    def inorder(self):
        def visit(node):
            if node is not None:
                yield from visit(node.left)
                yield node.data
                yield from visit(node.right)
        return visit(self.root)

    def postorder(self):
        def visit(node):
            if node is not None:
                yield from visit(node.left)
                yield from visit(node.right)
                yield node.data
        return visit(self.root)

    def levelorder(self):
        if self.root is None:
            return iter(())

        def visit():
            queue = deque([self.root])
            while queue:
                node = queue.popleft()
                yield node.data
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)
        return visit()

    def __str__(self):
        if self.root is None:
            return "<árvore vazia>"
        lines = []

        def draw(node, level):
            if node is not None:
                draw(node.right, level + 1)
                lines.append("    " * level + repr(node.data))
                draw(node.left, level + 1)

        draw(self.root, 0)
        return "\n".join(lines)

    def __contains__(self, item):
        return self.find(item) is not None

    def find(self, item):
        probe = self.root
        while probe is not None:
            if item == probe.data:
                return probe.data
            probe = probe.left if item < probe.data else probe.right
        return None

    def count(self, item):
        return sum(1 for current in self.inorder() if current == item)

    def add(self, item):
        newNode = BSTNode(item)
        if self.root is None:
            self.root = newNode
        else:
            probe = self.root
            while True:
                if item < probe.data:
                    if probe.left is None:
                        probe.left = newNode
                        break
                    probe = probe.left
                else:
                    if probe.right is None:
                        probe.right = newNode
                        break
                    probe = probe.right
        self.size += 1

    def replace(self, item, newItem):
        probe = self.root
        while probe is not None:
            if item == probe.data:
                oldItem = probe.data
                probe.data = newItem
                return oldItem
            probe = probe.left if item < probe.data else probe.right
        return None

    def remove(self, item):
        """Remove e retorna uma ocorrência de item."""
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
                # Substitui pelo maior item da subárvore esquerda.
                parent = node
                predecessor = node.left
                while predecessor.right is not None:
                    parent = predecessor
                    predecessor = predecessor.right
                node.data = predecessor.data
                if parent is node:
                    parent.left = predecessor.left
                else:
                    parent.right = predecessor.left
            return node

        self.root = delete(self.root)
        if removed is None:
            raise KeyError(f"{item!r} não está na árvore")
        self.size -= 1
        return removed

    def clone(self):
        return LinkedBST(self)

    def __add__(self, other):
        result = self.clone()
        for item in other:
            result.add(item)
        return result

    def __eq__(self, other):
        if not isinstance(other, LinkedBST) or len(self) != len(other):
            return False

        def same(first, second):
            if first is None or second is None:
                return first is second
            return (first.data == second.data and
                    same(first.left, second.left) and
                    same(first.right, second.right))

        return same(self.root, other.root)


if __name__ == "__main__":
    tree = LinkedBST("DBACFEG")
    print(tree)
    print("Pré-ordem:", list(tree.preorder()))
    print("Em ordem:", list(tree.inorder()))
    print("Pós-ordem:", list(tree.postorder()))
    print("Por nível:", list(tree.levelorder()))
    tree.remove("D")
    print("Após remover D:", list(tree.inorder()))
