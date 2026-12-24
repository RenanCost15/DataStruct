"""Capítulo 9 — Projeto 6.

Reformatação de um arquivo de texto por quebra automática de linha.
"""


def buildLines(words, width):
    """Distribui as palavras em uma lista de sublistas de largura limitada."""
    if width <= 0:
        raise ValueError("A largura deve ser maior que zero")

    lines = []
    currentLine = []
    currentLength = 0

    for word in words:
        # Divide apenas palavras que, sozinhas, ultrapassariam a largura.
        pieces = [word[i:i + width] for i in range(0, len(word), width)] or [""]
        for piece in pieces:
            proposedLength = currentLength + (1 if currentLine else 0) + len(piece)
            if currentLine and proposedLength > width:
                lines.append(currentLine)
                currentLine = []
                currentLength = 0
            currentLine.append(piece)
            currentLength += (1 if currentLength else 0) + len(piece)

    if currentLine:
        lines.append(currentLine)
    return lines


def reformatText(inputFilename, outputFilename, width):
    """Lê as palavras do primeiro arquivo e grava o texto reformatado."""
    with open(inputFilename, "r", encoding="utf-8") as source:
        words = source.read().split()
    lines = buildLines(words, width)
    with open(outputFilename, "w", encoding="utf-8", newline="\n") as target:
        for line in lines:
            target.write(" ".join(line) + "\n")
    return lines


def main():
    inputFilename = input("Arquivo de entrada: ").strip()
    outputFilename = input("Arquivo de saída: ").strip()
    width = int(input("Largura da linha: "))
    reformatText(inputFilename, outputFilename, width)


if __name__ == "__main__":
    main()
