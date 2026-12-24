"""Capítulo 12 — Projeto 9: caminhos mínimos entre todos os pares (Floyd)."""

from questao8 import LinkedDirectedGraph, formatDistanceMatrix

INFINITY = LinkedDirectedGraph.INFINITY


def addWithInfinity(first, second):
    if first == INFINITY or second == INFINITY:
        return INFINITY
    return first + second


def minWithInfinity(first, second):
    if first == INFINITY:
        return second
    if second == INFINITY:
        return first
    return min(first, second)


def allPairsShortestPaths(matrix):
    size = len(matrix)
    for intermediate in range(size):
        for source in range(size):
            for target in range(size):
                through = addWithInfinity(
                    matrix[source][intermediate],
                    matrix[intermediate][target],
                )
                matrix[source][target] = minWithInfinity(
                    matrix[source][target], through
                )
    return matrix


def addUndirectedEdge(graph, first, second, weight):
    graph.addEdge(first, second, weight)
    graph.addEdge(second, first, weight)


if __name__ == "__main__":
    graph = LinkedDirectedGraph("ABCDEFG")
    for edge in (("A", "B", 80), ("B", "C", 79), ("B", "E", 153),
                 ("C", "D", 78), ("C", "F", 74), ("D", "E", 98),
                 ("D", "F", 89), ("F", "G", 67)):
        addUndirectedEdge(graph, *edge)
    labels = graph.makeLabelTable()
    matrix = graph.makeDistanceMatrix()
    print("Antes:\n" + formatDistanceMatrix(matrix, labels))
    allPairsShortestPaths(matrix)
    print("\nDepois:\n" + formatDistanceMatrix(matrix, labels))
