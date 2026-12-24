"""Capítulo 7 — Exercícios, bloco 1, item 2."""


def bracketsBalance(expression, openers, closers):
    """Verifica pares correspondentes definidos exclusivamente pelos argumentos."""
    if len(openers) != len(closers):
        raise ValueError("as listas de delimitadores devem ter o mesmo tamanho")
    stack = []
    for symbol in expression:
        if symbol in openers:
            stack.append(symbol)
        elif symbol in closers:
            if not stack:
                return False
            position = closers.index(symbol)
            if stack.pop() != openers[position]:
                return False
    return not stack


if __name__ == "__main__":
    print(bracketsBalance("{a + [b * (c - d)]}", ["(", "[", "{"],
                          [")", "]", "}"]))
    print(bracketsBalance("([)]", ["(", "["], [")", "]"]))
