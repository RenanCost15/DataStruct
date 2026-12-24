"""Capítulo 12 — Projeto 1.

Implementação por lista de adjacência de um grafo direcionado, com as
pré-condições necessárias explicitadas e aplicadas.
"""


class LinkedEdge:
    def __init__(self, fromVertex, toVertex, weight=None):
        self.vertex1 = fromVertex
        self.vertex2 = toVertex
        self.weight = weight
        self.mark = False

    def clearMark(self):
        self.mark = False

    def setMark(self):
        self.mark = True

    def isMarked(self):
        return self.mark

    def getWeight(self):
        return self.weight

    def setWeight(self, weight):
        self.weight = weight

    def getOtherVertex(self, vertex):
        if vertex is self.vertex1:
            return self.vertex2
        if vertex is self.vertex2:
            return self.vertex1
        raise ValueError("O vértice não pertence à aresta")

    def getToVertex(self):
        return self.vertex2

    def __str__(self):
        return f"{self.vertex1.getLabel()}>{self.vertex2.getLabel()}:{self.weight}"

    def __eq__(self, other):
        return (isinstance(other, LinkedEdge) and
                self.vertex1 == other.vertex1 and
                self.vertex2 == other.vertex2 and
                self.weight == other.weight)

    def __hash__(self):
        return hash((self.vertex1, self.vertex2, self.weight))


class LinkedVertex:
    def __init__(self, label):
        self.label = label
        self.edgeList = []
        self.mark = False

    def clearMark(self):
        self.mark = False

    def setMark(self):
        self.mark = True

    def isMarked(self):
        return self.mark

    def getLabel(self):
        return self.label

    def setLabel(self, label, graph):
        if label != self.label and graph.containsVertex(label):
            raise ValueError(f"O rótulo {label!r} já existe")
        graph.vertices.pop(self.label)
        graph.vertices[label] = self
        self.label = label

    def addEdgeTo(self, toVertex, weight=None):
        if self.getEdgeTo(toVertex) is not None:
            raise ValueError("A aresta já existe")
        self.edgeList.append(LinkedEdge(self, toVertex, weight))

    def getEdgeTo(self, toVertex):
        for edge in self.edgeList:
            if edge.getToVertex() == toVertex:
                return edge
        return None

    def removeEdgeTo(self, toVertex):
        edge = self.getEdgeTo(toVertex)
        if edge is None:
            return False
        self.edgeList.remove(edge)
        return True

    def incidentEdges(self):
        return iter(self.edgeList)

    def neighboringVertices(self):
        return (edge.getToVertex() for edge in self.edgeList)

    def __str__(self):
        return str(self.label)

    def __eq__(self, other):
        return isinstance(other, LinkedVertex) and self.label == other.label

    def __hash__(self):
        return hash(self.label)


class LinkedDirectedGraph:
    def __init__(self, sourceCollection=None):
        self.edgeCount = 0
        self.vertices = {}
        if sourceCollection is not None:
            for label in sourceCollection:
                self.addVertex(label)

    def __len__(self):
        return len(self.vertices)

    def __iter__(self):
        return self.getVertices()

    def isEmpty(self):
        return len(self) == 0

    def clear(self):
        self.vertices.clear()
        self.edgeCount = 0

    def clearEdgeMarks(self):
        for edge in self.edges():
            edge.clearMark()

    def clearVertexMarks(self):
        for vertex in self.getVertices():
            vertex.clearMark()

    def sizeEdges(self):
        return self.edgeCount

    def sizeVertices(self):
        return len(self)

    def __str__(self):
        vertices = " ".join(str(vertex) for vertex in self.getVertices())
        edges = " ".join(str(edge) for edge in self.edges())
        return f"Vértices: {vertices}\nArestas: {edges}"

    def containsVertex(self, label):
        return label in self.vertices

    def add(self, label):
        self.addVertex(label)

    def addVertex(self, label):
        if self.containsVertex(label):
            raise ValueError(f"O vértice {label!r} já existe")
        self.vertices[label] = LinkedVertex(label)

    def getVertex(self, label):
        return self.vertices.get(label)

    def removeVertex(self, label):
        removed = self.vertices.get(label)
        if removed is None:
            return False
        for vertex in list(self.getVertices()):
            if vertex is not removed and vertex.removeEdgeTo(removed):
                self.edgeCount -= 1
        self.edgeCount -= len(removed.edgeList)
        del self.vertices[label]
        return True

    def _requireVertices(self, fromLabel, toLabel=None):
        labels = (fromLabel,) if toLabel is None else (fromLabel, toLabel)
        missing = [label for label in labels if label not in self.vertices]
        if missing:
            raise KeyError(f"Vértice(s) inexistente(s): {missing}")

    def containsEdge(self, fromLabel, toLabel):
        if not self.containsVertex(fromLabel) or not self.containsVertex(toLabel):
            return False
        return self.getEdge(fromLabel, toLabel) is not None

    def addEdge(self, fromLabel, toLabel, weight=None):
        self._requireVertices(fromLabel, toLabel)
        if self.containsEdge(fromLabel, toLabel):
            raise ValueError("A aresta já existe")
        self.vertices[fromLabel].addEdgeTo(self.vertices[toLabel], weight)
        self.edgeCount += 1

    def getEdge(self, fromLabel, toLabel):
        self._requireVertices(fromLabel, toLabel)
        return self.vertices[fromLabel].getEdgeTo(self.vertices[toLabel])

    def removeEdge(self, fromLabel, toLabel):
        self._requireVertices(fromLabel, toLabel)
        removed = self.vertices[fromLabel].removeEdgeTo(self.vertices[toLabel])
        if removed:
            self.edgeCount -= 1
        return removed

    def edges(self):
        for vertex in self.getVertices():
            yield from vertex.incidentEdges()

    def getVertices(self):
        return iter(self.vertices.values())

    def incidentEdges(self, label):
        self._requireVertices(label)
        return self.vertices[label].incidentEdges()

    def neighboringVertices(self, label):
        self._requireVertices(label)
        return self.vertices[label].neighboringVertices()


if __name__ == "__main__":
    graph = LinkedDirectedGraph("ABCD")
    graph.addEdge("A", "B", 2)
    graph.addEdge("A", "C", 4)
    graph.addEdge("C", "D", 1)
    print(graph)
    graph.removeVertex("C")
    print(graph)
