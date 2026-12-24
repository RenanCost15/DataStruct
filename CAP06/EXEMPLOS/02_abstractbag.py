"""Capítulo 6 — esqueleto de AbstractBag, p. 157 (PDF p. 175).
O livro move para esta classe métodos comuns já implementados em ArrayBag/LinkedBag.
"""
class AbstractBag(object):
    def __init__(self, sourceCollection=None):
        self.size=0
        if sourceCollection:
            for item in sourceCollection:
                self.add(item)
    # O texto informa que isEmpty, __len__, __str__, __add__, count e __eq__
    # permanecem com as implementações já desenvolvidas no Capítulo 5.
