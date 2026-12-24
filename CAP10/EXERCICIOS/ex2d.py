"""Exercício 2.4 — Altura de uma árvore completa com 125 nós."""

from math import floor, log2

NOS = 125
RESPOSTA = floor(log2(NOS))  # 6: níveis 0 a 6.

if __name__ == "__main__":
    print(RESPOSTA)
