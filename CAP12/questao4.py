"""Capítulo 12 — Projeto 4: caminhos mínimos de fonte única de Dijkstra."""

from questao1 import LinkedDirectedGraph

INFINITY = "-"


def shortestPaths(graph, startLabel):
    start = graph.getVertex(startLabel)
    if start is None:
        raise KeyError(startLabel)
    vertices = list(graph.getVertices())
    distance = {vertex: INFINITY for vertex in vertices}
    parent = {vertex: None for vertex in vertices}
    included = set()
    distance[start] = 0

    while len(included) < len(vertices):
        available = [vertex for vertex in vertices
                     if vertex not in included and distance[vertex] != INFINITY]
        if not available:
            break
        current = min(available, key=lambda vertex: distance[vertex])
        included.add(current)
        for edge in current.incidentEdges():
            neighbor = edge.getToVertex()
            if neighbor in included:
                continue
            weight = 1 if edge.getWeight() is None else edge.getWeight()
            newDistance = distance[current] + weight
            if distance[neighbor] == INFINITY or newDistance < distance[neighbor]:
                distance[neighbor] = newDistance
                parent[neighbor] = current

    return [[vertex, distance[vertex], parent[vertex]] for vertex in vertices]


if __name__ == "__main__":
    graph = LinkedDirectedGraph("ABCDE")
    for edge in (("A", "B", 4), ("A", "C", 1), ("C", "B", 2),
                 ("B", "D", 1), ("C", "D", 5), ("D", "E", 3)):
        graph.addEdge(*edge)
    for vertex, distance, parent in shortestPaths(graph, "A"):
        print(vertex, distance, parent)
