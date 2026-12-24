"""Capítulo 8 — Exercícios, bloco 1, item 1.

Operação       Estado após a operação  Retorno
criar q        []                      -
add(a)         [a]                     -
add(b)         [a, b]                  -
add(c)         [a, b, c]               -
pop()          [b, c]                  a
pop()          [c]                     b
peek()         [c]                     c
add(x)         [c, x]                  -
pop()          [x]                     c
pop()          []                      x
pop()          []                      KeyError
"""

if __name__ == "__main__":
    print(__doc__)
