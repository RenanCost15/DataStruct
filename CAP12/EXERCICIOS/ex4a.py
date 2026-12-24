"""Exercício 4.1 — Reconstrução de um caminho a partir da grade de Dijkstra."""


def buildPath(results, sourceVertex, targetVertex, infinity="-"):
    """Cada linha de results contém [vértice, distância, pai]."""
    rows = {row[0]: row for row in results}
    if targetVertex not in rows or rows[targetVertex][1] == infinity:
        return []
    path = []
    current = targetVertex
    while current is not None:
        path.append(current)
        if current == sourceVertex:
            path.reverse()
            return path
        current = rows[current][2]
    return []


if __name__ == "__main__":
    grid = [["A", 0, None], ["B", 2, "A"], ["C", 5, "B"]]
    print(buildPath(grid, "A", "C"))
