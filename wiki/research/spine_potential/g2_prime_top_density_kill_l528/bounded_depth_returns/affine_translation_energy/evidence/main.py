"""Exact finite checks for the affine translation energy criterion.

From the repository root run:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/main.py

Python integers and the shared tools harness only. Full default: reconstruct
the b=12,18,22 models, compare both one-sided sets against literal integer
iteration, verify all diagonal and relaxed energies, and compute the cumulative
translation energy for 3<=b<=40. Check signed and base-five controls and a
synthetic collision fixture. No files are written. Expected runtime: seconds.
This verifies finite identities and examples, never an asymptotic energy bound.
"""

from collections import Counter
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.arithmetic import (
    band_correlation, direct_future, direct_past, energy, future_set,
    past_set, relaxed_energy, require, targets, valuation,
)


def literal_sets(b):
    future, past = set(), set()
    time_target, odd_target = targets(b)
    for z in range(2**b, 2 ** (b + 1), 4):
        if valuation(z) not in (2, 3):
            continue
        if direct_future(z, time_target):
            future.add(z)
        if direct_past(z, odd_target):
            past.add(z)
    return future, past


def correlations():
    b = 7
    band = [z for z in range(2**b, 2 ** (b+1)) if valuation(z) in (2, 3)]
    differences = Counter(x-y for x in band for y in band)
    for h in range(-2**b, 2**b+1):
        require(band_correlation(b, h) == differences[h], 'band correlation formula')
    return True


def models():
    fixture = json.loads((Path(__file__).parent / 'assets' / 'models.json').read_text())
    require([row['b'] for row in fixture['bands']] == [12, 18, 22], 'model coverage')
    aggregate = Counter()
    for row in fixture['bands']:
        b = row['b']
        future, fl = future_set(b)
        past, raw, pl = past_set(b)
        literal_future, literal_past = literal_sets(b)
        require(future == literal_future, 'complete future set against literal iteration')
        require(past == literal_past, 'complete past set against literal inverse search')
        require(sorted(future) == row['future'] and sorted(past) == row['past'], 'retained sets')
        require(sorted(raw) == row['raw_past'], 'past set without endpoint-depth guard')
        require(len(raw) == row['raw_past_count'], 'raw past cardinality')
        require(sum(raw.values()) == row['raw_past_multiplicity'], 'past histories deduplicated')
        require((fl, pl) == (row['future_leaves'], row['past_leaves']), 'full stopping-word coverage')
        require(targets(b) == (row['L'], row['K']), 'exact strict threshold')
        differences, stats = energy(future, past)
        aggregate.update(differences)
        for key in ('pairs', 'energy', 'offdiag', 'max_translation_hits'):
            require(stats[key] == row[key], f'joint {key}')
        require(differences[0] == len(future & past), 'specified translation counts same integers')
        require(sorted(future & past) == row['joint'], 'joint count')
        require(band_correlation(b, 0) == row['depth_band_size'], 'one-sided universe')
        require(relaxed_energy(b, future) == row['future_only_energy'], 'future-only energy')
        require(relaxed_energy(b, past) == row['past_only_energy'], 'past-only energy')
        print(f"band {b}: |F|={len(future)}, |P|={len(past)}, E={stats['energy']}, "
              f"diagonal={stats['pairs']}, off-diagonal={stats['offdiag']}")
    expected = fixture['aggregate']
    require(sum(aggregate.values()) == expected['pairs'], 'aggregate diagonal')
    require(sum(n*n for n in aggregate.values()) == expected['energy'], 'aggregate energy')
    require(sum(n*(n-1) for n in aggregate.values()) == expected['offdiag'], 'aggregate repair')
    f, _ = future_set(18)
    p, _, _ = past_set(18)
    d, _ = energy(f, p)
    require(d[0] == 0 and d[42000] == 1, 'same energy admits a nonzero translated hit')
    return True


def cumulative():
    aggregate = Counter()
    one_band_off = 0
    hits = 0
    for b in range(3, 41):
        future, _ = future_set(b)
        past, _, _ = past_set(b)
        differences, stats = energy(future, past)
        aggregate.update(differences)
        one_band_off += stats['offdiag']
        hits += len(future & past)
    diagonal = sum(aggregate.values())
    total = sum(n*n for n in aggregate.values())
    off = total - diagonal
    require(diagonal == 37924, 'declared cumulative pair count')
    require(hits * (hits-1) <= off, 'scale-sum factorial bound')
    require(off == 0 and one_band_off == 0, 'declared finite collision-free window')
    print(f'bands 3..40: diagonal={diagonal}, total energy={total}, off-diagonal={off}')
    return True


def collision_fixture():
    # Arithmetic bookkeeping only: these sets are not full-window P5 sets.
    first, _ = energy({12}, {12})
    second, _ = energy({20}, {20})
    together = first + second
    require(sum(n*n for n in first.values()) == 1, 'first band is perfectly flat')
    require(sum(n*n for n in second.values()) == 1, 'second band is perfectly flat')
    require(together[0] == 2, 'two aligned singleton hits')
    require(sum(n*(n-1) for n in together.values()) == 2,
            'cross-scale ordered collisions must be retained')
    return True


def shortcut(x, multiplier, sign):
    return (multiplier*x + sign)//2 if x % 2 else x//2


def control_block(x, multiplier, sign, depth, expected):
    z = (multiplier-2)*x + sign
    require(valuation(z) == depth, 'control depth')
    y = x
    for _ in range(depth):
        require(y % 2 == 1, 'control odd branch')
        y = shortcut(y, multiplier, sign)
    require(y % 2 == 0, 'control single even branch')
    y = shortcut(y, multiplier, sign)
    zz = (multiplier-2)*y + sign
    require(zz == expected, 'literal control endpoint')
    require(2**(depth+1)*zz == multiplier**depth*z + sign*2**depth,
            'general affine block formula')
    require(2**depth*(2*zz-sign) == multiplier**depth*z, 'general inverse guard')
    return z, zz


def controls():
    x = 5
    cycle = [x]
    for _ in range(3):
        x = shortcut(x, 3, -1)
        cycle.append(x)
    require(cycle == [5, 7, 10, 5], 'signed depth-two cycle')
    require(control_block(5, 3, -1, 2, 4) == (4, 4), 'signed inverse is not strict descent')
    for x, d, expected in ((9, 2, 88), (93, 3, 2188)):
        z, zz = control_block(x, 5, 1, d, expected)
        require(z % 3 == 1 and zz % 3 == 1, 'base-five shifted lattice')
        require(valuation(zz) in (2, 3), 'base-five P5 endpoint')
        require(zz.bit_length() - z.bit_length() > 1, 'base-five band skip')
        require(2*z < zz, 'base-five inverse ratio')
        require((2*zz-1) % 5**d == 0, 'base-five inverse divisibility')
    return True


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checks = Checker()
    for name, check in (
        ('residue-class band correlation against enumeration', correlations),
        ('three exact full-window models and one-sided energies', models),
        ('cross-scale energy on bands 3 through 40', cumulative),
        ('nonzero cross-scale collision control', collision_fixture),
        ('signed and changed-multiplier controls', controls),
    ):
        try:
            checks.check(name, check())
        except Exception as error:
            checks.check(name, False, f'{type(error).__name__}: {error}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
