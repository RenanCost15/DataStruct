"""Capítulo 8 — Projeto 5: escolher a menor fila de caixa."""

from questao4 import MarketModel


class ShortestLineMarketModel(MarketModel):
    def chooseCashier(self):
        return min(self.cashiers, key=lambda cashier: cashier.waitingCount())


if __name__ == "__main__":
    model = ShortestLineMarketModel(60, 3, 0.25, 4, seed=7)
    for number, report in enumerate(model.runSimulation(), 1):
        print(f"Caixa {number}:", report)
