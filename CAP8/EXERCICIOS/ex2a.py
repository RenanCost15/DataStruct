"""Capítulo 8 — Exercícios, bloco 2, item 1.

Chega 1 cliente a cada 2 minutos: 30 clientes por hora. Cada caixa leva 5
minutos: atende 12 clientes por hora. São necessários ceil(30/12) = 3 caixas.
Com chegadas determinísticas e distribuição adequada entre eles, os clientes
não precisam esperar. Cada caixa recebe um cliente a cada 6 minutos, trabalha
5 e fica ocioso 1 minuto; portanto, fica ocioso 10 minutos por hora.
"""

if __name__ == "__main__":
    print(__doc__)
