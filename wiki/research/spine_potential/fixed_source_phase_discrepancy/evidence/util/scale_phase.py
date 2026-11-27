"""Exact phase, negative-residue, finite ladder and capped-dual witnesses."""

import json
from fractions import Fraction as Q
from pathlib import Path

from util import digit_blocks as db
from util.checks import need
from util.common import orbit, cut, p0
from util.log_bounds import log_bounds, sub, scale, pos, isum

OWNER = Path(__file__).resolve().parents[1]


def survive(n, h, sign=1, mult=3):
    p = 1
    for u in range(1, h + 1):
        if n & 1:
            n = (mult * n + sign) // 2
            p *= mult
        else:
            n //= 2
        if p < 2**u:
            return False
    return True


def negative_tests():
    for t, period in [(1, 1), (5, 3), (17, 11)]:
        x, p = t, 1
        for u in range(1, period + 1):
            if x & 1:
                x = (3 * x - 1) // 2
                p *= 3
            else:
                x //= 2
            need(p >= 2**u, ('minus intermediate multiplier', t, u))
        need(x == t and p > 2**period, ('minus full cycle', t))
        for h in [5, 8, 22, 55, 80, 160]:
            x, z = 2**h - t, -t
            for u in range(h):
                need((x & 1) == (z & 1), ('same parity cylinder', t, h, u))
                x = (3 * x + 1) // 2 if x & 1 else x // 2
                z = (3 * z + 1) // 2 if z & 1 else z // 2
            need(survive(2**h - t, h), ('embedded survival', t, h))
    cap = 2**22
    survivors = [n for n in range(1, cap + 1) if survive(n, 400, sign=-1)]
    need(survivors == [1, 5, 17], 'complete minus-control finite census')
    return {'minus_census_upper': cap, 'horizon': 400, 'survivors': survivors}


def ladder_tests():
    rows = []
    for m in [27, 31, 1126015, 63728127, 2**55 - 1]:
        xs, odd, _, _, sigma = orbit(m, 1000)
        need(sigma is not None, ('finite test stopping time', m))
        end = sigma - 1
        lam = [Q(3 ** odd[u], 2**u) for u in range(end + 1)]
        gamma = [Q(xs[u] + 1) / lam[u] for u in range(end + 1)]
        records = []
        least = None
        for u in range(end, -1, -1):
            if least is None or lam[u] < least:
                records.append(u)
                least = lam[u]
        records.reverse()
        max_ratio = Q(1)
        for u, v in zip(records, records[1:]):
            need(xs[u] & 1, ('ladder source odd', m, u))
            ratio = lam[v] / lam[u]
            need(1 < ratio <= Q(3, 2), ('coefficient ladder step', m, u, v))
            need(
                Q(xs[v] + 1, xs[u] + 1) == ratio * gamma[v] / gamma[u],
                'retained carry ratio',
            )
            j, a = v - u, odd[v] - odd[u]
            carry = sum(
                2**r * 3 ** (a - (odd[u + r] - odd[u]))
                for r in range(j)
                if xs[u + r] % 2 == 0
            )
            need(
                2**j * (xs[v] + 1) - 3**a * (xs[u] + 1) == carry,
                ('full ladder carry identity', m, u, v),
            )
            max_ratio = max(max_ratio, Q(xs[v] + 1, xs[u] + 1))
        rows.append(
            {
                'source': m,
                'sigma': sigma,
                'finite_ladder_times': records,
                'max_shifted_size_ratio': str(max_ratio),
                'ladder_source_mod9': [xs[u] % 9 for u in records],
            }
        )
    return rows


def phase_tests():
    # Modular phase reconstruction on every parity residue through twelve bits.
    for h in range(1, 13):
        mod = 2**h
        for m in range(mod):
            x, odd, total = m, 0, 0
            for u in range(h):
                if x & 1:
                    x = (3 * x + 1) // 2
                    odd += 1
                else:
                    total += 2**u * pow(3**odd, -1, mod)
                    x //= 2
            need((-1 - total - m) % mod == 0, ('inverse parity phase', m, h))
    # Exact source-cylinder averages, every original cut and terminal retained.
    rows = []
    for h in [22, 55, 65, 100]:
        total_mass, total_survival, band_sum = Q(0), 0, Q(0)
        sources = []
        for m in range(17, 33):
            xs, odd, _, tau, sigma = orbit(m, h)
            q = cut(xs, 6, h)
            if tau is not None and tau <= q or sigma is not None and sigma <= q:
                continue
            weights = [
                Q(0) if sigma is not None and sigma <= u else p0(odd[u], u, h - u)
                for u in range(q, h + 1)
            ]
            terms = [weights[j + 1] - weights[j] for j in range(len(weights) - 1)]
            need(
                sum(terms) == int(sigma is None) - weights[0],
                'cut-to-terminal phase telescope',
            )
            total_mass += weights[0]
            total_survival += sigma is None
            band_sum += sum(terms)
            sources.append(
                {'m': m, 'cut': q, 'sigma': sigma, 'terminal': str(weights[-1])}
            )
        need(band_sum == total_survival - total_mass, 'original-interval phase defect')
        rows.append(
            {
                'horizon': h,
                'C': total_survival,
                'mu0': str(total_mass),
                'sources': sources,
            }
        )
    return rows


