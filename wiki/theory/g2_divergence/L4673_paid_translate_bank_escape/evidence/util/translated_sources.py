"""First test of originally paid translates and negative carry renewal.

Each output is one original integer. Rational cycles identify finite prefixes
only; no positive divergent realizer is inferred from a shadow.
"""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from core import T, d, D, seed, depthword, Jless
from families import inverse_word, orbit_cycle, lift

PREFIX = (4, 2, 3, 2, 4)
A = F(43, 64)
B = F(-5, 4)


def main():
    w = depthword([(j, 1) for j in PREFIX])
    nstar = inverse_word(F(-19, 11), w)
    modulus = 2 ** (len(w) + 8)
    guard = w + [1, 1, 1, 0] * 2
    residue = seed(guard)
    require(residue > 0, 'translated_sources: check 26')
    ybase = A * (residue + 1) + B - 1
    require(ybase.denominator == 1, 'translated_sources: check 28')
    candidates = []
    histogram = {}
    unresolved = []
    for k in range(-8192, 8193):
        m = int(ybase) + k
        if not (0 < m < residue and d(m) >= 4):
            continue
        require(Jless(m, residue), 'translated_sources: check 36')
        if d(m) >= len(guard) - 6:
            continue
        cyc = orbit_cycle(A * (nstar + 1) + B - 1 + k, limit=4000)
        if cyc is None:
            unresolved.append(k)
            continue
        pre, pb, vals, bits = cyc
        key = (min(vals), F(sum(bits), len(bits)))
        histogram[str(key)] = histogram.get(str(key), 0) + 1
        if max(vals) < 0:
            candidates.append(
                dict(
                    k=k,
                    depth=d(m),
                    transient=len(pre),
                    cycle=[str(v) for v in vals],
                    bits=''.join(map(str, bits)),
                    rho=str(key[1]),
                )
            )
    print('guard', residue, modulus, 'base', ybase)
    print('histogram', histogram, 'unresolved', unresolved)
    print('negative', len(candidates), candidates[:20])
    result = dict(
        guard=dict(residue=residue, modulus=modulus),
        nstar=str(nstar),
        histogram=histogram,
        unresolved=unresolved,
        negative=candidates,
    )
    (OUTPUT / 'translated_sources.json').write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
