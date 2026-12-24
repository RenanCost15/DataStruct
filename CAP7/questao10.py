"""Capítulo 7 — Projeto 10: contador de células visitadas no labirinto."""

import sys
from questao9 import Grid


class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1


def solveAndCount(filename):
    maze = Grid.fromFile(filename)
    start = maze.find("S")
    goal = maze.find("G")
    stack = [(start, [start])]
    visited = set()
    counter = Counter()
    while stack:
        position, path = stack.pop()
        if position in visited:
            continue
        visited.add(position)
        counter.increment()
        if position == goal:
            for row, column in path[1:-1]:
                maze.rows[row][column] = "."
            return maze, True, counter.value
        row, column = position
        for candidate in ((row - 1, column), (row + 1, column),
                          (row, column - 1), (row, column + 1)):
            r, c = candidate
            if (0 <= r < len(maze.rows) and 0 <= c < len(maze.rows[0])
                    and maze.rows[r][c] != "#" and candidate not in visited):
                stack.append((candidate, path + [candidate]))
    return maze, False, counter.value


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python questao10.py <arquivo_do_labirinto>")
    else:
        result, solved, count = solveAndCount(sys.argv[1])
        print(result)
        print("Solução:", solved)
        print("Células visitadas:", count)
