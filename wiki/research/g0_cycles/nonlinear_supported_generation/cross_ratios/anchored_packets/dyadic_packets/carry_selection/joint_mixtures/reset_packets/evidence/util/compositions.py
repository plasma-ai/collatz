"""Positive integer compositions in lexicographic order."""
def compositions(A, l):
    if l == 1:
        if A >= 1:
            yield (A,)
        return
    for a in range(1, A - l + 2):
        for rest in compositions(A - a, l - 1):
            yield (a,) + rest
