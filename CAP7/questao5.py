"""Capítulo 7 — Projeto 5: conversor de expressão infixa para pós-fixa."""

import re


class Token:
    OPERATORS = {"+", "-", "*", "/"}

    def __init__(self, value):
        self.value = value

    def isOperator(self):
        return self.value in self.OPERATORS

    def getPrecedence(self):
        if self.value in ("+", "-"):
            return 1
        if self.value in ("*", "/"):
            return 2
        return 0

    def __str__(self):
        return self.value


class Scanner:
    def __init__(self, expression):
        self.tokens = [Token(part) for part in
                       re.findall(r"\d+(?:\.\d+)?|[()+\-*/]|\S", expression)]

    def __iter__(self):
        return iter(self.tokens)


class IFToPFConverter:
    def __init__(self, scanner):
        self.scanner = scanner

    def convert(self):
        output = []
        operators = []
        for token in self.scanner:
            if token.value == "(":
                operators.append(token)
            elif token.value == ")":
                while operators and operators[-1].value != "(":
                    output.append(operators.pop())
                operators.pop()
            elif token.isOperator():
                while (operators and operators[-1].isOperator()
                       and operators[-1].getPrecedence() >= token.getPrecedence()):
                    output.append(operators.pop())
                operators.append(token)
            else:
                output.append(token)
        while operators:
            output.append(operators.pop())
        return output


def convert(expression):
    tokens = IFToPFConverter(Scanner(expression)).convert()
    return " ".join(map(str, tokens))


if __name__ == "__main__":
    for expression in ("33 - 15 * 6", "11 * (6 + 2)"):
        print(expression, "->", convert(expression))
