"""Exercício 5.1 — Parentes do nó armazenado na posição 12."""

POSITION = 12
PAI = (POSITION - 1) // 2
FILHO_ESQUERDO = POSITION * 2 + 1
FILHO_DIREITO = POSITION * 2 + 2

if __name__ == "__main__":
    print("Pai:", PAI, "Esquerdo:", FILHO_ESQUERDO, "Direito:", FILHO_DIREITO)
