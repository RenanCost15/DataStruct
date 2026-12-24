"""Exercício 3.3 — Notações da árvore com raiz +, subárvore 3 * 5 e folha 4."""

INFIXA = "((3 * 5) + 4)"
PREFIXA = "+ * 3 5 4"
POSFIXA = "3 5 * 4 +"

if __name__ == "__main__":
    print("Infixa:", INFIXA)
    print("Prefixa:", PREFIXA)
    print("Pós-fixa:", POSFIXA)
