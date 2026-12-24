"""Capítulo 8 — Projeto 6: escolha por tamanho e proximidade da fila."""

from questao4 import MarketModel


class NearbyShortestLineMarketModel(MarketModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if len(self.cashiers) < 4:
            raise ValueError("esta simulação exige pelo menos quatro caixas")

    def chooseCashier(self):
        arrivalIndex = self.rng.randrange(len(self.cashiers))
        left = max(0, arrivalIndex - 2)
        right = min(len(self.cashiers), arrivalIndex + 3)
        candidates = list(range(left, right))
        bestIndex = min(
            candidates,
            key=lambda index: (self.cashiers[index].waitingCount(),
                               abs(index - arrivalIndex)),
        )
        return self.cashiers[bestIndex]


if __name__ == "__main__":
    model = NearbyShortestLineMarketModel(60, 3, 0.25, 6, seed=7)
    for number, report in enumerate(model.runSimulation(), 1):
        print(f"Caixa {number}:", report)
