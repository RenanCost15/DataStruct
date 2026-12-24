"""Capítulo 12 — Projeto 6: verificação da existência de um caminho."""

from questao1 import LinkedDirectedGraph


def hasPath(graph, fromLabel, toLabel):
    start = graph.getVertex(fromLabel)
    target = graph.getVertex(toLabel)
    if start is None or target is None:
        raise KeyError("Os dois rótulos devem pertencer ao grafo")
    graph.clearVertexMarks()
    stack = [start]
    start.setMark()
    while stack:
        vertex = stack.pop()
        if vertex == target:
            return True
        for neighbor in vertex.neighboringVertices():
            if not neighbor.isMarked():
                neighbor.setMark()
                stack.append(neighbor)
    return False


if __name__ == "__main__":
    graph = LinkedDirectedGraph("ABCDE")
    graph.addEdge("A", "B")
    graph.addEdge("B", "C")
    graph.addEdge("D", "E")
    print(hasPath(graph, "A", "C"), hasPath(graph, "A", "E"))
