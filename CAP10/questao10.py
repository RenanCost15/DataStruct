"""Capítulo 10 — Projeto 10: heap sort e criação de perfil."""

from random import Random
from time import perf_counter


class ArrayHeap:
    def __init__(self, source=None):
        self.heap = []
        if source is not None:
            for item in source:
                self.add(item)

    def __len__(self):
        return len(self.heap)

    def isEmpty(self):
        return len(self) == 0

    def peek(self):
        if self.isEmpty():
            raise AttributeError("Heap está vazio")
        return self.heap[0]

    def add(self, item):
        self.heap.append(item)
        position = len(self.heap) - 1
        while position > 0:
            parent = (position - 1) // 2
            if self.heap[parent] <= item:
                break
            self.heap[position] = self.heap[parent]
            position = parent
        self.heap[position] = item

    def pop(self):
        if self.isEmpty():
            raise AttributeError("Heap está vazio")
        top = self.heap[0]
        bottom = self.heap.pop()
        if self.heap:
            position = 0
            while True:
                left = 2 * position + 1
                right = left + 1
                if left >= len(self.heap):
                    break
                child = left
                if right < len(self.heap) and self.heap[right] < self.heap[left]:
                    child = right
                if bottom <= self.heap[child]:
                    break
                self.heap[position] = self.heap[child]
                position = child
            self.heap[position] = bottom
        return top


def heapSort(items):
    heap = ArrayHeap(items)
    for index in range(len(items)):
        items[index] = heap.pop()
    return items


def profileHeapSort(firstSize=1000, repetitions=5, seed=7):
    random = Random(seed)
    result = []
    size = firstSize
    for _ in range(repetitions):
        data = list(range(size))
        random.shuffle(data)
        start = perf_counter()
        heapSort(data)
        elapsed = perf_counter() - start
        result.append((size, elapsed))
        size *= 2
    return result


if __name__ == "__main__":
    data = [9, 1, 7, 3, 2, 8]
    print(heapSort(data))
    for size, elapsed in profileHeapSort():
        print(f"{size:6d}: {elapsed:.6f} s")
