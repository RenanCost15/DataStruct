"""Capítulo 6 — generalização de __add__ com type(self), p. 158–159 (PDF p. 176–177).
O primeiro trecho mostra o problema de fixar ArrayBag; o segundo é a solução fornecida pelo livro.
"""
def add_inadequado(self, other):
    # result = ArrayBag(self)  # acopla a classe abstrata a uma subclasse concreta.
    pass

def __add__(self, other):
    result = type(self)(self)
    for item in other:
        result.add(item)
    return result
