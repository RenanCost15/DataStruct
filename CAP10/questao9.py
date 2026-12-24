"""Capítulo 10 — Projeto 9.

Analisador sintático descendente recursivo com exponenciação associativa à
direita e precedência superior à multiplicação e à divisão.
"""

import re
from questao7 import ExpressionTree, LeafNode
from questao8 import PowerInteriorNode


class Parser:
    def __init__(self, text):
        compact = re.sub(r"\s+", "", text)
        self.tokens = re.findall(r"\d+(?:\.\d+)?|[()+\-*/^]", text)
        if "".join(self.tokens) != compact:
            raise SyntaxError("Símbolo inválido na expressão")
        self.position = 0

    def current(self):
        return self.tokens[self.position] if self.position < len(self.tokens) else None

    def accept(self, token):
        if self.current() == token:
            self.position += 1
            return True
        return False

    def parse(self):
        if not self.tokens:
            raise SyntaxError("A expressão está vazia")
        root = self.expression()
        if self.current() is not None:
            raise SyntaxError(f"Token inesperado: {self.current()}")
        return ExpressionTree(root)

    def expression(self):
        left = self.term()
        while self.current() in ("+", "-"):
            operator = self.current()
            self.position += 1
            left = PowerInteriorNode(operator, left, self.term())
        return left

    def term(self):
        left = self.factor()
        while self.current() in ("*", "/"):
            operator = self.current()
            self.position += 1
            left = PowerInteriorNode(operator, left, self.factor())
        return left

    def factor(self):
        left = self.primary()
        if self.accept("^"):
            return PowerInteriorNode("^", left, self.factor())
        return left

    def primary(self):
        token = self.current()
        if token is None:
            raise SyntaxError("Operando esperado")
        if self.accept("("):
            node = self.expression()
            if not self.accept(")"):
                raise SyntaxError("Parêntese direito esperado")
            return node
        if re.fullmatch(r"\d+(?:\.\d+)?", token):
            self.position += 1
            value = float(token) if "." in token else int(token)
            return LeafNode(value)
        raise SyntaxError(f"Operando esperado; encontrado {token!r}")


def parse(text):
    return Parser(text).parse()


if __name__ == "__main__":
    for expression in ("2 ^ 3 ^ 2", "3 + 5 * 6", "(3 + 5) * 6"):
        tree = parse(expression)
        print(expression, "=", tree.value(), "|", tree.postfix())
