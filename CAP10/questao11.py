"""Capítulo 10 — Projeto 11.

Fila de prioridade baseada em heap aplicada ao escalonador de pronto-socorro.
"""

from dataclasses import dataclass, field
from itertools import count
from questao10 import ArrayHeap


@dataclass(order=True)
class PriorityItem:
    priority: int
    sequence: int
    value: object = field(compare=False)


class HeapPriorityQueue:
    def __init__(self):
        self.heap = ArrayHeap()
        self.sequence = count()

    def __len__(self):
        return len(self.heap)

    def isEmpty(self):
        return len(self) == 0

    def add(self, item, priority):
        self.heap.add(PriorityItem(priority, next(self.sequence), item))

    def peek(self):
        return self.heap.peek().value

    def pop(self):
        return self.heap.pop().value


@dataclass
class Patient:
    name: str
    condition: str
    priority: int


class EmergencyScheduler:
    def __init__(self):
        self.queue = HeapPriorityQueue()

    def admit(self, name, condition, priority):
        patient = Patient(name, condition, priority)
        self.queue.add(patient, priority)

    def treatNext(self):
        if self.queue.isEmpty():
            raise KeyError("Não há pacientes aguardando")
        return self.queue.pop()


if __name__ == "__main__":
    scheduler = EmergencyScheduler()
    scheduler.admit("Ana", "dor leve", 3)
    scheduler.admit("Bruno", "trauma", 1)
    scheduler.admit("Carla", "febre", 2)
    scheduler.admit("Daniel", "trauma", 1)
    while not scheduler.queue.isEmpty():
        print(scheduler.treatNext())
