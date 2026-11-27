"""Exact partition minima, actual heights, and bounded signed-form repairs.

Runs on retained actual Z_a orbits and controls; all minimization comparisons
use integers or Fraction. Printed logarithms/exponents are descriptive only.
The same original is retained within each finite run. No finite run certifies
an infinite divergent orbit. Expected runtime: seconds to a few minutes.
"""

from guards import OUTPUT, require
from fractions import Fraction
from itertools import product
from math import gcd, log2
import argparse
import json
from bursts import bursts_from_z, core, window_vectors, product_identity
from anchors import orbit_bursts_to_one, pd_anchor_flags


def logfrac(x):
    return log2(x.numerator) - log2(x.denominator)


def costs(bursts, q=3, primes=None):
    """Integer core of each local deposit, independent of exterior scaling."""
    out = {}
    for s in range(len(bursts) - 1):
        deposit = 0
        length = 0
        for t in range(s, len(bursts) - 1):
            _, k, _, e = bursts[t]
            deposit = q**k * deposit + (1 << length + k) * ((1 << e) - 1)
            length += k + e
            c = core(deposit, q)
            if primes:
                for p in primes:
                    while c % p == 0:
                        c //= p
            out[s, t] = c
    return out


def minima(c, start, endmax, m):
    previous = {start: (1, ())}
    for _ in range(m):
        following = {}
        for s, (value, cuts) in previous.items():
            for end in range(s + 1, endmax + 1):
                candidate = value * c[s, end - 1]
                if end not in following or candidate < following[end][0]:
                    following[end] = (candidate, cuts + ((s, end - 1),))
        previous = following
    return previous


def stats(bursts, start, end, cuts, q=3, sign=1, primes=None):
    local_cuts = [(s - start, t - start) for s, t in cuts]
    local = bursts[start : end + 1]
    x, groups, total, d, aa = window_vectors(local, q, sign, local_cuts)
    h = max(x, *groups)
    numerator = core(x, q)
    for g in groups:
        numerator *= core(g, q)
    if primes:
        for p in primes:
            while numerator % p == 0:
                numerator //= p
    pp = Fraction(numerator, 1 << d)
    if not primes:
        require(
            pp == product_identity(local, q, sign, local_cuts),
            'positive_groups: pp == product_identity(local, q, sign, local_cuts)',
        )
    return (
        {
            'start': start,
            'end': end,
            'cuts': cuts,
            'P': str(pp),
            'log2P': logfrac(pp),
            'log2H': log2(h),
            'log2X': log2(x),
            'exponent': -logfrac(pp) / log2(h),
            'H_is_X': h == x,
            'boundary_depths': [bursts[t + 1][1] for s, t in cuts],
            'separator_v2': [aa[s] for s, t in local_cuts] + [d],
        },
        (x, *groups),
        pp,
    )


def signed_repair(xx, pp, bound=4):
    """Replace one infinite-place coordinate by a fixed small integer form.

    Only one sample is optimized at a time. This does NOT make the selected
    forms fixed along an unbounded sequence. Zero forms are exceptional planes.
    """
    best = None
    zeros = []
    for cc in product(range(-bound, bound + 1), repeat=len(xx)):
        if not any(cc) or next((c for c in cc if c)) != abs(next((c for c in cc if c))):
            continue
        g = 0
        for c in cc:
            g = gcd(g, abs(c))
        if g != 1:
            continue
        value = sum((c * x for c, x in zip(cc, xx)))
        if not value:
            zeros.append(cc)
            continue
        replacement = max((i for i, c in enumerate(cc) if c), key=lambda i: xx[i])
        new_p = pp * Fraction(abs(value), xx[replacement])
        if best is None or new_p < best[0]:
            best = (new_p, cc, replacement, value)
    np, cc, replacement, value = best
    return {
        'form': cc,
        'replaced': replacement,
        'value': str(value),
        'P': str(np),
        'log2P': logfrac(np),
        'exponent': -logfrac(np) / log2(max(xx)),
        'zero_forms_count': len(zeros),
        'zero_forms_sample': zeros[:4],
    }


