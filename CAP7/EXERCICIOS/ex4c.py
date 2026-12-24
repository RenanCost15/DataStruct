"""Capítulo 7 — Exercícios, bloco 4, item 3."""


def shrinkAfterPop(items, logicalSize, defaultCapacity=10):
    """Reduz à metade quando o array fica três quartos vazio."""
    if (logicalSize <= len(items) // 4
            and len(items) >= defaultCapacity * 2):
        newCapacity = max(defaultCapacity, len(items) // 2)
        newItems = [None] * newCapacity
        for index in range(logicalSize):
            newItems[index] = items[index]
        return newItems
    return items


if __name__ == "__main__":
    array = list(range(5)) + [None] * 15
    print(len(array), "->", len(shrinkAfterPop(array, 5)))
