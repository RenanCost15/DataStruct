"""Capítulo 10 — Projeto 8: operador de exponenciação em árvores de expressão."""

from questao7 import ExpressionTree, InteriorNode, LeafNode


class PowerInteriorNode(InteriorNode):
    OPERATIONS = dict(InteriorNode.OPERATIONS, **{"^": pow})


if __name__ == "__main__":
    tree = ExpressionTree(
        PowerInteriorNode("^", LeafNode(2), PowerInteriorNode("^", LeafNode(3), LeafNode(2)))
    )
    print(tree.infix())
    print(tree.value())
