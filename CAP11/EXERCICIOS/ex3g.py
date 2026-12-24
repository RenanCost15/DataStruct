"""Exercício 3.7 — Fatores de carga solicitados."""

FATORES = {
    "10 itens em 30 células": 10 / 30,
    "30 itens em 30 células": 30 / 30,
    "100 itens em 30 células": 100 / 30,
}

if __name__ == "__main__":
    for situation, factor in FATORES.items():
        print(situation, "=", factor)
