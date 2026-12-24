"""Capítulo 12 — Projeto 8: construção e exibição da matriz de distâncias."""

from questao7 import LinkedDirectedGraph as LabeledGraph


class LinkedDirectedGraph(LabeledGraph):
    INFINITY = "-"

    def makeDistanceMatrix(self):
        table = self.makeLabelTable()
        size = len(table)
        matrix = [[self.INFINITY for _ in range(size)] for _ in range(size)]
        for index in range(size):
            matrix[index][index] = 0
        for edge in self.edges():
            row = table[edge.vertex1.getLabel()]
            column = table[edge.vertex2.getLabel()]
            matrix[row][column] = 1 if edge.getWeight() is None else edge.getWeight()
        return matrix


def formatDistanceMatrix(matrix, labelTable):
    labels = [None] * len(labelTable)
    for label, index in labelTable.items():
        labels[index] = label
    width = max(5, max(map(lambda value: len(str(value)), labels), default=1) + 2)
    lines = ["".ljust(width) + "".join(str(label).rjust(width) for label in labels)]
    for label, row in zip(labels, matrix):
        lines.append(str(label).ljust(width) + "".join(str(value).rjust(width) for value in row))
    return "\n".join(lines)


if __name__ == "__main__":
    graph = LinkedDirectedGraph("ABCD")
    graph.addEdge("A", "B", 2)
    graph.addEdge("A", "D", 7)
    graph.addEdge("B", "C", 3)
    print(formatDistanceMatrix(graph.makeDistanceMatrix(), graph.makeLabelTable()))
