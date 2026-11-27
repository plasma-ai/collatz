"""Replay complete finite coefficient modules, including all source residuals."""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
from flint import fmpz_mat
from model import need, compose, vp, lg, congruence_lattice, congruence_mod


def test(record, rho, rows, banks, d, z, scales):
    label, m, n, E, q = (record[k] for k in ('label', 'm', 'n', 'E', 'q'))
    L = m + n + 1
    rows = rows[:L]
    need(len(rows) == L, 'exact arithmetic obligation')
    P, K = ([0], [0])
    for D, A, k in rows:
        P.append(P[-1] + D)
        K.append(K[-1] + k)
    f = [
        F(q**d * A * 2 ** K[i], q ** P[i + 1]) / z**i
        for i, (D, A, k) in enumerate(rows)
    ]
    pp, C, kk = compose(q, rows)
    need(
        sum((f[i] * z**i for i in range(L)), F()) == q**d * F(C, q**pp),
        'exact arithmetic obligation',
    )
    need(
        kk >= E and all((vp(s * z**j, 2) >= 0 for j, s in enumerate(scales))),
        'exact arithmetic obligation',
    )
    B = fmpz_mat([[int(i == j) for j in range(n + 1)] for i in range(n + 1)])
    conditions = []
    for k in range(m + 1, L + n):
        coeff = [scales[j] * f[k - j] if 0 <= k - j < L else F() for j in range(n + 1)]
        v = min((vp(x, 2) for x in coeff if x))
        bits = E - vp(z, 2) * k - v
        if bits <= 0:
            continue
        small = [x / F(2) ** v for x in coeff]
        den = reduce(lcm, (x.denominator for x in small), 1)
        ints = [int(x * den) for x in small]
        need(den % 2, 'exact arithmetic obligation')
        B = congruence_lattice(B, ints, bits)
        conditions.append((ints, bits))
    weights = [scales[j] * z**j for j in range(n + 1)]
    ac = [q**d * x for x in weights]
    bc = [
        weights[j] * sum((f[i] * z**i for i in range(m - j + 1)), F())
        for j in range(n + 1)
    ]
    den = reduce(lcm, (x.denominator for x in ac + bc), 1)
    ac = [int(den * x) for x in ac]
    bc = [int(den * x) for x in bc]
    G = min((vp(x, q) for x in ac if x))
    need(G >= 0, 'exact arithmetic obligation')
    mod = q**G
    BC = congruence_mod(B, bc, mod) if G else B

    out = dict(
        label=label,
        q=q,
        m=m,
        n=n,
        E=E,
        K=kk,
        G=G,
        source_bits=rho.bit_length(),
        f1=str(f[1]),
        raw_head=int(B.hnf()[0, 0]),
        spectra={},
    )
    for key, mat in [('binary', B), ('full_contact', BC)]:
        rr = [[int(x) for x in witness['coeffs']] for witness in record['spectra'][key]]
        need(
            fmpz_mat(rr).hnf() == mat.hnf(),
            'retained vectors span the entire exact module',
        )
        cases = []
        for a, witness in zip(rr, record['spectra'][key]):
            need(
                all(
                    (
                        sum((x * y for x, y in zip(a, ints))) % 2**bits == 0
                        for ints, bits in conditions
                    )
                ),
                'exact arithmetic obligation',
            )
            Ar = sum((x * y for x, y in zip(a, ac)))
            Br = sum((x * y for x, y in zip(a, bc)))
            if key == 'full_contact':
                need(Ar % mod == Br % mod == 0, 'exact arithmetic obligation')
            g = gcd(Ar, Br)
            if g:
                A, Bb = (Ar // g, Br // g)
                v = vp(g, 2)
                Q = sum((x * y for x, y in zip(a, weights)), F())
                Pv = F(Br, den)
                end = F(den, g) * Q * F(q**d, q**pp) * 2**kk * banks[L]
                res = F(den, g) * (Q * q**d * F(C, q**pp) - Pv)
                need(A * rho + Bb == end - res, 'exact arithmetic obligation')
                need(
                    vp(end, 2) >= E - v and vp(res, 2) >= E - v,
                    'exact arithmetic obligation',
                )
                if A * rho + Bb:
                    need(
                        F(2) ** (E - v) <= max(abs(A), abs(Bb)) * (rho + 1),
                        'exact arithmetic obligation',
                    )
                gain = E - v - log2(max(abs(A), abs(Bb)))
            else:
                A = Bb = 0
                gain = None
            need(
                [str(A), str(Bb), str(g)]
                == [witness['A'], witness['B'], witness['content']],
                'all original denominators and the whole primitive content',
            )
            if label.startswith('nonnative_profile_twin') and A * rho + Bb:
                need(
                    F(2) ** (E - v) <= 8 * max(abs(A), abs(Bb)),
                    'fixed-source gain is at most three',
                )
            W = sum((abs(x) * y for x, y in zip(a, weights)), F())
            cases.append(
                dict(
                    logW=lg(W),
                    gain=gain,
                    nonzero=A * rho + Bb != 0,
                    same_sign=A * Bb > 0,
                    prime_unit=Br % q != 0,
                    coeffs=[str(x) for x in a],
                    A=str(A),
                    B=str(Bb),
                    content=str(g),
                )
            )
        out['spectra'][key] = cases
    print(
        {k: v for k, v in out.items() if k != 'spectra'}
        | {
            'W_ranges': {
                k: [min((x['logW'] for x in v)), max((x['logW'] for x in v))]
                for k, v in out['spectra'].items()
            },
            'best_paid': max(
                (
                    x['gain']
                    for x in out['spectra']['full_contact']
                    if x['gain'] is not None and x['nonzero']
                ),
                default=None,
            ),
        },
        flush=True,
    )
    need(
        all(
            out[k] == record[k]
            for k in ('q', 'm', 'n', 'E', 'K', 'G', 'source_bits', 'raw_head')
        ),
        'declared finite module and unchanged source',
    )
    return out