def check_elimination():
    """Exhaustively stress the rational cone-elimination step in dimension 3."""
    count = 0
    for xx in product(range(1, 5), repeat=3):
        for cc in product(range(-2, 3), repeat=3):
            if not any(cc) or sum((c * x for c, x in zip(cc, xx))):
                continue
            for aa in product(range(3), repeat=3):
                if not aa[0]:
                    continue
                jj = [j for j in range(3) if not aa[j] and cc[j]]
                if jj:
                    j = jj[0]
                else:
                    eligible = [j for j in range(3) if aa[j]]

                    def ratio(j):
                        return Fraction(cc[j], aa[j])

                    j = (
                        min(eligible, key=ratio)
                        if cc[0] >= 0
                        else max(eligible, key=ratio)
                    )
                require(j != 0 and cc[j], 'positive_groups: j != 0 and cc[j]')
                reduced = [
                    Fraction(aa[i]) - Fraction(aa[j] * cc[i], cc[j])
                    for i in range(3)
                    if i != j
                ]
                require(
                    reduced[0] > 0 and all((a >= 0 for a in reduced)),
                    'positive_groups: reduced[0] > 0 and all((a >= 0 for a in reduced))',
                )
                require(
                    sum((a * x for a, x in zip(aa, xx)))
                    == sum(
                        (
                            a * xx[i]
                            for a, i in zip(reduced, [i for i in range(3) if i != j])
                        )
                    ),
                    'positive_groups: sum((a * x for a, x in zip(aa, xx))) == sum((a * xx[i] for a, i in zip(reduced, [i for i in range(3) if i != j])))',
                )
                count += 1
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--a', type=int, nargs='*', default=[6, 16, 46])
    parser.add_argument('--all-starts', action='store_true')
    parser.add_argument('--output', default='attack_exact_results.json')
    args = parser.parse_args()
    report = {'elimination_checks': check_elimination(), 'za': [], 'controls': []}
    print('cone elimination checks', report['elimination_checks'], flush=True)
    for a in args.a:
        require(
            (28 * 16**a - 8) % 11 == 0, 'positive_groups: (28 * 16 ** a - 8) % 11 == 0'
        )
        root = (28 * 16**a - 8) // 11
        bursts = orbit_bursts_to_one(root - 1)
        require(
            all(((b[1], b[3]) == (3, 1) for b in bursts[:a])),
            'positive_groups: all(((b[1], b[3]) == (3, 1) for b in bursts[:a]))',
        )
        require(
            (bursts[a][1], bursts[a][3]) == (2, 1),
            'positive_groups: (bursts[a][1], bursts[a][3]) == (2, 1)',
        )
        flags = pd_anchor_flags(bursts, 3)
        c = costs(bursts)
        starts = range(len(bursts) - 3) if args.all_starts else [0]
        for start in starts:
            for m in (2, 3):
                mm = minima(c, start, len(bursts) - 1, m)
                rows = []
                min_product = None
                best_saved = None
                for end, (cost, cuts) in mm.items():
                    if not flags[end]:
                        continue
                    row, xx, pp = stats(bursts, start, end, cuts)
                    require(
                        pp.numerator * (1 << row['separator_v2'][-1])
                        == core(bursts[start][2], 3) * cost * pp.denominator,
                        "positive_groups: pp.numerator * (1 << row['separator_v2'][-1]) == core(bursts[start][2], 3) * cost * pp.denominator",
                    )
                    rows.append(row)
                    if min_product is None or pp < min_product[0]:
                        min_product = (pp, row, xx)
                    if pp < 1 and (
                        best_saved is None or row['log2H'] > best_saved['log2H']
                    ):
                        best_saved = row
                if not rows:
                    continue
                pp, row, xx = min_product
                item = {
                    'a': a,
                    'bursts': len(bursts),
                    'm': m,
                    'start': start,
                    'anchors_tested': len(rows),
                    'min_product': row,
                    'height_not_X_count': sum((not r['H_is_X'] for r in rows)),
                    'largest_height_with_P_lt_1': best_saved,
                }
                if start == 0:
                    item['signed_repair_at_minimum'] = signed_repair(xx, pp)
                    item['ungrouped_at_minimum'] = stats(
                        bursts,
                        start,
                        row['end'],
                        tuple(((j, j) for j in range(start, row['end']))),
                    )[0]
                report['za'].append(item)
                if start == 0:
                    print(
                        'Z',
                        a,
                        'm',
                        m,
                        'min log2P',
                        round(row['log2P'], 4),
                        'height',
                        round(row['log2H'], 4),
                        'cuts',
                        row['cuts'],
                        'height errors',
                        item['height_not_X_count'],
                        'signed log2P',
                        round(item['signed_repair_at_minimum']['log2P'], 4),
                        'ungrouped exponent',
                        round(item['ungrouped_at_minimum']['exponent'], 4),
                        flush=True,
                    )
        print('finished Z', a, 'starts', len(starts), flush=True)
    for name, z, q, sgn in [
        ('plus1cycle', 2, 3, 1),
        ('minus5cycle', 4, 3, -1),
        ('minus17cycle', 16, 3, -1),
        ('five1cycle', 4, 5, 1),
        ('five13cycle', 40, 5, 1),
        ('five17cycle', 52, 5, 1),
    ]:
        bursts = bursts_from_z(z, q, sgn, 60)
        c = costs(bursts, q)
        for m in (2, 3):
            cost, cuts = minima(c, 0, 60, m)[60]
            row, xx, pp = stats(bursts, 0, 60, cuts, q, sgn)
            ungrouped, _, _ = stats(
                bursts, 0, 60, tuple(((j, j) for j in range(60))), q, sgn
            )
            item = {'name': name, 'm': m, 'best': row, 'ungrouped': ungrouped}
            report['controls'].append(item)
            print(
                name,
                m,
                'group exponent',
                round(row['exponent'], 5),
                'ungrouped exponent',
                round(ungrouped['exponent'], 5),
                'heightIsX',
                row['H_is_X'],
                flush=True,
            )
    output = OUTPUT / args.output
    output.write_text(json.dumps(report, indent=2) + '\n')
    print('saved', output.name, flush=True)


if __name__ == '__main__':
    main()
