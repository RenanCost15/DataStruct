"""Exercício 1.1 — Grafo direcionado dos pré-requisitos."""

ADJACENCIAS = {
    111: [112, 210],
    112: [312, 313, 209, 211],
    210: [312],
    312: [],
    313: [],
    209: [],
    211: [],
}

if __name__ == "__main__":
    for source, targets in ADJACENCIAS.items():
        for target in targets:
            print(f"{source} -> {target}")
