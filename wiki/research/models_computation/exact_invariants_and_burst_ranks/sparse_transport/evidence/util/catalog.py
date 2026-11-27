"""Finite inverse-head cylinders; no finite catalogue is asserted to cover all sources.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

from fractions import Fraction
from util.literal import walk

class Cylinders:

    def __init__(self):
        self.by_depth = {}
        self.records = []

    def covered(self, residue, depth):
        for q, values in self.by_depth.items():
            if q <= depth and residue % 3 ** q in values:
                return True
        return False

    def add(self, residue, depth, record):
        if self.covered(residue, depth):
            return False
        for q, values in self.by_depth.items():
            if q > depth:
                values.difference_update([r for r in values if r % 3 ** depth == residue])
        self.by_depth.setdefault(depth, set()).add(residue)
        self.records.append(record)
        return True

    def minimal(self):
        return [r for r in self.records if r['residue'] in self.by_depth.get(r['depth'], set())]

def compile_heads(limit, mode):
    factor = 1 if mode == 'H' else 3
    cylinders = Cylinders()
    level = [(0, 0, 1, '')]
    counts = []
    for length in range(limit + 1):
        following = []
        visited = len(level)
        for e, q, c, reverse in level:
            common = 1 if factor == 3 and q else 0
            if c % 3 ** common:
                continue
            depth = q - common
            modulus = 3 ** depth
            residue = c // 3 ** common * pow(factor // 3 ** common * (1 << e), -1, modulus) % modulus
            if depth and residue % 3 == 0:
                continue
            if cylinders.covered(residue, depth):
                continue
            if factor * (1 << e) < 3 ** q:
                word = reverse[::-1]
                require(word.startswith('1'), "catalog: word.startswith('1')")
                if mode == 'H':
                    require(word.endswith('0'), "catalog: word.endswith('0')")
                t = residue + modulus * ((12 - residue) * pow(modulus, -1, 16) % 16)
                while t < 4:
                    t += 16 * modulus
                y = (factor * (1 << e) * t - c) // 3 ** q
                require(0 < y < t - 1, 'catalog: 0 < y < t - 1')
                require(walk(y, word) == factor * t - 1, 'catalog: walk(y, word) == factor * t - 1')
                require(residue != 2 % modulus, 'catalog: residue != 2 % modulus')
                bursts = word.count('10')
                efficient = factor * (1 << e) * 9 ** bursts <= 3 ** q * 8 ** bursts
                record = {'mode': mode, 'word': word, 'length': e, 'odds': q, 'bursts': bursts, 'carry_c': c, 'depth': depth, 'residue': residue, 'modulus': modulus, 'test_t': t, 'test_y': y, 'efficient': efficient}
                cylinders.add(residue, depth, record)
                continue
            if length < limit:
                following.append((e + 1, q, 2 * c, reverse + '0'))
                following.append((e + 1, q + 1, 2 * c + 3 ** q, reverse + '1'))
        counts.append({'depth': length, 'visited': visited, 'remaining': len(following), 'cylinders': sum(map(len, cylinders.by_depth.values()))})
        level = following
    records = cylinders.minimal()
    measure = sum((Fraction(1, 3 ** r['depth']) for r in records), Fraction(0))
    return {'mode': mode, 'limit': limit, 'cylinders': records, 'counts': counts, 'unit_normalized_measure': str(Fraction(3, 2) * measure)}
