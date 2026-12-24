"""Capítulo 10 — Projeto 7: classes de nós de árvores de expressão."""

import operator


class ExpressionNode:
    def value(self):
        raise NotImplementedError

    def prefix(self):
        raise NotImplementedError

    def infix(self):
        raise NotImplementedError

    def postfix(self):
        raise NotImplementedError


class LeafNode(ExpressionNode):
    def __init__(self, data):
        self.data = data

    def value(self):
        return self.data

    def prefix(self):
        return str(self.data)

    def infix(self):
        return str(self.data)

    def postfix(self):
        return str(self.data)


class InteriorNode(ExpressionNode):
    OPERATIONS = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv,
    }

    def __init__(self, operatorSymbol, left, right):
        if operatorSymbol not in self.OPERATIONS:
            raise ValueError(f"Operador desconhecido: {operatorSymbol}")
        self.operator = operatorSymbol
        self.left = left
        self.right = right

    def value(self):
        return self.OPERATIONS[self.operator](self.left.value(), self.right.value())

    def prefix(self):
        return f"{self.operator} {self.left.prefix()} {self.right.prefix()}"

    def infix(self):
        return f"({self.left.infix()} {self.operator} {self.right.infix()})"

    def postfix(self):
        return f"{self.left.postfix()} {self.right.postfix()} {self.operator}"


class ExpressionTree:
    def __init__(self, root):
        if root is None:
            raise ValueError("Uma árvore de expressão não pode estar vazia")
        self.root = root

    def value(self):
        return self.root.value()

    def prefix(self):
        return self.root.prefix()

    def infix(self):
        return self.root.infix()

    def postfix(self):
        return self.root.postfix()


if __name__ == "__main__":
    tree = ExpressionTree(
        InteriorNode("+", InteriorNode("*", LeafNode(3), LeafNode(5)), LeafNode(4))
    )
    print(tree.infix(), tree.prefix(), tree.postfix(), tree.value(), sep="\n")
