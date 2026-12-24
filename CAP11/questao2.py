"""Capítulo 11 — Projeto 2.

Comparação de três funções de hashing com sondagem linear e muitas colisões.
"""

from questao1 import HashTable, Profiler


def characterSum(text):
    return sum(map(ord, text))


def weightedCharacterSum(text):
    return sum((index + 1) * ord(character)
               for index, character in enumerate(text))


def firstAndLast(text):
    return ord(text[0]) * 31 + ord(text[-1]) if text else 0


def compare():
    data = ["ana", "bia", "caio", "davi", "eva", "fabi", "gabi",
            "hugo", "iris", "joao", "kiko", "lia"]
    results = {}
    for function in (characterSum, weightedCharacterSum, firstAndLast):
        table = HashTable(capacity=17, hashFunction=function, linear=True)
        profiler = Profiler()
        profiler.test(table, data)
        results[function.__name__] = {
            "colisões": profiler.getCollisions(),
            "sondagens": profiler.getProbeCount(),
        }
    return results


if __name__ == "__main__":
    for function, statistics in compare().items():
        print(function, statistics)
