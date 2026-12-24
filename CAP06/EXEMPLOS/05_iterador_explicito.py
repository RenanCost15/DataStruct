"""Capítulo 6 — for versus iter/next explícitos, p. 161 (PDF p. 179)."""
# Forma 1, mostrada pelo livro:
# for item in theCollection:
#     print(item)
# Forma 2, equivalente:
# iteratorObject = iter(theCollection)
# try:
#     while True:
#         print(next(iteratorObject))
# except StopIteration:
#     pass
