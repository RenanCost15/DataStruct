# Projeto 6 — Diagrama de classes para um conjunto ordenado

**Enunciado em PT-BR:** um conjunto ordenado comporta-se como um conjunto, mas permite percorrer itens em ordem crescente e oferece busca logarítmica. Desenhe onde uma nova classe de conjunto ordenado deve ser colocada no framework da Figura 6-4.

## Resolução

```text
AbstractCollection
        |
   AbstractBag
        |
     ArrayBag
        |
     ArraySet
        |
  ArraySortedSet
```

A implementação por array é a escolha coerente com a exigência de busca binária `O(log n)`, desde que os itens permaneçam ordenados. O Projeto 7 pede completar essa nova classe.
