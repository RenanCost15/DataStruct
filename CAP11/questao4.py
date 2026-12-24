"""Capítulo 11 — Projeto 4: criação de perfil da operação ``get``."""

from questao3 import SearchableHashTable


class GetProfiler:
    def __init__(self):
        self.totalProbes = 0
        self.searches = 0
        self.result = ""

    def test(self, table, data, removeCount):
        if removeCount < 0 or removeCount > len(data):
            raise ValueError("Quantidade de remoções inválida")
        for item in data:
            table.insert(item)
        removed = data[:removeCount]
        remaining = data[removeCount:]
        for item in removed:
            table.remove(item)

        lines = ["Item | Índice de origem | Índice real | Sondagens"]
        self.totalProbes = 0
        self.searches = 0
        for item in remaining:
            found = table.get(item)
            if found is None:
                raise AssertionError(f"Item inserido não encontrado: {item!r}")
            probes = table.getProbeCount()
            self.totalProbes += probes
            self.searches += 1
            lines.append(
                f"{item!s:>4} | {table.getHomeIndex():16d} | "
                f"{table.getActualIndex():11d} | {probes:9d}"
            )
        average = self.totalProbes / self.searches if self.searches else 0.0
        lines.extend([
            f"Total de sondagens: {self.totalProbes}",
            f"Média de sondagens por busca: {average}",
        ])
        self.result = "\n".join(lines)

    def __str__(self):
        return self.result


if __name__ == "__main__":
    data = list(range(10, 71, 10))
    table = SearchableHashTable(11, lambda x: x)
    profiler = GetProfiler()
    profiler.test(table, data, 2)
    print(profiler)
