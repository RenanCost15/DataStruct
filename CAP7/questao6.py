"""Capítulo 7 — Projeto 6: potência associativa à direita no conversor."""

from questao5 import Scanner as BasicScanner, Token, IFToPFConverter


Token.OPERATORS.add("^")
_oldPrecedence = Token.getPrecedence


def _getPrecedence(self):
    return 3 if self.value == "^" else _oldPrecedence(self)


Token.getPrecedence = _getPrecedence


class Scanner(BasicScanner):
    def __init__(self, expression):
        import re
        self.tokens = [Token(part) for part in
                       re.findall(r"\d+(?:\.\d+)?|[()+\-*/^]|\S", expression)]


class PowerIFToPFConverter(IFToPFConverter):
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
                while operators and operators[-1].isOperator():
                    top = operators[-1]
                    higher = top.getPrecedence() > token.getPrecedence()
                    equalAndLeft = (top.getPrecedence() == token.getPrecedence()
                                    and token.value != "^")
                    if not (higher or equalAndLeft):
                        break
                    output.append(operators.pop())
                operators.append(token)
            else:
                output.append(token)
        while operators:
            output.append(operators.pop())
        return output


def convert(expression):
    result = PowerIFToPFConverter(Scanner(expression)).convert()
    return " ".join(map(str, result))


if __name__ == "__main__":
    print("2 ^ 2 ^ 3 ->", convert("2 ^ 2 ^ 3"))
