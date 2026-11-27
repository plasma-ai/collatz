"""Exact numerator and checks shared by the exit-redistribution evidence."""
from checking import need
def num(word):
    n = a = 0
    for e in word:
        n = 3*n + 2**a
        a += e
    return n
