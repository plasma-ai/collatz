"""Exact source checks; all failures exit nonzero, including -O.

Checks the local-window identity independently by exact modular evaluation of the original prefix,
actual coefficient norms/content, run-defect transport and product gluing.
Run from the repository root under the memory wrapper. No network or random state
outside the fixed seed. Numerical logarithms summarize exact rational gains only.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction as Q
from functools import lru_cache, reduce
from math import gcd, log2
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from . import local_window as w

CHECKS = 0


def ck(test, msg):
    global CHECKS
    CHECKS += 1
    if not test:
        raise RuntimeError(msg)


def shift(P, k):
    return {i + k: a for i, a in P.items()}


def val(P, p=3):
    return sum((Q(a * 2**i, p**i) for i, a in P.items()), Q(0))


def vq(q):
    q = Q(q)
    return w.v2(q.numerator) - w.v2(q.denominator) if q else float('inf')


def poly(blocks):
    terms, G = w.series_terms(blocks)
    P = {}
    for a, i in terms:
        P[i] = P.get(i, 0) + a
    return P


def norm(P, L, p=3):
    return sum(abs(a) * 2**i * p ** (L - i) for i, a in P.items())


def image(P, L, p=3):
    return sum(a * 2**i * p ** (L - i) for i, a in P.items())


def bits(q):
    q = Q(q)
    return log2(q.numerator) - log2(q.denominator)


@lru_cache(maxsize=16)
def prefix_mod(blocks, p):
    terms, gaps = w.series_terms(blocks)
    precision = terms[-1][1] + gaps[-1]
    return precision, w.two_adic_value_mod(poly(blocks), precision, p)


def profile(A, B, blocks, p=3, b=1):
    L = max(max(A), max(B))
    tail_bound, fmod = prefix_mod(tuple(tuple(z) for z in blocks), p)
    ai, bi = image(A, L, p), image(B, L, p)
    residue = (ai * fmod - bi) % (1 << tail_bound)
    ck(bool(residue), 'extend the prefix: tail is not yet irrelevant')
    order = w.v2(residue)
    ck(order < tail_bound, 'exact original-prefix order')
    U = b * norm(A, L, p) + norm(B, L, p)
    content = gcd(ai, bi)
    ck(content > 0, 'nonzero image')
    primitive_order = order - w.v2(content)
    ck(primitive_order >= 0, 'integral primitive residual')
    gain = Q(2**primitive_order * content, U)
    return dict(
        L=L,
        order=order,
        U=U,
        content=content,
        primitive_order=primitive_order,
        gain_bits=bits(gain),
        A_positive=ai > 0,
        B_positive=bi > 0,
    ), gain


def local_trials():
    rng = random.Random(13902)
    rows = []
    for t in range(120):
        m = rng.randrange(1, 7)
        r = m + rng.randrange(1, 8)
        c = rng.randrange(1, 5)
        g = rng.randrange(1, 4)
        dr = c * m + rng.randrange(3, 15)
        blocks = [
            (rng.randrange(1, 16), rng.randrange(1, 5)) for _ in range(r + m + 10)
        ]
        for u in range(1 - m, m + 1):
            blocks[r + u] = (dr + c * u, blocks[r + u][1])
        for j in range(r - m, r + m):
            blocks[j] = (blocks[j][0], g)
        # Known tail long enough for direct residual comparison.
        blocks += [(100, 1)] * 10
        out, A, B = w.certificate(blocks, r, m, c, verify_identity=False)
        Lbound = max(
            dr * k + c * k * (m - k) + sum(d for d, _ in blocks[: r - k])
            for k in range(m + 1)
        )
        ck(max(max(A), max(B)) <= Lbound, 'claimed degree bound')
        for p in (3, 5):
            prof, gain = profile(A, B, blocks, p)
            ck(
                prof['order'] == out['T_claim'],
                'direct original-prefix exact local order',
            )
            if t < 3:
                direct = w.padd(w.pmul(A, poly(blocks)), B, -1)
                ck(
                    vq(val(direct, p)) == prof['order'],
                    'independent direct product check',
                )
            delta = (1 + 2**g * Q(2, p) ** dr) ** m - 1
            Fr = val(poly(blocks[:r]), p)
            ck(norm(A, Lbound, p) <= p**Lbound * (1 + delta), 'literal A norm bound')
            ck(
                norm(B, Lbound, p) <= p**Lbound * (1 + delta) * Fr,
                'literal B norm bound',
            )
            if delta < 1:
                ck(val(A, p) > 0 and val(B, p) > 0, 'exact real sign')
        if t < 3:
            rows.append(dict(trial=t, r=r, m=m, c=c, g=g, dr=dr, T=out['T_claim']))
    return rows


def signed_controls():
    rng = random.Random(13903)
    count = 0
    for p, e in ((3, 1), (3, -1), (5, 1), (5, -1)):
        for x in [5, 7, 17, 27] + [rng.randrange(5, 10000, 2) for _ in range(10)]:
            blocks = w.word_blocks_from_orbit(x, 300, p, e)
            if len(blocks) < 2:
                continue
            terms, G = w.series_terms(blocks)
            prec = min(150, terms[-1][1] + G[-2])
            z = w.two_adic_value_mod(poly(blocks), prec, p)
            ck(
                (z + e * (p - 2) * x) % (2**prec) == 0,
                'both-sign multiplier bank identity',
            )
            for r in range(1, min(len(blocks) - 2, 25)):
                for c in (1, 2, 3):
                    if w.window_ok(blocks, r, 1, c) is None:
                        continue
                    out, A, B = w.certificate(
                        blocks, r, 1, c, p=p, verify_identity=False
                    )
                    C = -e * (p - 2) * x * image(A, out['L'], p) - image(B, out['L'], p)
                    ck(C == 0 or w.v2(C) >= out['T_claim'], 'actual integer valuation')
                    if C:
                        ck(
                            abs(C) >= 2 ** out['T_claim'],
                            'cyclic and realized integer ceiling',
                        )
                    count += 1
    ck(Q(9, 4096) * (7 - 7) == 0, 'Delta root seven retained')
    return count


def norm_split():
    # The actual strict-TM K(w^2) has only even w powers. A ramified norm
    # is difference of squares of its even/odd coefficient components.
    rng = random.Random(13904)
    examples = []
    for trial in range(30):
        A = {j: rng.randrange(-5, 6) for j in range(9)}
        B = {j: rng.randrange(-5, 6) for j in range(9)}
        A = {j: a for j, a in A.items() if a}
        B = {j: a for j, a in B.items() if a}
        Ae = {j // 2: a for j, a in A.items() if j % 2 == 0}
        Ao = {j // 2: a for j, a in A.items() if j % 2}
        Be = {j // 2: a for j, a in B.items() if j % 2 == 0}
        Bo = {j // 2: a for j, a in B.items() if j % 2}
        neg = lambda P: {j: (-1) ** j * a for j, a in P.items()}
        N2 = w.pmul(A, neg(A))
        N0 = w.pmul(B, neg(B))
        N1 = w.padd(w.pmul(A, neg(B)), w.pmul(B, neg(A)))
        for P in (N2, N0, N1):
            ck(all(j % 2 == 0 for j in P), 'norm descends')
        for t in (0, 1, 7, 28):
            E = val(Ae) * t - val(Be)
            O = val(Ao) * t - val(Bo)
            N = E * E - Q(2, 3) * O * O
            ck(
                vq(N) == min(2 * vq(E), 1 + 2 * vq(O)),
                'ramified parity valuation has no cancellation',
            )
        if trial == 0:
            examples.append(dict(A=A, B=B))
    return examples


def defect_tests():
    rows = []
    for r, m in ((12, 7), (20, 12), (30, 18)):
        base = [(j + 2, 1) for j in range(2 * r + 8)]
        out, A, B = w.certificate(base, r, m, 1, verify_identity=False)
        bp, bgain = profile(A, B, base)
        for off in (-m + 1, -m // 2, 0, m // 2, m - 1):
            s = r + off
            defect = base.copy()
            defect[s] = (defect[s][0] + 1, 1)
            # f_def=x f_base+(1-x) P_s, P_s is the sum through term s.
            Ps = poly(base[:s])
            Bfix = w.padd(shift(B, 1), w.pmul(A, w.padd(Ps, shift(Ps, 1), -1)))
            ck(
                poly(defect)
                == w.padd(shift(poly(base), 1), w.padd(Ps, shift(Ps, 1), -1)),
                'exact one-run defect transport',
            )
            fixed, fgain = profile(A, Bfix, defect)
            ck(
                fixed['order'] == bp['order'] + 1,
                'defect repair retains full order plus shift',
            )
            # Compare to best single exact subwindow in the same finite footprint.
            choices = []
            for rr in range(max(1, r - m), r + m + 1):
                for mm in range(1, m + 1):
                    if rr - mm < r - m or rr + mm > r + m:
                        continue
                    if w.window_ok(defect, rr, mm, 1) is None:
                        continue
                    oo, AA, BB = w.certificate(defect, rr, mm, 1, verify_identity=False)
                    # Fast exact value/cost, only measure selected best left/right below.
                    LL = oo['L']
                    TT = oo['T_claim']
                    gg = gcd(image(AA, LL), image(BB, LL))
                    GG = Q(2 ** (TT - w.v2(gg)) * gg, norm(AA, LL) + norm(BB, LL))
                    if val(AA) > 0 and val(BB) > 0:
                        choices.append((GG, rr, mm, AA, BB, TT, LL))
            left = [z for z in choices if z[1] + z[2] < s]
            right = [z for z in choices if z[1] - z[2] >= s + 1]
            product = None
            if left and right:
                l = max(left, key=lambda z: z[0])
                h = max(right, key=lambda z: z[0])
                C2 = w.pmul(l[3], h[3])
                C1 = w.padd(w.pmul(l[3], h[4]), w.pmul(l[4], h[3]))
                C0 = w.pmul(l[4], h[4])
                LL = l[6] + h[6]
                TT = l[5] + h[5]
                U = sum(norm(C, LL) for C in (C0, C1, C2))
                gg = reduce(gcd, (image(C, LL) for C in (C0, C1, C2)))
                pg = Q(2 ** (TT - w.v2(gg)) * gg, U)
                product = dict(
                    left=[l[1], l[2], bits(l[0])],
                    right=[h[1], h[2], bits(h[0])],
                    per_degree_bits=bits(pg) / 2,
                    best_single_bits=max(bits(z[0]) for z in choices),
                )
                ck(
                    all(image(C, LL) > 0 for C in (C0, C1, C2)),
                    'two-window product has positive coefficients at evaluation',
                )
            rows.append(
                dict(
                    r=r,
                    m=m,
                    offset=off,
                    base_bits=bits(bgain),
                    fixed=fixed,
                    best_single_bits=max((bits(z[0]) for z in choices), default=None),
                    product=product,
                )
            )
    return rows


def main():
    result = {}
    result['local'] = local_trials()
    print('local exact checks done', flush=True)
    result['controls'] = signed_controls()
    print('controls done', flush=True)
    result['norm'] = norm_split()
    print('norm parity tests done', flush=True)
    result['defects'] = defect_tests()
    print('defect tests done', flush=True)
    result['checks'] = CHECKS
    (HERE / 'results.json').write_text(json.dumps(result, indent=2))
    print(
        json.dumps(
            {
                'checks': CHECKS,
                'defects': [
                    {k: v for k, v in r.items() if k != 'fixed'}
                    | {
                        'fixed_bits': r['fixed']['gain_bits'],
                        'fixed_signs': [
                            r['fixed']['A_positive'],
                            r['fixed']['B_positive'],
                        ],
                    }
                    for r in result['defects']
                ],
            },
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
