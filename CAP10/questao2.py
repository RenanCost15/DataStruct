"""Capítulo 10 — Projeto 2: altura e verificação de balanceamento."""

from math import log2
from questao1 import LinkedBST


class BalancedAwareBST(LinkedBST):
    def height(self):
        """Retorna -1 para a árvore vazia e 0 para uma árvore de um nó."""
        def measure(node):
            if node is None:
                return -1
            return 1 + max(measure(node.left), measure(node.right))
        return measure(self.root)

    def isBalanced(self):
        if len(self) <= 1:
            return True
        return self.height() < 2 * log2(len(self))


if __name__ == "__main__":
    balanced = BalancedAwareBST("DBACFEG")
    linear = BalancedAwareBST("ABCDEFG")
    print("Balanceada:", balanced.height(), balanced.isBalanced())
    print("Linear:", linear.height(), linear.isBalanced())
