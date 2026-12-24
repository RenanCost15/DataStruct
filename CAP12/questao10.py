"""Capítulo 12 — Projeto 10.

Refinamento dos operadores ``in``, ``==`` e ``+`` e implementação de ``clone``.
"""

from questao8 import LinkedDirectedGraph as MatrixGraph


class LinkedDirectedGraph(MatrixGraph):
    def __contains__(self, label):
        return self.containsVertex(label)

    def _edgeDescriptions(self):
        return {
            (edge.vertex1.getLabel(), edge.vertex2.getLabel(), edge.getWeight())
            for edge in self.edges()
        }

    def __eq__(self, other):
        return (isinstance(other, MatrixGraph) and
                set(self.vertices) == set(other.vertices) and
                self._edgeDescriptions() == {
                    (edge.vertex1.getLabel(), edge.vertex2.getLabel(), edge.getWeight())
                    for edge in other.edges()
                })

    def clone(self):
        result = LinkedDirectedGraph(self.vertices)
        for edge in self.edges():
            result.addEdge(edge.vertex1.getLabel(), edge.vertex2.getLabel(), edge.getWeight())
        return result

    def __add__(self, other):
        overlap = set(self.vertices).intersection(other.vertices)
        if overlap:
            raise ValueError(f"Os componentes têm rótulos repetidos: {sorted(overlap)}")
        result = self.clone()
        for label in other.vertices:
            result.addVertex(label)
        for edge in other.edges():
            result.addEdge(edge.vertex1.getLabel(), edge.vertex2.getLabel(), edge.getWeight())
        return result


if __name__ == "__main__":
    first = LinkedDirectedGraph("ABC")
    first.addEdge("A", "B", 2)
    first.addEdge("B", "C", 3)
    copy = first.clone()
    second = LinkedDirectedGraph("DE")
    second.addEdge("D", "E", 1)
    print("A" in first, first == copy)
    print(first + second)
