"""Finite checks of the square-band proof and its map controls."""

from flint import fmpz_mat

from .checks import require
from .words import affine, choice, square_word, valuation


def boundary_cases():
    counts = {}
    for a, b in ((3, 1), (3, -1), (5, 1)):
        for D in range(9, 109):
            low, high = square_word(D, 0), square_word(D, 1)
            A, B, q = affine(low, a, b)
            Ah, Bh, qh = affine(high, a, b)
            require((Ah, qh) == (A, q), 'equal future multiplier')
            require(Bh - B == b * a**(4 * D + 6) * 2**(2 * D + 2),
                    'exact middle-swap difference')
            for bit in (0, 1):
                previous = square_word(D - 1, bit)
                Ap, Bp, qp = affine(previous, a, b)
                jump = len(low) - len(previous) - 7
                require(jump in (0, 6), 'padding difference')
                nu = (2 if a == 3 else 0) if jump else 2 * D + 2
                require(valuation((A - q) * Bp + B * qp, a) == nu,
                        'backward carry valuation')
                residue = (-Bp * pow(Ap, -1, qp)) % qp
                for lift in (0, 1, 7):
                    seed = residue + lift * qp
                    x, remainder = divmod(Ap * seed + Bp, qp)
                    require(remainder == 0, 'ordinary finite-history realizer')
                    require(valuation((A - q) * x + B, a) == nu,
                            'boundary valuation on finite lifts')
                key = f'{a},{b},jump={jump}'
                counts[key] = counts.get(key, 0) + 1
    require(sum(counts.values()) == 600, 'all boundary cases covered')
    return counts


def macro_cases():
    results = []
    for m in (1, 2, 4, 8, 16, 31):
        D, r = m + 8, 2 * m + 1
        p = 3 * r // 5
        N, M = p + 1, r - p - 1
        require(M <= 2 * (N - M), 'pigeonhole dimension inequality')
        require(32 * (m + 1)**3 < 3**(2 * D + 4),
                'coefficient valuation gap')
        for kind in ('constant', 'thue_morse', 'mixed', 'period30'):
            bits = [choice(j, kind) for j in range(m * m, (m + 1)**2)]
            rows = [[bits[k - j] for j in range(N)]
                    for k in range(p + 1, r)]
            transpose = fmpz_mat(rows).transpose()
            hnf, transform = transpose.hnf(transform=True)
            require(hnf == transform * transpose and abs(int(transform.det())) == 1,
                    'unimodular macro HNF transform')
            basis = [[int(transform[i, j]) for j in range(N)]
                     for i in range(N) if all(hnf[i, j] == 0 for j in range(M))]
            require(len(basis) == N - transpose.rank(), 'full macro kernel')
            before = fmpz_mat(basis)
            after, shortening = before.lll(transform=True)
            require(after == shortening * before and abs(int(shortening.det())) == 1,
                    'unimodular macro shortening')
            qs = next(([int(c) for c in row] for row in after.tolist()
                       if max(map(abs, row)) <= 4 * N * N), None)
            require(qs is not None, 'a small macro vector found')
            require(all(sum(qs[j] * bits[k - j] for j in range(N)) == 0
                        for k in range(p + 1, r)), 'macro coefficient cancellation')
            ps = [sum(qs[j] * bits[k - j] for j in range(k + 1))
                  for k in range(N)]
            require(max(map(abs, ps)) <= 4 * N**3, 'product height bound')
            low, high = square_word(D, 0), square_word(D, 1)
            A, B, q = affine(low)
            delta = affine(high)[1] - B
            Qh = sum(qs[j] * q**j * A**(p - j) for j in range(N))
            Ph = sum(ps[j] * q**j * A**(p - j) for j in range(N))
            K = A - q
            C, E = A * K * Qh, A * B * Qh + K * delta * Ph
            previous = square_word(D - 1, choice(m * m - 1, kind))
            band = [v for bit in bits for v in (high if bit else low)]
            At, Bt, qt = affine(previous + band)
            seed = (-Bt * pow(At, -1, qt)) % qt
            if seed == 0:
                seed += qt
            Ap, Bp, qp = affine(previous)
            x, remainder = divmod(Ap * seed + Bp, qp)
            require(remainder == 0, 'complete positive band realization')
            nu = 2 if len(low) - len(previous) - 7 else 2 * D + 2
            require(valuation(K * x + B, 3) == nu, 'band-boundary valuation')
            value = C * x + E
            require(value != 0, 'same-source macro nonvanishing')
            require(value % q**r == 0, 'same-source macro divisibility')
            require((C * Ap * seed + C * Bp + E * qp) % (qp * q**r) == 0,
                    'original-source pullback divisibility')
            if Ph:
                require(valuation(A * Qh * (K * x + B), 3)
                        != valuation(K * delta * Ph, 3),
                        'separated ternary valuations')
            results.append({'m': m, 'kind': kind, 'Q_max': max(map(abs, qs)),
                            'P_max': max(map(abs, ps)), 'nu': nu,
                            'Q_at_one': sum(qs), 'seed_bits': seed.bit_length()})
    A, B, q = affine([1, 1, 0], 3, -1)
    require((A - q) * 5 + B == 0, 'signed 110 cycle survives')
    require(len(results) == 24, 'all macro cases covered')
    require(any(row['Q_at_one'] == 0 for row in results), 'degenerate selector covered')
    return results
