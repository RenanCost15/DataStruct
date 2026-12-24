"""Capítulo 10 — Projeto 4: sucessor e predecessor em uma BST."""

from questao1 import LinkedBST


class NeighborBST(LinkedBST):
    def successor(self, item):
        candidate = None
        probe = self.root
        while probe is not None:
            if probe.data > item:
                candidate = probe.data
                probe = probe.left
            else:
                probe = probe.right
        return candidate

    def predecessor(self, item):
        candidate = None
        probe = self.root
        while probe is not None:
            if probe.data < item:
                candidate = probe.data
                probe = probe.right
            else:
                probe = probe.left
        return candidate


if __name__ == "__main__":
    tree = NeighborBST([10, 5, 15, 3, 7, 12, 18])
    for target in (2, 7, 11, 18, 20):
        print(target, tree.predecessor(target), tree.successor(target))
