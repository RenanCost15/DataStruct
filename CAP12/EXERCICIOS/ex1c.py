"""Exercício 1.3 — Redes em estrela e ponto a ponto com quatro nós."""

ESTRELA = {"A-B", "A-C", "A-D"}
PONTO_A_PONTO = {"A-B", "A-C", "A-D", "B-C", "B-D", "C-D"}
COMPLEXIDADE = {
    "estrela_adicionar_folha": "O(1)",
    "estrela_remover_folha": "O(1)",
    "estrela_remover_centro": "O(n)",
    "ponto_a_ponto_adicionar_no": "O(n)",
    "ponto_a_ponto_remover_no": "O(n)",
}

if __name__ == "__main__":
    print("Estrela:", sorted(ESTRELA))
    print("Ponto a ponto:", sorted(PONTO_A_PONTO))
    print(COMPLEXIDADE)