def exact_dual_test():
    data = json.loads((OWNER / 'assets/joint_root_certificates.json').read_text())
    xs = db.live_states(27, 55)
    starts = list(range(0, len(xs) - 4, 4))
    ends = sorted(set(starts + [u + 4 for u in starts]))
    bank = [
        p
        for p in data['polynomials']
        if any(db.multiplicity(tuple(p['polynomial']), db.core(xs[u])[2]) for u in ends)
    ]
    kinds = []
    ws = []
    features = {}
    missing = {}
    for p in bank:
        w = db.joint_weight(Q(p['root']['rho']), Q(9, 10)) if 'root' in p else Q(0)
        kind = p['kind']
        kinds.append('positive' if kind == 'root' and not w else kind)
        ws.append(w)
    for u in ends:
        k, n, poly, e = db.core(xs[u])
        features[u] = [log_bounds(n), scale(k, log_bounds(2))] + [
            scale(
                Q(
                    db.multiplicity(tuple(p['polynomial']), poly),
                    e + 1 if kind == 'minus' else 1,
                ),
                log_bounds(p['scale']),
            )
            for p, kind in zip(bank, kinds)
        ]
        # No factor absent from this retained bank divides any sampled endpoint.
        remainder = poly
        for p in bank:
            for _ in range(db.multiplicity(tuple(p['polynomial']), poly)):
                remainder, r = db.divide(remainder, tuple(p['polynomial']))
                need(not r, 'factor reconstruction division')
        if remainder != (1,):
            missing[u] = remainder
    clocks = [sub(log_bounds(u + 5), log_bounds(u + 1)) for u in starts]
    gains = [
        sub(
            sub(
                scale(sum(x & 1 for x in xs[u : u + 4]), log_bounds(3)),
                scale(4, log_bounds(2)),
            ),
            clock,
        )
        for u, clock in zip(starts, clocks)
    ]

    def gp(y):
        d = [
            isum(
                scale(w, sub(features[u + 4][j], features[u][j]))
                for u, w in zip(starts, y)
            )
            for j in range(len(bank) + 2)
        ]
        clock = isum(scale(w, c) for w, c in zip(y, clocks))
        g = isum(scale(w, v) for w, v in zip(y, gains))
        price = isum(
            [pos(scale(-1, d[0])), pos(scale(-1, d[1]))]
            + [pos(scale(-1, v)) for v in d[2:]]
            + [
                scale(w, pos(v))
                for w, v, kind in zip(ws, d[2:], kinds)
                if kind == 'root'
            ]
            + [
                pos(
                    sub(
                        isum(pos(v) for v, kind in zip(d[2:], kinds) if kind == wanted),
                        clock,
                    )
                )
                for wanted in ['plus', 'minus']
            ]
        )
        return g, price

    count = 0
    for left in range(len(starts)):
        for right in range(left, len(starts)):
            y = [int(left <= j <= right) for j in range(len(starts))]
            g, p = gp(y)
            need(
                g[1] <= 3 * p[0], ('every contiguous interval paid at M=3', left, right)
            )
            count += 1
    y = [2 if u in [4, 8] else 3 if 12 <= u <= 32 else 0 for u in starts]
    weights = dict(zip(starts, y))
    for u in missing:
        need(
            weights.get(u - 4, 0) == weights.get(u, 0),
            'unpriced endpoint factors cancel in the nonconstant witness',
        )
    g, p = gp(y)
    need(
        g[0] - 3 * p[1] > Q(13, 25), 'nonconstant dual defeats M=3 by the stated margin'
    )
    need(g[0] > Q(316, 100) and p[1] < Q(883, 1000), 'stated coarse dual bounds')
    need(missing == {48: (1, 0, 0, 0, 0, 1, 0, 0, 1)}, 'exact omitted endpoint factor')
    return {
        'source': 27,
        'horizon': 55,
        'intervals': count,
        'interval_cap': 3,
        'nonconstant_weights': list(zip(starts, y)),
        'gain_bounds': [float(v) for v in g],
        'price_bounds': [float(v) for v in p],
        'margin_lower': float(g[0] - 3 * p[1]),
        'omitted_endpoint_factors': missing,
    }


def run():
    result = exact_dual_test()
    need(result['intervals'] == 91, 'complete contiguous interval test')
    phase_tests()
    ladder_tests()
    negative_tests()
    print(
        'Phase, scale, minus-control embeddings and 91-interval dual obstruction passed'
    )
