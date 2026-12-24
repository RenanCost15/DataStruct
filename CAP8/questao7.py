"""Capítulo 8 — Projeto 7: tempos de atendimento variáveis."""

from questao4 import Customer
from questao6 import NearbyShortestLineMarketModel


class VariableServiceCustomer(Customer):
    @classmethod
    def generate(cls, probability, clock, averageServiceTime, rng):
        if rng.random() <= probability:
            service = rng.randint(1, averageServiceTime * 2 + 1)
            return cls(clock, service)
        return None


class VariableServiceMarketModel(NearbyShortestLineMarketModel):
    customerType = VariableServiceCustomer


if __name__ == "__main__":
    model = VariableServiceMarketModel(60, 3, 0.25, 6, seed=7)
    for number, report in enumerate(model.runSimulation(), 1):
        print(f"Caixa {number}:", report)
