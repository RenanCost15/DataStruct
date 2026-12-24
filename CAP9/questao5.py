"""Capítulo 9 — Projeto 5.

Editor de linhas que amplia o visualizador do Projeto 4.
"""

from questao4 import TextFileViewer


class TextFileEditor(TextFileViewer):
    """Permite excluir, substituir e inserir linhas, além de salvar o arquivo."""

    def delete(self):
        if self.cursor == -1:
            raise ValueError("Nenhuma linha está selecionada")
        removed = self.lines.pop(self.cursor)
        if not len(self.lines):
            self.cursor = -1
        elif self.cursor == len(self.lines):
            self.cursor -= 1
        return removed

    def replace(self, text):
        if self.cursor == -1:
            raise ValueError("Nenhuma linha está selecionada")
        self.lines[self.cursor] = text

    def insert(self, text):
        position = 0 if self.cursor == -1 else self.cursor
        self.lines.insert(position, text)
        self.cursor = position

    def save(self, filename=None):
        target = filename or self.filename
        if target is None:
            raise ValueError("Informe um nome de arquivo")
        with open(target, "w", encoding="utf-8", newline="\n") as output:
            for line in self.lines:
                output.write(line + "\n")
        self.filename = target


def main():
    editor = TextFileEditor()
    menu = (
        "\nA - abrir | P - primeira | U - última | N - próxima | V - anterior\n"
        "E - excluir | R - substituir | I - inserir | G - gravar | S - sair"
    )
    while True:
        print(menu)
        command = input("Opção: ").strip().upper()
        try:
            if command == "A":
                editor.load(input("Nome do arquivo: ").strip())
            elif command == "P":
                editor.first()
            elif command == "U":
                editor.last()
            elif command == "N":
                editor.next()
            elif command == "V":
                editor.previous()
            elif command == "E":
                editor.delete()
            elif command == "R":
                editor.replace(input("Nova linha: "))
            elif command == "I":
                editor.insert(input("Linha a inserir: "))
            elif command == "G":
                target = input("Arquivo de saída (Enter mantém o atual): ").strip()
                editor.save(target or None)
            elif command == "S":
                break
            else:
                print("Opção inválida.")
                continue
            editor.displayCurrent()
        except (OSError, ValueError, IndexError) as error:
            print(error)


if __name__ == "__main__":
    main()
