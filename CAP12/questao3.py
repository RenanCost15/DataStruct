"""Capítulo 12 — Projeto 3: árvore geradora mínima pelo algoritmo de Prim."""

from questao1 import LinkedDirectedGraph


def spanTree(graph, startLabel):
    start = graph.getVertex(startLabel)
    if start is None:
        raise KeyError(startLabel)
    graph.clearVertexMarks()
    graph.clearEdgeMarks()
    start.setMark()
    result = []

    while len(result) < len(graph) - 1:
        candidate = None
        for vertex in graph.getVertices():
            if not vertex.isMarked():
                continue
            for edge in vertex.incidentEdges():
                if edge.getToVertex().isMarked():
                    continue
                if candidate is None or edge.getWeight() < candidate.getWeight():
                    candidate = edge
        if candidate is None:
            break
        candidate.setMark()
        candidate.getToVertex().setMark()
        result.append(candidate)
    return result


def addUndirectedEdge(graph, first, second, weight):
    graph.addEdge(first, second, weight)
    graph.addEdge(second, first, weight)


if __name__ == "__main__":
    graph = LinkedDirectedGraph("ABCDE")
    for first, second, weight in (("A", "B", 2), ("A", "C", 5),
                                  ("B", "C", 1), ("B", "D", 4),
                                  ("C", "E", 3), ("D", "E", 2)):
        addUndirectedEdge(graph, first, second, weight)
    tree = spanTree(graph, "A")
    print([str(edge) for edge in tree], "peso =", sum(edge.getWeight() for edge in tree))
