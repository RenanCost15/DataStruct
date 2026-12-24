"""Capítulo 8 — Projeto 1: implementação encadeada completa de fila."""


class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class LinkedQueue:
    def __init__(self, sourceCollection=None):
        self.front = None
        self.rear = None
        self.size = 0
        if sourceCollection:
            for item in sourceCollection:
                self.add(item)

    def __len__(self):
        return self.size

    def isEmpty(self):
        return len(self) == 0

    def __iter__(self):
        probe = self.front
        while probe is not None:
            yield probe.data
            probe = probe.next

    def __str__(self):
        return "[" + ", ".join(map(str, self)) + "]"

    def clear(self):
        self.front = self.rear = None
        self.size = 0

    def peek(self):
        if self.isEmpty():
            raise KeyError("A fila está vazia.")
        return self.front.data

    def add(self, item):
        newNode = Node(item)
        if self.isEmpty():
            self.front = newNode
        else:
            self.rear.next = newNode
        self.rear = newNode
        self.size += 1

    def pop(self):
        if self.isEmpty():
            raise KeyError("A fila está vazia.")
        item = self.front.data
        self.front = self.front.next
        self.size -= 1
        if self.isEmpty():
            self.rear = None
        return item


if __name__ == "__main__":
    queue = LinkedQueue([1, 2, 3])
    print(queue, "frente:", queue.peek())
    print([queue.pop(), queue.pop(), queue.pop()])
    try:
        queue.peek()
    except KeyError as error:
        print("Exceção esperada:", error)
