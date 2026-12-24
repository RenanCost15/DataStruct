"""Capítulo 7 — Projeto 4: operador de exponenciação no avaliador."""

from questao3 import Scanner, Token, PFEvaluatorModel


Token.POWER = 7
Token.OPERATORS["^"] = Token.POWER


class PowerScanner(Scanner):
    def __init__(self, expression):
        import re
        parts = re.findall(r"\d+(?:\.\d+)?|[+\-*/^]|\S", expression)
        self.tokens = [Token(part) for part in parts]
        self.index = 0


class PowerEvaluatorModel(PFEvaluatorModel):
    def evaluate(self, scanner):
        self.stack.clear()
        self.processed.clear()
        while scanner.hasNext():
            token = scanner.next()
            self.processed.append(str(token))
            if token.type in (Token.INT, Token.FLOAT):
                self.stack.append(token.value)
            elif token.isOperator():
                if len(self.stack) < 2:
                    raise ValueError("Poucos operandos na pilha")
                right = self.stack.pop()
                left = self.stack.pop()
                operations = {
                    Token.PLUS: lambda: left + right,
                    Token.MINUS: lambda: left - right,
                    Token.MUL: lambda: left * right,
                    Token.DIV: lambda: left / right,
                    Token.POWER: lambda: left ** right,
                }
                self.stack.append(operations[token.type]())
            else:
                raise ValueError("Tipo de token desconhecido")
        if len(self.stack) != 1:
            raise ValueError("Operandos demais na pilha")
        return self.stack.pop()


def evaluate(expression):
    return PowerEvaluatorModel().evaluate(PowerScanner(expression))


if __name__ == "__main__":
    print("2 2 3 ^ ^ =", evaluate("2 2 3 ^ ^"))
