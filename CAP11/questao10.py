"""Capítulo 11 — Projeto 10: método ``unzip`` em ``AbstractDict``."""

from questao7 import HashDict


class AbstractDict:
    def unzip(self):
        keys = []
        values = []
        for key in self:
            keys.append(key)
            values.append(self[key])
        return keys, values


class UnzippableHashDict(AbstractDict, HashDict):
    pass


if __name__ == "__main__":
    dictionary = UnzippableHashDict([("A", 1), ("B", 2), ("C", 3)])
    print(dictionary.unzip())
