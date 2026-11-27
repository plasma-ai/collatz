"""Complete two-reset inverse families at a fixed finite set of tails."""

from guard import require
from fractions import Fraction
from graft import grafts, tail_to_core
from probe import inspect


def bounded_inner_grafts(y, B):
    bound = 1 << B
    for b in range(2, 2 * B + 2):
        numerator = (y << b - 1) + 1
        q, v = (numerator, 0)
        while q % 3 == 0:
            q //= 3
            v += 1
        for s in range(0, min(v, B)):
            Q = numerator // 3 ** (s + 1)
            z = (Q << s + 1) - 1
            if 33 <= z < bound:
                yield (z, s, b)


def main():
    roots = [
        3711,
        204447,
        29298405119,
        1136939359903,
        35140604398799008052524135,
        52832768957887423,
    ]
    targets = {}
    for root in roots:
        ns, aa = tail_to_core(root)
        for i, y in enumerate(ns[:-1]):
            targets[y] = aa[-1] - aa[i]
    rows, best, seen = ([], {}, set())
    counts = dict(
        inner_grafts=0,
        core_avoiding=0,
        positive_x=0,
        short_arg=0,
        long_arg=0,
        long_last_arg=0,
        failures=0,
    )
    failures = []
    for target_index, y in enumerate(sorted(targets)):
        ns, As = tail_to_core(y)
        E = As[-1]
        L = (25 * E + 80 + 70) // 71
        B = (8 * L + 4) // 5
        rows.append(dict(y=y, E=E, seed_bits_bound=L, inner_bits_bound=B))
        for z, s, b in bounded_inner_grafts(y, B):
            counts['inner_grafts'] += 1
            for m, r, a, Q in grafts(z, E + s + b):
                if m >= 1 << L or m in seen:
                    continue
                seen.add(m)
                p = inspect(m)
                require(p['min_n'] >= 33, "p['min_n'] >= 33")
                counts['core_avoiding'] += 1
                if p['x'] == 0:
                    continue
                counts['positive_x'] += 1
                case = 'long_arg' if p['u'] > p['T'] else 'short_arg'
                counts[case] += 1
                counts['long_last_arg'] += p['u_last'] > p['T']
                p.update(graft_y=y, inner=z, r=r, a=a, s=s, b=b, E=E)
                if case not in best or Fraction(p['gain'], p['T']) > Fraction(
                    best[case]['gain'], best[case]['T']
                ):
                    best[case] = p
                if 'u_ratio' not in best or Fraction(p['u_last'], p['T']) > Fraction(
                    best['u_ratio']['u_last'], best['u_ratio']['T']
                ):
                    best['u_ratio'] = p
                if p['excess'] > 0:
                    counts['failures'] += 1
                    failures.append(p)
    result = dict(targets=rows, counts=counts, best=best, failures=failures)
    return result
