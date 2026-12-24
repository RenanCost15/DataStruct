"""Capítulo 12 — Projeto 5: percurso em largura de um grafo."""

from collections import deque
from questao1 import LinkedDirectedGraph


def breadthFirst(graph, startLabel):
    start = graph.getVertex(startLabel)
    if start is None:
        raise KeyError(startLabel)
    graph.clearVertexMarks()
    queue = deque([start])
    start.setMark()
    labels = []
    while queue:
        vertex = queue.popleft()
        labels.append(vertex.getLabel())
        for neighbor in vertex.neighboringVertices():
            if not neighbor.isMarked():
                neighbor.setMark()
                queue.append(neighbor)
    return labels


if __name__ == "__main__":
    graph = LinkedDirectedGraph("ABCDE")
    for edge in (("A", "B"), ("A", "C"), ("B", "D"),
                 ("C", "D"), ("C", "E")):
        graph.addEdge(*edge)
    print(breadthFirst(graph, "A"))
