"""Capítulo 8 — Projeto 8: escalonador de pronto-socorro."""

from dataclasses import dataclass, field
import heapq
import itertools


@dataclass(order=True)
class Patient:
    priority: int
    order: int
    name: str = field(compare=False)
    condition: str = field(compare=False, default="")


class EmergencyScheduler:
    PRIORITIES = {"crítico": 1, "grave": 2, "moderado": 3, "leve": 4}

    def __init__(self):
        self._patients = []
        self._counter = itertools.count()

    def admit(self, name, condition, priority):
        if isinstance(priority, str):
            try:
                priority = self.PRIORITIES[priority.lower()]
            except KeyError as error:
                raise ValueError("prioridade desconhecida") from error
        heapq.heappush(self._patients,
                       Patient(priority, next(self._counter), name, condition))

    def peek(self):
        if not self._patients:
            raise KeyError("Não há pacientes aguardando.")
        return self._patients[0]

    def treatNext(self):
        if not self._patients:
            raise KeyError("Não há pacientes aguardando.")
        return heapq.heappop(self._patients)

    def __len__(self):
        return len(self._patients)


if __name__ == "__main__":
    scheduler = EmergencyScheduler()
    scheduler.admit("Ana", "dor leve", "leve")
    scheduler.admit("Bruno", "trauma", "crítico")
    scheduler.admit("Carla", "febre", "moderado")
    while scheduler:
        patient = scheduler.treatNext()
        print(patient.name, patient.condition, patient.priority)
