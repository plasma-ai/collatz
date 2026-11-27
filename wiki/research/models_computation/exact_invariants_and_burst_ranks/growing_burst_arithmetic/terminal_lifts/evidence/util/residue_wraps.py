"""Exact quotient carries and high-precision wrap-dual collapse.

Every literal word retains its binary admission. The high-precision test on
the genuine fixed ceiling source is separate from finite native cylinders.
"""
from __future__ import annotations

from itertools import product

from flint import fmpz_mat

from .source_math import matrix_kernel as kernel, need, path


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def residue(p, q, h, word):
    modulus = q**h
    alpha = [(-(p - q) * q**t * pow(p, -t - 1, modulus)) % modulus for t in range(h)]
    lifted = sum(alpha[t] * word[t] for t in range(h))
    return lifted % modulus, lifted // modulus, alpha


def automata():
    records = []
    for p, q in ((9, 8), (243, 128), (2187, 2048), (3, 2)):
        for h in range(1, 7):
            values = {}
            for word in product((0, 1), repeat=h + 1):
                r, w, alpha = residue(p, q, h, word)
                rn, wn, _ = residue(p, q, h, word[1:])
                v = p * r + (p - q) * word[0] - q * rn
                need(
                    v % q**h == 0,
                    'quotient carry is integral for the complete literal word',
                )
                a = v // q**h
                need(-q < a < p and 0 <= w < h, 'exact carry and wrap ranges')
                values.setdefault(a, ''.join(map(str, word)))
            records.append(
                dict(
                    p=p,
                    q=q,
                    h=h,
                    alphabet=sorted(values),
                    witnesses={str(a): w for a, w in values.items()},
                    binary_chart_closed=set(values) <= {0, p - q},
                )
            )
    return records


def identity(p, q, y0, N, h_values, name):
    b, L = N + 1, 3 * N // 4
    y, e = path(p, q, p - q, y0, b + L + 3)
    need(len(e) >= b + L, 'complete source prefix')
    T = [[e[b + t - i] for i in range(b)] for t in range(L)]
    K = kernel(fmpz_mat(T))
    source = [dot(a, [y[b - i] for i in range(b)]) // q**L for a in K]
    need(
        all(
            dot(a, [y[b - i] for i in range(b)]) == q**L * f for a, f in zip(K, source)
        ),
        'source conductor',
    )
    records = []
    high_wrap = []
    for h in h_values:
        need(1 <= h <= L, 'all residue digits already lie in charged windows')
        quotient = []
        wraps = []
        rho = []
        for i in range(b):
            j = b - i
            r, w, alpha = residue(p, q, h, e[j : j + h])
            need(r == y[j] % q**h, 'actual least residue at this unchanged source')
            quotient.append(y[j] // q**h)
            wraps.append(w)
            rho.append(r)
        qvals = [dot(a, quotient) for a in K]
        wvals = [dot(a, wraps) for a in K]
        need(
            all(v - u == q ** (L - h) * f for v, u, f in zip(qvals, wvals, source)),
            'whole quotient-minus-wrap dual equals the source dual',
        )
        high = not any(quotient)
        if high:
            need(
                all(-u == q ** (L - h) * f for u, f in zip(wvals, source)),
                'high-precision wrap is the same source ray',
            )
            high_wrap.append(wraps)
        records.append(
            dict(
                h=h,
                source_values_fit_below_modulus=high,
                quotient=list(map(str, quotient)),
                wraps=wraps,
                source_functional=list(map(str, source)),
                quotient_values=list(map(str, qvals)),
                wrap_values=list(map(str, wvals)),
                rank_added_by_wrap=fmpz_mat(T + [wraps]).rank() - fmpz_mat(T).rank(),
            )
        )
    shifted_high = []
    shifted_records = []
    for h in h_values:
        for t in range(L - h + 1):
            quotients = []
            wraps = []
            for i in range(b):
                j = b + t - i
                r, w, _ = residue(p, q, h, e[j : j + h])
                need(r == y[j] % q**h, 'shifted literal residue agrees with source')
                quotients.append(y[j] // q**h)
                wraps.append(w)
            vals = [dot(a, quotients) - dot(a, wraps) for a in K]
            factor = p**t * q ** (L - h - t)
            need(
                all(v == factor * f for v, f in zip(vals, source)),
                'all shifted source dual identities',
            )
            if not any(quotients):
                shifted_high.append(wraps)
                shifted_records.append(dict(h=h, t=t, factor=str(factor), wraps=wraps))
    rank_added = fmpz_mat(T + shifted_high).rank() - fmpz_mat(T).rank()
    need(
        rank_added <= 1, 'all high-precision wrap rows add at most one common direction'
    )
    if shifted_high and any(source):
        need(rank_added == 1, 'nonzero source ray is the only added direction')
    return dict(
        name=name,
        p=p,
        q=q,
        y0=str(y0),
        N=N,
        L=L,
        rank_added_by_all_high_wraps=rank_added,
        levels=records,
        all_shifted_high=shifted_records,
        basis=[list(map(str, a)) for a in K],
    )


def ge_zero_quotient():
    p, q, y0 = 243, 128, 42320696565383753730142410189463477631
    y, e = path(p, q, p - q, y0, 20)
    h = 18
    need(y0 % 115 == 106 and len(e) == 20, 'proper GE coset and literal prefix')
    z = [v // q**h for v in y[:3]]
    need(z == [0, 0, 1], 'zero quotient starts growing on this actual guarded source')
    carries = []
    for j in range(2):
        r, w, _ = residue(p, q, h, e[j : j + h])
        rn, wn, _ = residue(p, q, h, e[j + 1 : j + h + 1])
        carry = (p * r + (p - q) * e[j] - q * rn) // q**h
        need(q * z[j + 1] == p * z[j] + carry, 'actual quotient recurrence')
        carries.append(carry)
    need(
        carries == [0, 128] and 128 not in (0, 115),
        'quotient destroys native binary carry closure',
    )
    # Replay every ordinary parity and the complete affine original bank.
    x0 = (36 * y0 - 251) // 115
    need(115 * x0 + 251 == 36 * y0, 'whole source normalization')
    x = x0
    B = S = clock = 0
    for digit, ynext in zip(e, y[1:]):
        for bit in map(int, ('1110110', '1101110')[digit]):
            need(x % 2 == bit, 'all original GE parity guards')
            x = (3 * x + 1) // 2 if bit else x // 2
            B = 3 * B + 2**clock if bit else B
            S += bit
            clock += 1
            need(2**clock * x == 3**S * x0 + B, 'whole original source bank')
        need(115 * x + 251 == 36 * ynext, 'every chart endpoint')
    return dict(
        y0=str(y0),
        x0=str(x0),
        h=h,
        quotient=z,
        carries=carries,
        word=e,
        ordinary_steps=clock,
        final_original_bank=str(B),
        final_original_state=str(x),
    )
