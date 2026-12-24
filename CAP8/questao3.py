"""Capítulo 8 — Projeto 3: operação remove nas duas filas."""

from questao1 import LinkedQueue
from questao2 import ArrayQueue


def removeFromLinkedQueue(queue, item):
    probe = queue.front
    trailer = None
    while probe is not None and probe.data != item:
        trailer, probe = probe, probe.next
    if probe is None:
        raise KeyError(str(item) + " não está na fila")
    if trailer is None:
        queue.front = probe.next
    else:
        trailer.next = probe.next
    if probe is queue.rear:
        queue.rear = trailer
    queue.size -= 1


def removeFromArrayQueue(queue, item):
    values = list(queue)
    try:
        values.remove(item)
    except ValueError as error:
        raise KeyError(str(item) + " não está na fila") from error
    queue.clear()
    for value in values:
        queue.add(value)


LinkedQueue.remove = removeFromLinkedQueue
ArrayQueue.remove = removeFromArrayQueue


if __name__ == "__main__":
    for queueType in (LinkedQueue, ArrayQueue):
        queue = queueType([1, 2, 3, 4])
        queue.remove(3)
        print(queueType.__name__, list(queue))
        try:
            queue.remove(99)
        except KeyError as error:
            print("Exceção esperada:", error)
