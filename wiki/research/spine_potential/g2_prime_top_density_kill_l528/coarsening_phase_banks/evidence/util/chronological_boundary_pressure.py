"""Deciding tests for the still-uncovered phase exception.

Formal ideal-row subsets and actual boundary-rich ordinary histories remain
separate outputs. Actual integer kernels are updated in chronological order.
"""

import json
from collections import Counter
from itertools import combinations
from math import gcd
from .common import output_path

from .multijump_test import need, orbit
from .multithreshold_test import columns, kernel, phase_rows, unit_optimum
from .phase_kernel_pressure import smooth


def restrict(basis, row):
    values = [sum(c*x for c, x in zip(gamma, row)) for gamma in basis]
    if not any(values):
        return basis
    coeffs = kernel([values], len(basis))
    new = [[sum(c*gamma[j] for c, gamma in zip(v, basis))
            for j in range(len(row))] for v in coeffs]
    need(len(new) == len(basis)-1, 'one new row reduces the saturated kernel rank')
    need(all(sum(c*x for c, x in zip(gamma, row)) == 0 for gamma in new),
         'updated kernel kills the new chronological row')
    return new


def formal_subsets():
    results = []
    for palette in ([1, 5, 7], [1, 5, 7, 11, 13], [1, 5, 7, 11, 13, 17, 19]):
        data = {a: orbit(1109431399, 'self', a) for a in palette}
        cuts, rows = phase_rows(data, palette, 33)
        histogram = Counter()
        record = None
        largest = 0
        for size in range(1, len(rows)):
            for subset in combinations(range(len(rows)), size):
                basis = kernel([rows[i] for i in subset], len(rows[0]))
                for j, row in enumerate(rows):
                    if j in subset:
                        continue
                    target = gcd(*(sum(c*x for c, x in zip(gamma, row)) for gamma in basis))
                    if target:
                        histogram[target] += 1
                        if smooth(target) > largest:
                            largest = smooth(target)
                            record = dict(constraints=list(subset), target_row=j,
                                          target=target, smooth_part=largest)
        results.append(dict(palette=palette, rows=rows, cuts=list(map(str, cuts)),
                            targets=histogram, largest=record))
        print(json.dumps(dict(formal_palette=palette, targets=histogram)), flush=True)
    return results


def boundary_core(z):
    if z % 2 == 0:
        if z % 4 == 0:
            return None
        z //= 2
    elif z % 3:
        return None
    while z % 3 == 0:
        z //= 3
    return z


def actual_histories():
    palettes = [[1, 5, 7], [1, 5, 7, 11, 13, 17, 19]]
    all_thresholds = sorted({a for p in palettes for a in p})
    seeds = sorted({factor*a*3**ell-1 for a in (1, 5, 7)
                    for factor in (1, 2) for ell in range(1, 41)})
    counts = Counter()
    targets = Counter()
    best = []
    maximum = 0
    for ii, seed in enumerate(seeds):
        data = {a: orbit(seed, 'self', a) for a in all_thresholds}
        base = data[1]
        hits = [j for j in range(1, len(base['z']))
                if base['z'][j-1] % 2 == 1
                and boundary_core(base['z'][j]) in all_thresholds]
        starts = [t for t in range(1, len(base['z'])-2)
                  if min(base['Op'][t], base['Op'][t-1]) >= 1
                  and all(base['D'][j] == 3*base['d'][j] for j in (t, t-1))
                  and sum(t < j <= t+96 for j in hits) >= 2]
        if len(starts) > 8:
            starts = sorted({starts[(len(starts)-1)*j//7] for j in range(8)})
        counts['complete_sources'] += 1
        counts['with_multiple_boundary_starts'] += bool(starts)
        for start in starts:
            for palette in palettes:
                _, ideal = phase_rows(data, palette, start)
                width = 2*len(palette)+1
                basis = [[int(i == j) for j in range(width)] for i in range(width)]
                zero_rows = []
                for shift in range(min(128, len(base['z'])-start)):
                    row = columns(data, palette, start, shift)
                    if row is None or not basis:
                        break
                    if shift:
                        counts['chronological_banks'] += 1
                        values = [sum(c*x for c, x in zip(gamma, row['N'])) for gamma in basis]
                        target = gcd(*values)
                        if target:
                            targets[target] += 1
                            ideal_null = all(sum(c*x for c, x in zip(gamma, r)) == 0
                                             for gamma in basis for r in ideal)
                            if ideal_null:
                                need(target in (1, 3), 'covered-kernel bound in independently selected histories')
                            if smooth(target) > maximum:
                                maximum = smooth(target)
                                optimum = unit_optimum(row, basis, seed+1, True)
                                gamma = list(map(int, optimum.get('gamma', [])))
                                if gamma:
                                    need(all(sum(c*x for c, x in zip(gamma, r)) == 0 for r in zero_rows),
                                         'displayed lift kills the entire original chronological bank')
                                best.append(dict(seed=str(seed), start=start, shift=shift,
                                                 palette=palette, target=target,
                                                 smooth_part=maximum, ideal_null=ideal_null,
                                                 boundary_hits=[j for j in hits if start < j <= start+shift],
                                                 source_nonzero_full_content_optimum=optimum))
                    basis = restrict(basis, row['N'])
                    zero_rows.append(row['N'])
                counts['starts_and_palettes'] += 1
        if ii % 60 == 59:
            print(json.dumps(dict(sources=ii+1, counts=counts, targets=targets)), flush=True)
    return dict(counts=counts, targets=targets, best=best)


def main():
    formal = formal_subsets()
    actual = actual_histories()
    output = dict(formal_ideal_subsets=formal, actual=actual,
                  scope='finite deciding tests, not a universal chronological target bound or a divergent-H2 supplier')
    output_path(__file__).write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(actual, indent=2))


if __name__ == '__main__':
    main()
