"""Capítulo 9 — Projeto 4.

Visualizador de linhas de um arquivo com navegação posicional.
"""

from questao3 import ArrayList


class TextFileViewer:
    """Carrega as linhas de um arquivo e mantém a linha selecionada."""

    def __init__(self):
        self.lines = ArrayList()
        self.filename = None
        self.cursor = -1

    def load(self, filename):
        with open(filename, "r", encoding="utf-8") as source:
            self.lines = ArrayList(line.rstrip("\n") for line in source)
        self.filename = filename
        self.cursor = 0 if len(self.lines) else -1
        return self.current()

    def current(self):
        if self.cursor == -1:
            return None
        return self.lines[self.cursor]

    def first(self):
        if not len(self.lines):
            raise ValueError("O arquivo não contém linhas")
        self.cursor = 0
        return self.current()

    def last(self):
        if not len(self.lines):
            raise ValueError("O arquivo não contém linhas")
        self.cursor = len(self.lines) - 1
        return self.current()

    def next(self):
        if self.cursor == -1 or self.cursor + 1 >= len(self.lines):
            raise ValueError("Não há próxima linha")
        self.cursor += 1
        return self.current()

    def previous(self):
        if self.cursor <= 0:
            raise ValueError("Não há linha anterior")
        self.cursor -= 1
        return self.current()

    def displayCurrent(self):
        line = self.current()
        if line is None:
            print("Nenhuma linha selecionada.")
        else:
            print(f"{self.cursor + 1}: {line}")


def main():
    viewer = TextFileViewer()
    menu = (
        "\nA - abrir arquivo | P - primeira | U - última | "
        "N - próxima | V - anterior | S - sair"
    )
    while True:
        print(menu)
        command = input("Opção: ").strip().upper()
        try:
            if command == "A":
                viewer.load(input("Nome do arquivo: ").strip())
            elif command == "P":
                viewer.first()
            elif command == "U":
                viewer.last()
            elif command == "N":
                viewer.next()
            elif command == "V":
                viewer.previous()
            elif command == "S":
                break
            else:
                print("Opção inválida.")
                continue
            viewer.displayCurrent()
        except (OSError, ValueError) as error:
            print(error)


if __name__ == "__main__":
    main()
