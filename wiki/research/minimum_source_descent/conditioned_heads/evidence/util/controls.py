"""Native control cycles with their own carries and prices."""
from fractions import Fraction as Q
from pathlib import Path
import json

def step(x, a, c):
    return (a * x + c) // 2 if x % 2 else x // 2

def carry(word, a, c):
    C = O = 0
    for t, b in enumerate(word):
        if b == '1':
            C = a * C + c * 2 ** t
            O += 1
    return (C, O)

def main():
    cycles = [(3, -1, [1]), (3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [1, 3, 8, 4, 2]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    out = []
    for a, c, cycle in cycles:
        word = ''.join((str(x % 2) for x in cycle))
        C, O = carry(word, a, c)
        if not all((step(x, a, c) == cycle[(i + 1) % len(cycle)] for i, x in enumerate(cycle))):
            raise ValueError('evidence obligation failed')
        clock = Q(a ** O, 2 ** len(word))
        if not (2 ** len(word) - a ** O) * cycle[0] == C:
            raise ValueError('evidence obligation failed')
        H, OH = carry('111101', a, c)
        donors = [Q(64 * x - H, a ** OH) for x in cycle]
        actual = []
        prefix_clock = Q(1)
        for i, b in enumerate(donors):
            if b.denominator == 1 and b > 0:
                y = int(b)
                for bit in '111101':
                    if not y % 2 == int(bit):
                        raise ValueError('evidence obligation failed')
                    y = step(y, a, c)
                if not y == cycle[i]:
                    raise ValueError('evidence obligation failed')
                actual.append(dict(target=cycle[i], donor=int(b), price=str(prefix_clock / Q(a ** OH, 64))))
            prefix_clock *= Q(a, 2) if cycle[i] % 2 else Q(1, 2)
        out.append(dict(a=a, c=c, cycle=cycle, word=word, carry=C, clock=str(clock), L='0' if clock > 1 else 'infinity', native_head_carry=H, native_head_clock=str(Q(a ** OH, 64)), admitted_heads=actual))
    if not Q(5, 4) + Q(15, 4) == 5:
        raise ValueError('evidence obligation failed')
    if not Q(1, 2) * (1 + Q(1, 3)) - Q(1, 3) == Q(1, 3):
        raise ValueError('evidence obligation failed')
    if not Q(1, 4) * (1 + Q(1, 3)) - Q(1, 3) == 0:
        raise ValueError('evidence obligation failed')
    print('native cycle controls', len(out), 'passed', flush=True)
    print(out, flush=True)
