"""Capítulo 7 — Projeto 8: conversão infixa e avaliação integradas."""

from questao4 import evaluate as evaluatePostfix
from questao6 import Scanner
from questao7 import CheckedIFToPFConverter


def evaluateInfix(expression):
    converter = CheckedIFToPFConverter(Scanner(expression))
    try:
        postfix = " ".join(map(str, converter.convert()))
    except ValueError as error:
        raise ValueError(converter.conversionStatus()) from error
    return postfix, evaluatePostfix(postfix)


if __name__ == "__main__":
    for expression in ("2 + 3 * 4", "2 ^ 2 ^ 3", "8 / (3 - 3)"):
        try:
            postfix, value = evaluateInfix(expression)
            print(expression, "->", postfix, "=", value)
        except Exception as error:
            print(expression, "-> erro:", error)
