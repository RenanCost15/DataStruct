"""Capítulo 10 — Projeto 3: rebalanceamento de uma BST."""

from questao2 import BalancedAwareBST


class RebalanceableBST(BalancedAwareBST):
    def rebalance(self):
        items = list(self.inorder())
        self.clear()

        def addMiddle(left, right):
            if left > right:
                return
            middle = (left + right) // 2
            self.add(items[middle])
            addMiddle(left, middle - 1)
            addMiddle(middle + 1, right)

        addMiddle(0, len(items) - 1)


if __name__ == "__main__":
    tree = RebalanceableBST(range(1, 16))
    print("Altura antes:", tree.height())
    tree.rebalance()
    print("Altura depois:", tree.height())
    print(list(tree.inorder()))
