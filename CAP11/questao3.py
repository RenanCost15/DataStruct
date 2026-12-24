"""Capítulo 11 — Projeto 3: métodos ``get`` e ``remove`` da tabela hash."""

from questao1 import HashTable


class SearchableHashTable(HashTable):
    def _locate(self, item):
        self.probeCount = 0
        for attempt, index in enumerate(self._indices(item)):
            current = self.table[index]
            self.probeCount = attempt
            self.actualIndex = index
            if current is self.EMPTY:
                return -1
            if current is not self.DELETED and current == item:
                return index
        return -1

    def get(self, item):
        index = self._locate(item)
        return None if index == -1 else self.table[index]

    def remove(self, item):
        index = self._locate(item)
        if index == -1:
            return None
        removed = self.table[index]
        self.table[index] = self.DELETED
        self.size -= 1
        return removed


if __name__ == "__main__":
    table = SearchableHashTable(8, lambda x: x)
    for value in range(10, 71, 10):
        table.insert(value)
    print(table.get(50), table.remove(50), table.get(50))
    print(table)
