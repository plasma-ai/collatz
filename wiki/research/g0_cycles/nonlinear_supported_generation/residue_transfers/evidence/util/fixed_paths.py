"""Verify fixed donor paths without replaying inverse-tree discovery."""

import json
from fractions import Fraction as Q
from math import gcd, isqrt, prod
from audit import HERE, need
from path_basis import coords, factor, in_span, rank, span_basis, step


def main():
    for name, rows, ranks, minima, nxt, missing in [
        ('scaled_path', 35, (35, 40), (2639, 1855), 991, [991]),
        ('rounded_path', 46, (46, 52), (5761, 2279), 5129, [23, 223]),
    ]:
        data = json.loads((HERE / 'assets' / f'{name}.json').read_text())
        source, target = data['source'], data['target']
        sw, tw = data['source_word'], data['target_word']
        need(len(source) == rows + 1 and len(target) == 7, 'fixed path lengths')
        for ns, w in [(source, sw), (target, tw)]:
            need(
                len(ns) == len(w) + 1
                and all(isinstance(n, int) and n > 0 and n % 2 and n % 3 for n in ns),
                'ordinary positive states',
            )
            need(
                all(step(n) == (v, a) for n, v, a in zip(ns, ns[1:], w)),
                'all exact literal rows and endpoints',
            )
        need((min(source), min(target)) == minima, 'global path minima')
        need(
            all(a > b for a, b in zip(source[:-7], source[1:-6])),
            'inverse donor context is monotone',
        )
        target_primes = set().union(*(factor(n) for n in target))
        need(
            all(any(n % p == 0 for n in source) for p in target_primes),
            'frozen source pays every target prime',
        )
        need(step(target[-1])[0] == nxt, 'forced next target state')
        need(
            sorted(p for p in factor(nxt) if all(n % p for n in source)) == missing,
            'unpaid successor primes',
        )
        bases = data['gcd_free_bases']
        need(
            len(set(bases)) == len(bases) and all(b > 1 for b in bases),
            'nontrivial distinct bases',
        )
        need(
            all(gcd(a, b) == 1 for i, a in enumerate(bases) for b in bases[i + 1 :]),
            'pairwise coprime bases',
        )
        vc = {n: coords(n, bases) for n in set([2, 3] + source + target)}

        def columns(ns, w):
            return [
                [
                    a * x2 - x3 + xv - xn
                    for x2, x3, xv, xn in zip(vc[2], vc[3], vc[v], vc[n])
                ]
                for n, v, a in zip(ns, ns[1:], w)
            ]

        old, new = columns(source, sw), columns(target, tw)
        need((rank(old), rank(old + new)) == ranks, 'full rational dictionary ranks')

        def mask(col):
            return sum(
                (e % 2) << i
                for i, (e, b) in enumerate(zip(col, bases))
                if isqrt(b) ** 2 != b
            )

        basis = span_basis([mask(c) for c in old])
        need(
            all(not in_span(mask(c), basis) for c in new),
            'all six full quadratic classes escape',
        )
        local = source[-7:]
        oldprod = prod(Q(3 * n + 1, 3 * n) for n in local[:-1])
        newprod = prod(Q(3 * n + 1, 3 * n) for n in target[:-1])
        correction = Q(target[-1] * local[0], target[0] * local[-1])
        need(
            sum(sw[-6:]) == sum(tw) and newprod / oldprod == correction,
            'both charges and exact endpoint correction',
        )
        if name == 'scaled_path':
            need(
                source[0] == 4468754821484433109626554590170237508997300677
                and target == [1855, 2783, 4175, 6263, 9395, 14093, 5285],
                'exact scaled witness',
            )
            need(
                oldprod == newprod == Q(38656, 38637),
                'conservative six-row literal product',
            )
            need(
                local == [3127, 4691, 7037, 2639, 3959, 5939, 8909],
                'scaled local input',
            )
        else:
            need(
                source[0]
                == 315658554257739226987766878987481524777650277949918818562375157077
                and target == [9601, 7201, 5401, 4051, 6077, 2279, 3419],
                'exact rounded witness',
            )
            need(
                oldprod == Q(11798528, 11797407)
                and newprod == Q(7002112, 6999129)
                and correction == Q(55329677, 55311361),
                'rounded literal products retain the correction',
            )
            need(
                local == [16183, 24275, 36413, 13655, 20483, 30725, 5761],
                'rounded local input',
            )
        print(name, 'rows', rows, 'ranks', ranks, 'minima', minima, 'unpaid', missing)
