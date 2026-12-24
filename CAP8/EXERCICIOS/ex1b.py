"""Capítulo 8 — Exercícios, bloco 1, item 2."""


class LinkedQueue:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def __iter__(self):
        return iter(self.items)


def stackToQueue(stack):
    """Preserva stack e deixa seu topo na frente da fila retornada."""
    queue = LinkedQueue()
    removed = []
    while not stack.isEmpty():
        item = stack.pop()
        queue.add(item)
        removed.append(item)
    for item in reversed(removed):
        stack.push(item)
    return queue


if __name__ == "__main__":
    class Stack:
        def __init__(self, values): self.values = list(values)
        def isEmpty(self): return not self.values
        def push(self, item): self.values.append(item)
        def pop(self): return self.values.pop()

    source = Stack([1, 2, 3])
    result = stackToQueue(source)
    print("Fila:", list(result), "pilha preservada:", source.values)
