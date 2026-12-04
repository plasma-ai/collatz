"""Exact entry comparisons and complementary replacements on literal controls."""
from .commutator_family import *

def compose(meta, maps):
    a, b = (F(1), F(0))
    for c in meta:
        u, v = maps['abc'.index(c)]
        a, b = (u * a, u * b + v)
    return (a, b)

def main():
    fixtures = [('11010101', 3, 13), ('11100', 3, 235), ('0000111111101', 3, 233), ('1010', 3, 1), ('11100', 3, 1), ('1100', 3, 1), ('110', 3, -1), ('11110111000', 3, -1), ('1110000', 5, 1), ('1100100', 5, 1)]
    family = circuit_family()
    rows = []
    for word, m, d in fixtures:
        w = w_(word)
        xs = mp(w, m, d)
        checks = 0
        for i, j in combinations(range(1, len(w)), 2):
            parts = [w[:i], w[i:j], w[j:]]
            boundaries = [xs[0], xs[i], xs[j]]
            maps = []
            for part in parts:
                a, s, q = md(part, m)
                maps.append((F(a, q), F(d * s, q)))
            lam = maps[0][0] * maps[1][0] * maps[2][0]
            if not lam != 1:
                raise RuntimeError('lam != 1')
            for meta in family:
                aa, bb = compose(meta, maps)
                z = bb / (1 - aa)
                entries = [[], [], []]
                for letter in meta:
                    t = 'abc'.index(letter)
                    entries[t].append(z)
                    z = maps[t][0] * z + maps[t][1]
                for t in range(3):
                    if not min(entries[t]) <= boundaries[t] <= max(entries[t]):
                        raise RuntimeError('min(entries[t]) <= boundaries[t] <= max(entries[t])')
                    replacement = maps.copy()
                    slope = maps[t][0] / lam
                    intercept = boundaries[(t + 1) % 3] - slope * boundaries[t]
                    replacement[t] = (slope, intercept)
                    if not compose('abc', replacement) == (1, 0):
                        raise RuntimeError("compose('abc', replacement) == (1, 0)")
                    if not compose(meta, replacement) == (1, 0):
                        raise RuntimeError('compose(meta, replacement) == (1, 0)')
                    for y in (boundaries[t] - 1, boundaries[t] + 1):
                        diff = slope * y + intercept - (maps[t][0] * y + maps[t][1])
                        if not diff == maps[t][0] * (1 / lam - 1) * (y - boundaries[t]):
                            raise RuntimeError('diff == maps[t][0] * (1 / lam - 1) * (y - boundaries[t])')
                    checks += 1
        rows.append(dict(source=word, m=m, d=d, comparison_checks=checks))
    return rows
