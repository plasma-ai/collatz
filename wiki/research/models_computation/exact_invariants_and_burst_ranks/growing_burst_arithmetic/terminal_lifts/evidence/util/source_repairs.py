"""First tests for coherence, cumulative burst drift, and legal residue lifts."""
from __future__ import annotations

from math import log2

from flint import ctx, fmpz_mat

from . import common
from .source_math import matrix_kernel as kernel, need, path, residues_test

ctx.threads = 1


def coherence():
    p, q, c = 243, 128, 115
    y0 = 42320696565383753730142410189463477631
    y, e = path(p, q, c, y0, 20)
    need(len(e) == 20 and y0 % 115 == 106, 'full retained GE path and coset')
    # One unchanged perturbed vector at both scales. It is deliberately
    # NOT claimed to be an orbit; it tests the proposed inverse inference.
    u = y.copy()
    j0 = 5
    delta = -(q**8)
    u[j0] += delta
    need(all(0 < v <= w for v, w in zip(u, y)), 'the source upper bound is preserved')
    defects = [q * u[j + 1] - p * u[j] - c * e[j] for j in range(len(e))]
    need(any(defects), 'the dual certificate is not a path')
    rows = []
    for N in (8, 10):
        b, L = N + 1, 3 * N // 4
        T = fmpz_mat([[e[b + t - i] for i in range(b)] for t in range(L)])
        K = kernel(T)
        source = []
        changed = []
        homogeneous = []
        residual = []
        for a in K:
            s = sum(a[i] * y[b - i] for i in range(b))
            t = sum(a[i] * u[b - i] for i in range(b))
            need(s % q**L == t % q**L == 0, 'both source functionals integral')
            source.append(s // q**L)
            changed.append(t // q**L)
            homogeneous.append(sum(a[i] * p ** (b - i) * q**i for i in range(b)))
            R = sum(a[i] * e[b + L - i] for i in range(b))
            need(
                (p ** (L + 1) * (t // q**L) + c * R) % q == 0,
                'actual next residual alignment',
            )
            residual.append(R)
        rank = fmpz_mat([source, homogeneous, changed]).rank()
        need(
            rank == 3, 'no rational path of this word represents the changed functional'
        )
        rows.append(
            dict(
                N=N,
                L=L,
                rank=rank,
                source=list(map(str, source)),
                perturbed=list(map(str, changed)),
                homogeneous=list(map(str, homogeneous)),
                residual=list(map(str, residual)),
            )
        )
    # The original ordinary lift and every parity guard are also checked.
    x0 = (36 * y0 - 251) // 115
    need(115 * x0 + 251 == 36 * y0 and x0 > 0, 'whole original affine lift')
    x = x0
    bank = odds = clock = 0
    for digit, ynext in zip(e, y[1:]):
        expected = '1101110' if digit else '1110110'
        for bit in map(int, expected):
            need(x % 2 == bit, 'each original GE parity guard')
            x = (3 * x + 1) // 2 if bit else x // 2
            bank = 3 * bank + 2**clock if bit else bank
            odds += bit
            clock += 1
            need(
                2**clock * x == 3**odds * x0 + bank, 'complete original GE affine bank'
            )
        need(115 * x + 251 == 36 * ynext, 'original to normalized endpoint chart')
    return dict(
        y0=str(y0),
        x0=str(x0),
        spike_index=j0,
        delta=str(delta),
        bad_recurrence_indices=[i for i, v in enumerate(defects) if v],
        defects=[str(v) for v in defects],
        original_steps=clock,
        original_final_state=str(x),
        original_final_bank=str(bank),
        scales=rows,
    )


def burst_record(seed, m, c, limit, label):
    n = seed
    if n % 2 == 0:
        raise ValueError('odd source required')
    seen = set()
    A = E = S = B = 0
    H = log2(seed + 1)
    sample = []
    peak = (-1, None)
    for i in range(limit):
        if n in seen:
            break
        seen.add(n)
        before = n
        n, k, e = common.burst(n, m, c)
        # Full original bank, with exact intermediate parities.
        x = before
        for bit in [1] * k + [0] * e:
            need(x % 2 == bit, 'each actual burst valuation')
            x = (m * x + c) // 2 if bit else x // 2
            B = m * B + c * 2**S if bit else B
            A += bit
            E += 1 - bit
            S += 1
            need(2**S * x == m**A * seed + B, 'original affine bank')
        need(x == n, 'complete burst endpoint')
        source_res = (-B * pow(m**A, -1, 2**S)) % (2**S)
        need(seed % (2**S) == source_res, 'exact source binary cylinder')
        endpoint_res = (B * pow(2**S, -1, m**A)) % (m**A)
        need(n % (m**A) == endpoint_res, 'actual endpoint ternary/quinary guard')
        crt = source_res + 2**S * ((seed - source_res) * pow(2**S, -1, m**A) % (m**A))
        need(crt == seed % (2**S * m**A), 'source CRT retains known multiplier residue')
        ratio = (A - H) / E
        if ratio > peak[0]:
            peak = (ratio, i + 1)
        if i + 1 in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000) or i + 1 == limit:
            sample.append(
                dict(
                    r=i + 1,
                    A=A,
                    E=E,
                    S=S,
                    A_minus_H=A - H,
                    ratio=ratio,
                    drift=(log2(m) - 1) * A - E,
                    endpoint_log2=log2(n),
                    source_bits=seed.bit_length(),
                    binary_modulus_bits=S + 1,
                    source_is_least=seed < 2**S,
                    original=str(seed),
                    endpoint=str(n),
                    bank=str(B),
                    source_binary_residue=str(source_res),
                    endpoint_multiplier_residue=str(endpoint_res),
                )
            )
    return dict(
        label=label,
        seed=str(seed),
        m=m,
        c=c,
        bursts=len(seen),
        repeated_endpoint=n in seen,
        max_ratio=peak[0],
        max_ratio_at=peak[1],
        rows=sample,
    )


def drift():
    data = []
    for args in [
        (27, 3, 1, 1000, 'native27'),
        (837799, 3, 1, 1000, 'native837799'),
        (2**20 - 1, 3, 1, 1000, 'Mersenne20'),
        (5, 3, -1, 100, 'negative_carry_cycle5'),
        (17, 3, -1, 100, 'negative_carry_cycle17'),
        (1, 5, 1, 100, 'five_cycle1'),
        (13, 5, 1, 100, 'five_cycle13'),
        (7, 5, 1, 256, 'five_growing_finite_prefix'),
    ]:
        data.append(burst_record(*args))
    for r in (2, 4, 8, 32):
        n, extra = common.short_source(r)
        rec = burst_record(n, 3, 1, 48 + r, f'primitive_short_chain_{r}')
        rec['short_chain'] = extra
        data.append(rec)
    # Exact sign at the proposed coefficient 1.71: 171 odd steps and
    # 100 even steps have expansion, not contraction, for multiplier 3.
    need(3**171 > 2**271, '1.71 lies above the contraction threshold')
    return dict(
        critical=1 / (log2(3) - 1),
        coefficient=1.71,
        strict_sign_3_171_vs_2_271=True,
        records=data,
    )


def residues_table():
    out = []
    for p, q in [(9, 8), (243, 128), (2187, 2048), (3, 2)]:
        c = p - q
        for h in (1, 2, 3, 4):
            mod = q**h
            coeff = [(-c * q**t * pow(p, -t - 1, mod)) % mod for t in range(h)]
            values = []
            for mask in range(2**h):
                digits = [(mask >> j) & 1 for j in range(h)]
                rho = sum(a * b for a, b in zip(coeff, digits)) % mod
                values.append(rho)
            need(
                len(set(values)) == 2**h, 'each finite binary word has its own cylinder'
            )
            # Multilinear coefficients by Boolean Moebius inversion.
            poly = values.copy()
            for j in range(h):
                for mask in range(2**h):
                    if mask & (1 << j):
                        poly[mask] -= poly[mask ^ (1 << j)]
            out.append(
                dict(
                    p=p,
                    q=q,
                    h=h,
                    linear_coeff=coeff,
                    nonlinear=[
                        dict(mask=i, coefficient=v)
                        for i, v in enumerate(poly)
                        if i.bit_count() > 1 and v
                    ],
                    min_residue=min(values),
                    max_residue=max(values),
                )
            )
    return out


def other_chart_first_tests():
    word = list(map(int, '10110001001001011101'))
    out = []
    for p, q, c, coset, blocks in [
        (9, 8, 1, None, ('110', '101')),
        (2187, 2048, 139, (0, 139), ('11110111000', '11110110100')),
    ]:
        B = 0
        for j, e in enumerate(word):
            B = p * B + q**j * e
        mod = q ** len(word)
        y0 = (-c * B * pow(p ** len(word), -1, mod)) % mod
        if coset:
            a, m = coset
            y0 += mod * ((a - y0) * pow(mod, -1, m) % m)
        need(y0 > 3, 'positive chart source')
        y, e = path(p, q, c, y0, len(word))
        need(e == word, 'same complete test word')
        x0 = 2 * y0 - 5 if q == 8 else 128 * (y0 // 139) - 17
        x = x0
        bank = odds = clock = 0
        for digit, ynext in zip(e, y[1:]):
            for bit in map(int, blocks[digit]):
                need(x % 2 == bit, 'all required block guards')
                x = (3 * x + 1) // 2 if bit else x // 2
                bank = 3 * bank + 2**clock if bit else bank
                odds += bit
                clock += 1
                need(2**clock * x == 3**odds * x0 + bank, 'full original block bank')
            need(
                (2 * ynext - 5 if q == 8 else 128 * (ynext // 139) - 17) == x,
                'native chart endpoint',
            )
        r = residues_test(p, q, c, y0, 8, f'guarded_{p}_{q}')
        r.update(y0=str(y0), original=str(x0), steps=clock, bank=str(bank), word=e)
        out.append(r)
    return out
