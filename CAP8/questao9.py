"""Capítulo 8 — Projeto 9: labirinto com fila e comparação com pilha."""

from collections import deque
import sys


def readMaze(filename):
    with open(filename, encoding="utf-8") as source:
        rows = [list(line.rstrip("\n")) for line in source if line.rstrip("\n")]
    if not rows or len({len(row) for row in rows}) != 1:
        raise ValueError("o labirinto deve ser uma grade retangular")
    return rows


def find(rows, marker):
    for row in range(len(rows)):
        for column in range(len(rows[0])):
            if rows[row][column] == marker:
                return row, column
    raise ValueError(f"marcador {marker!r} ausente")


def search(rows, useQueue):
    start, goal = find(rows, "S"), find(rows, "G")
    frontier = deque([(start, [start])])
    visited = set()
    while frontier:
        position, path = (frontier.popleft() if useQueue else frontier.pop())
        if position in visited:
            continue
        visited.add(position)
        if position == goal:
            return path, len(visited)
        row, column = position
        for candidate in ((row - 1, column), (row + 1, column),
                          (row, column - 1), (row, column + 1)):
            r, c = candidate
            if (0 <= r < len(rows) and 0 <= c < len(rows[0])
                    and rows[r][c] != "#" and candidate not in visited):
                frontier.append((candidate, path + [candidate]))
    return None, len(visited)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python questao9.py <arquivo_do_labirinto>")
    else:
        maze = readMaze(sys.argv[1])
        dfsPath, dfsVisited = search(maze, useQueue=False)
        bfsPath, bfsVisited = search(maze, useQueue=True)
        print("Pilha — células examinadas:", dfsVisited,
              "comprimento do caminho:", len(dfsPath) if dfsPath else None)
        print("Fila — células examinadas:", bfsVisited,
              "comprimento do caminho:", len(bfsPath) if bfsPath else None)
