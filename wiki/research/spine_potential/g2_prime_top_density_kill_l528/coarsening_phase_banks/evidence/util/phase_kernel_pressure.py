"""Exact finite tests for the covered-phase kernel and chronological firing.

Formal phase profiles are separated from complete ordinary calibration
histories. All actual images retain their original source, both coefficients,
odd content, and actual earliest nonzero row after the selected zero bank.
"""

import json
from collections import Counter
from fractions import Fraction as Q
from math import gcd
from .common import output_path

from flint import fmpz_mat

from .boundary_torsion_test import boundary_row
from .multijump_test import need, orbit
from .multithreshold_test import columns, full, kernel, phase_rows, unit_optimum
from .phase_lattice_test import profile


def norm(q):
    while q < 2:
        q *= 3
    while q >= 6:
        q /= 3
    return q


def owner(palette, q0, even):
    candidates = []
    for a in palette:
        current, previous = norm(Q(2*a)), norm(Q(a))
        if current <= q0:
            candidates.append((current, a, 'current'))
        if previous < q0 or (previous == q0 and not even):
            candidates.append((previous, a, 'previous'))
    return max(candidates)


def formal_tests():
    palettes = [[1], [1, 5], [1, 5, 7], [1, 5, 7, 11, 13, 17, 19],
                [5**j for j in range(9)],
                [1, 101, 103, 107, 109, 113],
                [1, 1001, 1007, 1015, 1021, 1025],
                [a for a in range(1, 74, 2) if a % 3]]
    counts = Counter()
    values = Counter()
    for palette in palettes:
        cuts, _ = phase_rows(profile(palette, Q(5, 2)), palette, 1)
        scale = 1
        while scale < 100 * max(palette):
            scale *= 3
        while any((c*scale).denominator != 1 for c in cuts):
            scale *= 3
        cases = [(norm((a+b)/2), False) for a, b in zip(cuts, cuts[1:])]
        cases += [(c, False) for c in cuts[:-1]]
        cases += [(c, True) for c in cuts[:-1]]
        for q0, even in cases:
            data = profile(palette, q0*scale, even)
            _, rows = phase_rows(data, palette, 1)
            cut, a, kind = owner(palette, q0, even)
            gamma = [0] * (2*len(palette)+1)
            i = palette.index(a)
            gamma[i] = gamma[i+len(palette)] = 1
            gamma[-1] = -1
            need(all(sum(x*y for x, y in zip(gamma, row)) == 0 for row in rows),
                 'the preceding-cut owner pair kills every ideal cell')
            need(fmpz_mat(rows).rank() == 2*len(palette),
                 'no additional rational ideal-null direction')
            for boundary in cuts[:-1]:
                row = boundary_row(data, palette, 1, boundary*scale)
                val = sum(x*y for x, y in zip(gamma, row))
                values[val] += 1
                if boundary == norm(Q(2*a)):
                    need(val == -1, 'owner lower boundary gives minus one')
                elif boundary == norm(Q(a)):
                    need(val == (3 if kind == 'previous' else 1),
                         'owner upper boundary has the exact initial-profile multiplicity')
                else:
                    need(val == 0, 'another threshold cannot fire the owner pair')
            counts['profiles'] += 1
            counts['ideal_rows'] += len(rows)
            counts['boundary_rows'] += len(cuts)-1
    return dict(counts=counts, firing_values=values)


def smooth(n):
    out = 1
    for p in (2, 3):
        while n % p == 0:
            n //= p
            out *= p
    return out


def chronological_tests():
    seeds = [27, 23547, 837799, 1980976057694848447]
    seeds += [7*(3**(3*a+2)-1)//22-1 for a in (6, 11, 16, 31)]
    palettes = [[1, 5, 7], [1, 5, 7, 11], [1, 5, 7, 11, 13, 17, 19],
                [5**j for j in range(7)]]
    thresholds = sorted({a for p in palettes for a in p})
    counts = Counter()
    targets = Counter()
    best = []
    maximum = 0
    for seed in seeds:
        data = {a: orbit(seed, 'self', a) for a in thresholds}
        base = data[1]
        starts = [t for t in range(1, len(base['z'])-2)
                  if min(base['Op'][t], base['Op'][t-1]) >= 1
                  and all(base['D'][j] == 3*base['d'][j] for j in (t, t-1))]
        if len(starts) > 24:
            starts = sorted(set(starts[:12] + [starts[(len(starts)-1)*j//12]
                                               for j in range(1, 13)]))
        for start in starts:
            for palette in palettes:
                cuts, ideal = phase_rows(data, palette, start)
                zero_rows = []
                for shift in range(min(128, len(base['z'])-start)):
                    row = columns(data, palette, start, shift)
                    if row is None:
                        break
                    if not zero_rows:
                        zero_rows.append(row['N'])
                        continue
                    basis = kernel(zero_rows, len(row['N']))
                    if not basis:
                        break
                    counts['actual_banks'] += 1
                    images = [sum(c*x for c, x in zip(gamma, row['N'])) for gamma in basis]
                    target = gcd(*images)
                    ideal_null = all(sum(c*x for c, x in zip(gamma, r)) == 0
                                     for gamma in basis for r in ideal)
                    counts['covered_ideal_banks'] += ideal_null
                    if target:
                        targets[target] += 1
                        if ideal_null:
                            need(target in (1, 3), 'covered bank has only unit or ternary-unit firing')
                            need(len(basis) == 1, 'nonzero covered bank has its single owner direction')
                            image = full(row, basis[0], seed+1)
                            K = Q(base['z'][start+shift] * 2**(start+shift),
                                  base['P'][start+shift])
                            need(Q(image['quality']) <= 9*K,
                                 'all-content covered-bank quality is uniformly bounded')
                            counts['covered_firings'] += 1
                        if smooth(target) > maximum:
                            maximum = smooth(target)
                            optimum = unit_optimum(row, basis, seed+1, True)
                            gamma = list(map(int, optimum.get('gamma', [])))
                            if gamma:
                                need(all(sum(c*x for c, x in zip(gamma, r)) == 0
                                         for r in zero_rows), 'one original coefficient vector kills the entire past')
                            best.append(dict(seed=str(seed), start=start, shift=shift,
                                             palette=palette, target=target,
                                             smooth_part=maximum, ideal_null=ideal_null,
                                             whole_content_optimum=optimum))
                    zero_rows.append(row['N'])
                counts['starts_and_palettes'] += 1
    return dict(counts=counts, targets=targets, best=best)


def main():
    formal = formal_tests()
    print(json.dumps(dict(formal=formal)), flush=True)
    actual = chronological_tests()
    output = dict(formal=formal, actual=actual,
                  scope='finite tests of a separately derived general kernel theorem; actual trajectories all converge and imply no divergent-H2 supplier')
    output_path(__file__).write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(actual, indent=2))


if __name__ == '__main__':
    main()
