"""Capítulo 7 — Exercícios, bloco 4, item 2."""


def peek(stack):
    if len(stack) == 0:
        raise KeyError("A pilha está vazia.")
    return stack[-1]


def pop(stack):
    if len(stack) == 0:
        raise KeyError("A pilha está vazia.")
    return stack.pop()


if __name__ == "__main__":
    data = [1, 2]
    print(peek(data), pop(data), data)
