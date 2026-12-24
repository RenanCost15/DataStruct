"""Capítulo 7 — Projeto 9: solução de labirinto por retrocesso com pilha.

Formato do arquivo: uma grade de caracteres; ``#`` é parede, ``S`` é a origem,
``G`` é a meta e qualquer outro caractere é uma célula transitável.
"""

import sys


class Grid:
    def __init__(self, rows):
        if not rows or len({len(row) for row in rows}) != 1:
            raise ValueError("o labirinto deve ser uma grade retangular")
        self.rows = [list(row) for row in rows]

    @classmethod
    def fromFile(cls, filename):
        with open(filename, encoding="utf-8") as source:
            rows = [line.rstrip("\n") for line in source if line.rstrip("\n")]
        return cls(rows)

    def __str__(self):
        return "\n".join("".join(row) for row in self.rows)

    def positions(self):
        for row in range(len(self.rows)):
            for column in range(len(self.rows[0])):
                yield row, column

    def find(self, marker):
        for position in self.positions():
            if self.rows[position[0]][position[1]] == marker:
                return position
        raise ValueError(f"marcador {marker!r} não encontrado")

    def solve(self):
        start = self.find("S")
        goal = self.find("G")
        stack = [(start, [start])]
        visited = set()
        while stack:
            position, path = stack.pop()
            if position in visited:
                continue
            visited.add(position)
            if position == goal:
                for row, column in path[1:-1]:
                    self.rows[row][column] = "."
                return True, len(visited)
            row, column = position
            for nextPosition in ((row - 1, column), (row + 1, column),
                                 (row, column - 1), (row, column + 1)):
                r, c = nextPosition
                if (0 <= r < len(self.rows) and 0 <= c < len(self.rows[0])
                        and self.rows[r][c] != "#" and nextPosition not in visited):
                    stack.append((nextPosition, path + [nextPosition]))
        return False, len(visited)


def main(filename):
    maze = Grid.fromFile(filename)
    print("Labirinto original:\n" + str(maze))
    solved, visited = maze.solve()
    print("\nSolução encontrada:" if solved else "\nSem solução.")
    print(maze)
    return visited


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python questao9.py <arquivo_do_labirinto>")
    else:
        main(sys.argv[1])
