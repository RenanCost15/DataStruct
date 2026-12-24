"""Capítulo 10 — Projeto 5: busca de itens dentro de um intervalo."""

from questao1 import LinkedBST


class RangeBST(LinkedBST):
    def rangeFind(self, low, high):
        if low > high:
            low, high = high, low
        result = []

        def visit(node):
            if node is None:
                return
            if node.data > low:
                visit(node.left)
            if low <= node.data <= high:
                result.append(node.data)
            if node.data < high:
                visit(node.right)

        visit(self.root)
        return result


if __name__ == "__main__":
    tree = RangeBST([8, 3, 10, 1, 6, 14, 4, 7, 13])
    print(tree.rangeFind(4, 11))
