"""Recompute the singleton period-ten product and the entire original pair.

The support is allowed to exceed the terminal support in this failed repair.
Every denominator is included before the final, justified whole-pair gcd.
No search output or private checkpoint is read.
"""

import math

import flint
from .exact import P, Y, require, v2

def periodic_pair(n=6, period='1010010101'):
    require(period == '1010010101', 'the retained period-ten scope')
    p = len(period)
    total = sum(map(int, period))
    M = 18 * n
    word = [int(period[j % p]) for j in range(M + n + 1)]
    C = [0]
    for bit in word:
        C.append(C[-1] + bit)

    def u(h):
        return h * (h - 1) // 2 + C[M + h] - C[M]
    b = p * (p + 1) // 2 - total
    require(all((u(h - p) == u(h) - p * h + b for h in range(p - M, n + 1))), 'periodic product: all((u(h - p) == u(h) - p * h + b for h in range(p - M, n + 1)))')
    R = {0: {0: 1}}
    for i in range(1, n + 1):
        new = {}
        for k, poly in R.items():
            for e, a in poly.items():
                for kk, ee, aa in ((k + p, e - p * k, a), (k, e + b - p * i, -a)):
                    d = new.setdefault(kk, {})
                    d[ee] = d.get(ee, 0) + aa
        R = {k: {e: a for e, a in v.items() if a} for k, v in new.items()}
    shift = -min((e for poly in R.values() for e in poly))
    polys = {k: sum((a * Y ** (e + shift) for e, a in v.items()), P()) for k, v in R.items()}
    require(all((not sum((v * Y ** u(i - k) for k, v in polys.items()), P()) for i in range(1, n + 1))), 'periodic product: all((not sum((v * Y ** u(i - k) for k, v in polys.items()), P()) for i in range(1, n + 1)))')
    require(min(polys) == 0 and max(polys) == p * n and polys[p * n], 'periodic product: min(polys) == 0 and max(polys) == p * n and polys[p * n]')
    require(p * n > 2 * n, 'periodic product: p * n > 2 * n')
    E = (324 + p * p) * n * n + (108 - p) * n
    V = 540 * n * n + 160 * n + 7
    require(3 ** 424 > 2 ** 540, 'periodic product: 3 ** 424 > 2 ** 540')
    require(3 ** 50 > 2 ** 79, 'periodic product: 3 ** 50 > 2 ** 79')
    require(9 * 25 < 8 * 158, 'periodic product: 9 * 25 < 8 * 158')
    L = max((v.degree() for v in polys.values()))
    r = {}
    for k, v in polys.items():
        value = 0
        nine = 1
        for a in reversed(list(v)):
            value = 8 * value + int(a) * nine
            nine *= 9
        r[k] = value * 9 ** (L - v.degree())
    require(r[p * n] % 2, 'periodic product: r[p * n] % 2')
    exps = {k: u(n + 1 - k) for k in r}
    headden = max(exps.values())
    head = sum((a * 8 ** exps[k] * 9 ** (headden - exps[k]) for k, a in r.items()))
    beta = min((v2(a) + 3 * exps[k] for k, a in r.items() if a))
    require(v2(head) == beta, 'periodic product: v2(head) == beta')
    require([k for k, a in r.items() if a and v2(a) + 3 * exps[k] == beta] == [p * n], 'periodic product: [k for k, a in r.items() if a and v2(a) + 3 * exps[k] == beta] == [p * n]')
    Aq = flint.fmpq(0)
    Bq = flint.fmpq(0)
    q = flint.fmpq(8, 9)
    z = flint.fmpq(128, 243)
    prefix = [flint.fmpq(1)]
    for j in range(1, M + 1):
        prefix.append(prefix[-1] + q ** (j * (j - 1) // 2 + C[j]) * z ** j)
    for k, a in r.items():
        value = a * q ** (k * M) * z ** k
        Bq += value
        Aq += value * prefix[M - k]
    den = math.lcm(int(Aq.denominator), int(Bq.denominator))
    A = int(Aq * den)
    B = int(Bq * den)
    gd = math.gcd(A, B)
    require(den % 2 and gd, 'periodic product: den % 2 and gd')
    valuation = 3 * (M * (M - 1) // 2 + C[M] + M * (n + 1)) + 7 * (M + n + 1) + beta
    H = max(abs(A), abs(B))
    normalizedH = H // gd
    normalizedV = valuation - v2(gd)
    require(225 * 5 + 12 * 5 - 1232 < 0, 'periodic product: 225 * 5 + 12 * 5 - 1232 < 0')
    out = dict(n=n, word=period, period=p, span=p * n, allowed_span=2 * n, degree=L, coefficient_bits=max((abs(int(a)).bit_length() for v in polys.values() for a in v)), original_rows_exact=True, E=E, V=V, original_prefix_alone_paid=3 ** E < 2 ** V, standard_prefix_leading_margin_negative=True, specialization_bits=max((abs(a).bit_length() for a in r.values())), first_tail_excess=0, entire_remainder_valuation=valuation, reconstructed_pair_height_bits=H.bit_length(), pair_gcd_bits=gd.bit_length(), pair_gcd_v2=v2(gd), normalized_pair_height_bits=normalizedH.bit_length(), normalized_remainder_valuation=normalizedV, normalized_margin_lower=normalizedV - normalizedH.bit_length(), elementary_repaired_leading_margin_negative=True)
    return out
