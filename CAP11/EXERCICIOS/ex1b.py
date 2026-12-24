"""Exercício 1.2 — Sequência de conjuntos produzida pelas operações fornecidas."""

s = {3}
SEQUENCIA = []
for operation in (lambda: s.add(4), lambda: s.add(4),
                  lambda: s.add(5), lambda: s.remove(3)):
    operation()
    SEQUENCIA.append(set(s))

if __name__ == "__main__":
    for state in SEQUENCIA:
        print(state)
