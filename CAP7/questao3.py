"""Capítulo 7 — Projeto 3: avaliador completo de expressões pós-fixas."""

import re


class Token:
    UNKNOWN = 0
    INT = 1
    FLOAT = 2
    PLUS = 3
    MINUS = 4
    MUL = 5
    DIV = 6

    OPERATORS = {"+": PLUS, "-": MINUS, "*": MUL, "/": DIV}

    def __init__(self, value):
        self.value = value
        if value in self.OPERATORS:
            self.type = self.OPERATORS[value]
        else:
            try:
                number = float(value)
                self.value = int(number) if number.is_integer() else number
                self.type = self.INT if isinstance(self.value, int) else self.FLOAT
            except (TypeError, ValueError):
                self.type = self.UNKNOWN

    def isOperator(self):
        return self.type in self.OPERATORS.values()

    def __str__(self):
        return str(self.value)


class Scanner:
    def __init__(self, expression):
        parts = re.findall(r"\d+(?:\.\d+)?|[+\-*/]|\S", expression)
        self.tokens = [Token(part) for part in parts]
        self.index = 0

    def hasNext(self):
        return self.index < len(self.tokens)

    def next(self):
        if not self.hasNext():
            raise StopIteration
        token = self.tokens[self.index]
        self.index += 1
        return token


class PFEvaluatorModel:
    def __init__(self):
        self.stack = []
        self.processed = []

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
                }
                self.stack.append(operations[token.type]())
            else:
                raise ValueError("Tipo de token desconhecido")
        if len(self.stack) != 1:
            raise ValueError("Operandos demais na pilha")
        return self.stack.pop()

    def evaluationStatus(self):
        return ("Parte da expressão processada: " + " ".join(self.processed)
                + "\nOperandos na pilha: "
                + " ".join(map(str, self.stack)))


class PFEvaluator:
    def __init__(self):
        self.model = PFEvaluatorModel()

    def evaluate(self, expression):
        return self.model.evaluate(Scanner(expression))


if __name__ == "__main__":
    evaluator = PFEvaluator()
    for expression in ("6 2 5 + *", "10 2 300 * + 20 /", "3 + 4"):
        try:
            print(expression, "=", evaluator.evaluate(expression))
        except Exception as error:
            print("Erro:", error)
            print(evaluator.model.evaluationStatus())
