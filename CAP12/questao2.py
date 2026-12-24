"""Capítulo 12 — Projeto 2.

Conclusão das classes de modelo e visão do estudo de caso para inserir e
exibir grafos.
"""

from questao1 import LinkedDirectedGraph


class GraphDemoModel:
    def __init__(self):
        self.graph = None
        self.startLabel = None

    @staticmethod
    def _convertWeight(text):
        try:
            return int(text)
        except ValueError:
            try:
                return float(text)
            except ValueError:
                return text

    def createGraph(self, representation, startLabel):
        graph = LinkedDirectedGraph()
        try:
            for token in representation.split():
                if ">" not in token:
                    graph.addVertex(token)
                    continue
                if token.count(">") != 1 or token.count(":") != 1:
                    raise ValueError("Problema com > ou :")
                connection, weightText = token.split(":", 1)
                fromLabel, toLabel = connection.split(">", 1)
                if not fromLabel or not toLabel or not weightText:
                    raise ValueError("Aresta malformada")
                if not graph.containsVertex(fromLabel):
                    graph.addVertex(fromLabel)
                if not graph.containsVertex(toLabel):
                    graph.addVertex(toLabel)
                graph.addEdge(fromLabel, toLabel, self._convertWeight(weightText))
            if graph.getVertex(startLabel) is None:
                raise ValueError("Rótulo inicial não está no grafo")
        except (ValueError, KeyError) as error:
            self.graph = None
            self.startLabel = None
            return str(error)
        self.graph = graph
        self.startLabel = startLabel
        graph.getVertex(startLabel).setMark()
        return "Grafo criado com sucesso"

    def getGraph(self):
        return None if self.graph is None else str(self.graph)

    def run(self, algorithm):
        if self.graph is None:
            return None
        return algorithm(self.graph, self.startLabel)


class GraphDemoView:
    def __init__(self):
        self.model = GraphDemoModel()

    def getCommand(self, high, menu):
        while True:
            print(menu)
            try:
                command = int(input(f"Digite um número [1-{high}]: "))
                if 1 <= command <= high:
                    return command
            except ValueError:
                pass
            print("Comando inválido.")

    def getFromKeyboard(self):
        parts = []
        while True:
            edge = input("Digite uma aresta ou pressione Enter para encerrar: ").strip()
            if not edge:
                break
            parts.append(edge)
        start = input("Digite o rótulo inicial: ").strip()
        print(self.model.createGraph(" ".join(parts), start))

    def getFromFile(self, filename=None):
        filename = filename or input("Nome do arquivo: ").strip()
        with open(filename, "r", encoding="utf-8") as source:
            lines = [line.strip() for line in source if line.strip()]
        if not lines:
            raise ValueError("O arquivo está vazio")
        start = lines[0]
        return self.model.createGraph(" ".join(lines[1:]), start)


if __name__ == "__main__":
    model = GraphDemoModel()
    print(model.createGraph("p>s:0 p>q:0 s>t:0 q>t:0 q>r:0 t>r:0", "p"))
    print(model.getGraph())
