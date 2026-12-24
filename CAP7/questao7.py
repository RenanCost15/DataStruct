"""Capítulo 7 — Projeto 7: validação sintática durante a conversão."""

from questao6 import Scanner, PowerIFToPFConverter


class CheckedIFToPFConverter(PowerIFToPFConverter):
    def __init__(self, scanner):
        super().__init__(scanner)
        self.processed = []
        self.error = ""

    def conversionStatus(self):
        return (self.error + "\nParte da expressão percorrida: "
                + " ".join(self.processed))

    def convert(self):
        output = []
        operators = []
        expectOperand = True
        for token in self.scanner:
            self.processed.append(str(token))
            try:
                if token.value == "(":
                    if not expectOperand:
                        raise ValueError("Operador ausente antes de '('")
                    operators.append(token)
                elif token.value == ")":
                    if expectOperand:
                        raise ValueError("Operando ausente antes de ')'")
                    while operators and operators[-1].value != "(":
                        output.append(operators.pop())
                    if not operators:
                        raise ValueError("Parêntese direito sem par")
                    operators.pop()
                    expectOperand = False
                elif token.isOperator():
                    if expectOperand:
                        raise ValueError("Operando ausente antes do operador")
                    while operators and operators[-1].isOperator():
                        top = operators[-1]
                        higher = top.getPrecedence() > token.getPrecedence()
                        equalAndLeft = (top.getPrecedence() == token.getPrecedence()
                                        and token.value != "^")
                        if not (higher or equalAndLeft):
                            break
                        output.append(operators.pop())
                    operators.append(token)
                    expectOperand = True
                else:
                    if not expectOperand:
                        raise ValueError("Operador ausente entre operandos")
                    try:
                        float(token.value)
                    except ValueError as error:
                        raise ValueError("Token desconhecido") from error
                    output.append(token)
                    expectOperand = False
            except ValueError as error:
                self.error = str(error)
                raise
        if expectOperand and self.processed:
            self.error = "A expressão termina sem operando"
            raise ValueError(self.error)
        if any(token.value == "(" for token in operators):
            self.error = "Parêntese esquerdo sem par"
            raise ValueError(self.error)
        while operators:
            output.append(operators.pop())
        return output


def convert(expression):
    converter = CheckedIFToPFConverter(Scanner(expression))
    try:
        return " ".join(map(str, converter.convert()))
    except ValueError:
        return converter.conversionStatus()


if __name__ == "__main__":
    for expression in ("2 ^ 2 ^ 3", "2 + * 3", "(2 + 3"):
        print(expression, "->", convert(expression))
