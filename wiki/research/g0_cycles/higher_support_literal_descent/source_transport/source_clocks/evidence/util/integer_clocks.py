"""Source-clock repair: phase-dependent integer scales and exact K-return.

A starting integer t is transported with the original exponents, not with a
supplied target word. Its two-adic valuation supplies the forcing height.
Only complete return t_K=t_0 is accepted; all target rows, full closure,
conductor, and original rank are independently replayed.
"""
import json
from fractions import Fraction as F

from quotient_recovery import cycle, require, rots
from band_seeds import band
from scalar_rounding import ceilf, floorf


def v2(n):
    require(n > 0, 'valuation of positive integer')
    return (n & -n).bit_length() - 1


def source_clock(w, ns, q, m, b, p=1, width=F(2), maximum=None):
    require(q % p == 0, 'cancelled divisor lies in full conductor')
    Q = q // p
    K = len(w)
    # Anchor at the smallest phase: this choice is source-dependent.
    anchor = min(range(K), key=lambda i: ns[i])
    e = w[anchor:] + w[:anchor]
    n = ns[anchor:] + ns[:anchor]
    low = [ceilf(F(z, p)) for z in n]
    high = [floorf(width * F(z, p)) for z in n]
    M = maximum if maximum is not None else F(max(ns), q)
    failures = {'nonintegral_clock': 0, 'window_exit': 0, 'no_seam': 0,
                'nonpositive': 0, 'rank': 0, 'source': 0, 'trivial': 0}
    found = {}
    returned = 0
    for root in range(low[0], high[0] + 1):
        t = root
        ts, hs = [], []
        fail = None
        for i in range(K):
            if t <= 0:
                fail = 'nonpositive'
                break
            if t < low[i] or t > high[i]:
                fail = 'window_exit'
                break
            h = v2(t)
            ts.append(t)
            hs.append(h)
            nxt = m * t + b * Q * (1 << h)
            if nxt % (1 << e[i]):
                fail = 'nonintegral_clock'
                break
            t = nxt >> e[i]
        if fail is not None:
            failures[fail] += 1
            continue
        if t != root:
            failures['no_seam'] += 1
            continue
        returned += 1
        vs = tuple(e[i] + hs[(i + 1) % K] - hs[i] for i in range(K))
        require(min(vs) >= 1, 'literal exponent follows exact valuations')
        ys = [F(ts[i] >> hs[i], Q) for i in range(K)]
        require(cycle(vs, m, b) == ys, 'independent full literal replay')
        period = next(k for k in range(1, K + 1) if K % k == 0 and vs == vs[:k] * (K // k))
        if period == 1:
            failures['trivial'] += 1
            continue
        if vs in rots(w):
            failures['source'] += 1
            continue
        if period > K or (period == K and max(ys) >= M):
            failures['rank'] += 1
            continue
        # All experiments impose the stronger original maximum guard.
        if max(ys) >= M:
            failures['rank'] += 1
            continue
        key = min(rots(vs[:period]))
        ratios = [F(p * ts[i], n[i]) for i in range(K)]
        if b > 0:
            rho = F(1 << sum(w), m ** K)
            require(max(ratios) / min(ratios) < rho or len(set(ratios)) == 1,
                    'positive-forcing projective oscillation bound')
        found.setdefault(key, {'root': root, 'source_anchor': anchor,
                               'lift': ts, 'height': hs, 'word': vs,
                               'primitive_word': vs[:period], 'period': period,
                               'cycle': list(map(str, ys[:period])),
                               'q': ys[0].denominator, 'max': str(max(ys)),
                               'ratio_range': [str(min(ratios)), str(max(ratios))]})
    return {'width': str(width), 'anchor': anchor, 'root_interval': [low[0], high[0]],
            'tested_roots': high[0] - low[0] + 1, 'complete_returns': returned,
            'failures': failures, 'accepted': list(found.values())}


def main():
    out = []
    for name, w, m, b, p in [
        ('retained', (1,) * 12 + (2, 3, 7), 3, 1, 186793),
        ('quotient269', tuple(map(int, '1111125114')), 3, 1, 1),
        ('five13', (1, 1, 5), 5, 1, 1),
        ('five17', (1, 3, 3), 5, 1, 1),
        ('five1', (1, 4), 5, 1, 1),
        ('minus5', (1, 2), 3, -1, 1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1, 1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59, 1),
        ('offset281', (5, 1, 2, 3), 3, 281, 1),
    ]:
        xs = cycle(w, m, b)
        q = xs[0].denominator
        ns = [int(q * x) for x in xs]
        require(len(set(xs)) == len(w), 'primitive original source')
        row = {'name': name, 'word': w, 'source_q': q, 'source_max': str(max(xs)),
               'p': p, 'tests': [source_clock(w, ns, q, m, b, p, F(width))
                                for width in (2, 4)]}
        if name.startswith('minus'):
            require(cycle(w, 3, 1) == [-x for x in xs], 'negative conjugate')
            row['negative_control_checked'] = True
        if name == 'retained':
            targets = row['tests'][0]['accepted']
            require(len(targets) == 1 and targets[0]['root'] == 131
                    and targets[0]['period'] == 15 and targets[0]['q'] == 13,
                    'source-selected primitive retained target')
        out.append(row)
    # Composition after the first rational band keeps the original rank/maximum.
    orig = (1,) * 12 + (2, 3, 7)
    w, _ = band(orig, 3, 1)
    xs = cycle(w)
    q = xs[0].denominator
    ns = [int(q * x) for x in xs]
    out.append({'name': 'retained_first_band', 'word': w, 'source_q': q,
                'source_max': str(max(xs)), 'p': 186793,
                'tests': [source_clock(w, ns, q, 3, 1, 186793, F(width), max(cycle(orig)))
                          for width in (2, 4)]})
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
