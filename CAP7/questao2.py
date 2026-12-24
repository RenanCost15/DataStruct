"""Capítulo 7 — Projeto 2: detectar palíndromos com uma pilha."""


def isPalindrome(text):
    stack = []
    for character in text:
        stack.append(character)
    for character in text:
        if character != stack.pop():
            return False
    return True


if __name__ == "__main__":
    for value in ("noon", "radar", "python", ""):
        print(repr(value), isPalindrome(value))
