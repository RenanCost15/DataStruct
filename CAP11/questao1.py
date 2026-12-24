"""Capítulo 11 — Projeto 1.

Conclusão do profiler e da tabela hash do estudo de caso.
"""


class HashTable:
    """Tabela hash com sondagem linear ou quadrática."""

    EMPTY = object()
    DELETED = object()

    def __init__(self, capacity=29, hashFunction=hash, linear=True):
        if capacity <= 0:
            raise ValueError("A capacidade deve ser positiva")
        self.table = [self.EMPTY] * capacity
        self.size = 0
        self.hash = hashFunction
        self.homeIndex = -1
        self.actualIndex = -1
        self.linear = linear
        self.probeCount = 0

    def __len__(self):
        return self.size

    def __str__(self):
        visible = []
        for item in self.table:
            if item is self.EMPTY:
                visible.append(None)
            elif item is self.DELETED:
                visible.append(True)
            else:
                visible.append(item)
        return str(visible)

    def getLoadFactor(self):
        return len(self) / len(self.table)

    def getHomeIndex(self):
        return self.homeIndex

    def getActualIndex(self):
        return self.actualIndex

    def getProbeCount(self):
        return self.probeCount

    def _indices(self, item):
        self.homeIndex = abs(self.hash(item)) % len(self.table)
        for distance in range(len(self.table)):
            if self.linear:
                yield (self.homeIndex + distance) % len(self.table)
            else:
                yield (self.homeIndex + distance * distance) % len(self.table)

    def insert(self, item):
        """Insere item; pressupõe espaço disponível e ausência de duplicata."""
        self.probeCount = 0
        for attempt, index in enumerate(self._indices(item)):
            if self.table[index] in (self.EMPTY, self.DELETED):
                self.table[index] = item
                self.size += 1
                self.actualIndex = index
                self.probeCount = attempt
                return
        raise OverflowError("Não foi encontrada uma célula disponível")


class Profiler:
    def __init__(self):
        self.table = None
        self.collisions = 0
        self.probeCount = 0
        self.result = ""

    def test(self, table, data):
        self.table = table
        self.collisions = 0
        self.probeCount = 0
        lines = [
            "Fator de carga | Item | Índice de origem | Índice real | Sondagens"
        ]
        for item in data:
            loadFactor = table.getLoadFactor()
            table.insert(item)
            probes = table.getProbeCount()
            self.probeCount += probes
            if probes > 0:
                self.collisions += 1
            lines.append(
                f"{loadFactor:14.3f} | {item!s:>4} | "
                f"{table.getHomeIndex():16d} | {table.getActualIndex():11d} | {probes:9d}"
            )
        average = self.probeCount / self.collisions if self.collisions else 0.0
        lines.extend([
            f"Total de colisões: {self.collisions}",
            f"Total de sondagens: {self.probeCount}",
            f"Média de sondagens por colisão: {average}",
        ])
        self.result = "\n".join(lines)

    def __str__(self):
        return self.result

    def getCollisions(self):
        return self.collisions

    def getProbeCount(self):
        return self.probeCount


if __name__ == "__main__":
    table = HashTable(8, lambda x: x)
    profiler = Profiler()
    profiler.test(table, list(range(10, 71, 10)))
    print(profiler)
