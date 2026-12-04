"""Replay retained finite digit comparators; no infinite survivor claim."""
import json
from pathlib import Path

from .common import A0, DA, need


def step(e, c, p):
    q = p ^ (c & 1)
    u, v = 3**max(-e, 0), 3**max(e, 0)
    en = e+q-p
    divisor = 3**min(max(-e, 0)+p, max(e, 0)+q)
    numerator = 3**(p+q)*c+u*3**p*q-v*3**q*p
    need('integer normalized affine update', numerator % (2*divisor) == 0)
    return en, numerator//(2*divisor)


def statistics(bits):
    run = longest = 1
    for a, b in zip(bits, bits[1:]):
        run = run+1 if a == b else 1
        longest = max(longest, run)
    triples = {f'{i:03b}': 0 for i in range(8)}
    for i in range(len(bits)-2):
        triples[''.join(map(str, bits[i:i+3]))] += 1
    return dict(length=len(bits), ones=sum(bits),
                transitions=sum(a != b for a, b in zip(bits, bits[1:])),
                longest_run=longest, triples=triples)


def main():
    assets = Path(__file__).resolve().parents[1] / 'assets'
    rows = json.loads((assets / 'digit_comparators.json').read_text())
    need('complete digit test domain', [r['j'] for r in rows] == [0, 1, 2, 3, 17, 68, 187, 399])
    need('retained forced-bit counts', [len(r['forced']) for r in rows] == [6, 4, 6, 10, 5, 0, 0, 9])
    for row in rows:
        length, width, a = row['T'], row['D'], row['A']
        actual, chosen = int(row['actual_hex'], 16), int(row['steered_hex'], 16)
        need('actual fixed-power prefix', a == A0+DA*row['j']
             and length == 2048 and width == 128 and pow(3, a, 2**length) == actual)
        flips = [t for t in range(length) if (actual >> t & 1) != (chosen >> t & 1)]
        need('exact forced-bit positions', flips == row['forced'])
        pairs = [(d, 10*3**d-1 if d >= 0 else 10-3**(-d)) for d in range(-width, width+1)]
        x = (chosen-10) % 2**length
        for t in range(length):
            parity = x & 1
            if t in flips:
                need('flipped actual digit would merge',
                     any(step(e, c, 1-parity) == (0, 0) for e, c in pairs))
            pairs = [step(e, c, parity) for e, c in pairs]
            need('all finite comparator prefixes avoid this bank', (0, 0) not in pairs)
            x = (3*x+1)//2 if parity else x//2
        for key, value in [('actual', actual), ('steered', chosen)]:
            bits = [(value >> t) & 1 for t in range(4, length)]
            need('retained finite digit statistics', statistics(bits) == row[key])
        need('scoped statistic differences', abs(row['actual']['ones']-row['steered']['ones']) <= 4
             and abs(row['actual']['transitions']-row['steered']['transitions']) <= 8
             and abs(row['actual']['longest_run']-row['steered']['longest_run']) <= 1)
    print('eight finite 2048-bit comparators replayed with the complete stated bank')
