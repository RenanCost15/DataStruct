"""Capítulo 7 — Exercícios, bloco 1, item 1.

Tabela de estados da pilha (os itens são mostrados do fundo para o topo):

Operação       Estado após a operação  Retorno    Comentário
criar s        []                      -          pilha vazia
push(a)        [a]                     -          a está no topo
push(b)        [a, b]                  -          b está no topo
push(c)        [a, b, c]               -          c está no topo
pop()          [a, b]                  c          remove o topo
pop()          [a]                     b          remove o topo
peek()         [a]                     a          consulta sem remover
push(x)        [a, x]                  -          x está no topo
pop()          [a]                     x          remove o topo
pop()          []                      a          pilha vazia
pop()          []                      KeyError   pré-condição violada
"""

if __name__ == "__main__":
    print(__doc__)
