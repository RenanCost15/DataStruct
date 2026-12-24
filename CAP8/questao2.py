"""Capítulo 8 — Projeto 2: fila circular baseada em array dinâmico."""


class ArrayQueue:
    DEFAULT_CAPACITY = 10

    def __init__(self, sourceCollection=None):
        self.items = [None] * self.DEFAULT_CAPACITY
        self.front = 0
        self.rear = -1
        self.size = 0
        if sourceCollection:
            for item in sourceCollection:
                self.add(item)

    def __len__(self):
        return self.size

    def isEmpty(self):
        return len(self) == 0

    def __iter__(self):
        for offset in range(len(self)):
            yield self.items[(self.front + offset) % len(self.items)]

    def __str__(self):
        return "[" + ", ".join(map(str, self)) + "]"

    def _resize(self, capacity):
        values = list(self)
        self.items = [None] * capacity
        for index, item in enumerate(values):
            self.items[index] = item
        self.front = 0
        self.rear = len(self) - 1

    def clear(self):
        self.items = [None] * self.DEFAULT_CAPACITY
        self.front = 0
        self.rear = -1
        self.size = 0

    def peek(self):
        if self.isEmpty():
            raise KeyError("A fila está vazia.")
        return self.items[self.front]

    def add(self, item):
        if len(self) == len(self.items):
            self._resize(len(self.items) * 2)
        self.rear = (self.rear + 1) % len(self.items)
        self.items[self.rear] = item
        self.size += 1

    def pop(self):
        if self.isEmpty():
            raise KeyError("A fila está vazia.")
        item = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % len(self.items)
        self.size -= 1
        if self.isEmpty():
            self.front, self.rear = 0, -1
        elif (len(self) <= len(self.items) // 4
              and len(self.items) >= self.DEFAULT_CAPACITY * 2):
            self._resize(max(self.DEFAULT_CAPACITY, len(self.items) // 2))
        return item


if __name__ == "__main__":
    queue = ArrayQueue(range(25))
    for _ in range(20):
        queue.pop()
    queue.add(25)
    print(queue, "capacidade:", len(queue.items))
    try:
        empty = ArrayQueue()
        empty.pop()
    except KeyError as error:
        print("Exceção esperada:", error)
