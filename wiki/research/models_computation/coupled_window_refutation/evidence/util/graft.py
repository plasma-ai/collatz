"""Exhaust an affine inverse family, with proven finite core cutoffs."""

from guard import require
from fractions import Fraction
from probe import advance, horizon, inspect


def tail_to_core(y):
    ns, aa = ([y], [0])
    while ns[-1] >= 33:
        z, a = advance(ns[-1])
        ns.append(z)
        aa.append(aa[-1] + a)
        if len(ns) > 10000:
            raise RuntimeError('tail not certified finite')
    return (ns, aa)


def grafts(y, E):
    rmax = (E - 7) // 5
    if rmax < 1:
        return
    amax = (9 * rmax + E + 14) // 7
    for a in range(2, amax + 1):
        numerator = (y << a - 1) + 1
        v, odd = (0, numerator)
        while odd % 3 == 0:
            v += 1
            odd //= 3
        for r in range(1, min(v - 1, rmax) + 1):
            if a < 7 * r + 10 - E or 7 * a > 9 * r + E + 14:
                continue
            quotient = numerator // 3 ** (r + 1)
            m = (quotient << r + 1) - 1
            require(
                m >= 3 and m % 2 == 1 and (quotient % 2 == 1),
                'm >= 3 and m % 2 == 1 and (quotient % 2 == 1)',
            )
            if m < 33:
                continue
            s, a0 = advance(m)
            require(a0 == 1, 'a0 == 1')
            if 1 + horizon(s) >= r + a + E:
                continue
            yield (m, r, a, quotient)


def main():
    roots = [
        3711,
        27,
        204447,
        29298405119,
        1136939359903,
        35140604398799008052524135,
        52832768957887423,
    ]
    targets = {}
    root_rows = []
    for root in roots:
        ns, aa = tail_to_core(root)
        root_rows.append(dict(root=root, steps=len(ns) - 1, E=aa[-1], core=ns[-1]))
        for i, y in enumerate(ns[:-1]):
            targets[y] = aa[-1] - aa[i]
    counts = dict(
        targets=len(targets),
        core_avoiding=0,
        positive_x=0,
        short_arg=0,
        long_arg=0,
        long_last_arg=0,
        failures=0,
    )
    best = {}
    seen = set()
    candidates = []
    for y, E in sorted(targets.items()):
        for m, r, a, q in grafts(y, E):
            if m in seen:
                continue
            seen.add(m)
            row = inspect(m)
            require(row['min_n'] >= 33, "row['min_n'] >= 33")
            counts['core_avoiding'] += 1
            if not row['x']:
                continue
            counts['positive_x'] += 1
            case = 'long_arg' if row['u'] > row['T'] else 'short_arg'
            counts[case] += 1
            counts['long_last_arg'] += row['u_last'] > row['T']
            row.update(graft_y=y, r=r, a=a, quotient=q, E=E)
            if case not in best or Fraction(row['gain'], row['T']) > Fraction(
                best[case]['gain'], best[case]['T']
            ):
                best[case] = row
            if row['excess'] > 0:
                counts['failures'] += 1
                candidates.append(row)
    result = dict(roots=root_rows, counts=counts, best=best, failures=candidates)
    return result
