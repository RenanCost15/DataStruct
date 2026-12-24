"""Capítulo 6 — nova implementação de __eq__ usando dois iteradores, p. 161 (PDF p. 179)."""
def __eq__(self, other):
    if self is other: return True
    if type(self) != type(other) or len(self) != len(other): return False
    otherIter = iter(other)
    for item in self:
        if item != next(otherIter): return False
    return True
