"""Capítulo 12 — Projeto 7: tabela de rótulos do grafo."""

from questao1 import LinkedDirectedGraph as BaseGraph


class LinkedDirectedGraph(BaseGraph):
    def makeLabelTable(self):
        return {vertex.getLabel(): index
                for index, vertex in enumerate(self.getVertices())}


if __name__ == "__main__":
    graph = LinkedDirectedGraph("DBAC")
    print(graph.makeLabelTable())
