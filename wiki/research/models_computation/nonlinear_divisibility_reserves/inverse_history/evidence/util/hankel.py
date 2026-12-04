"""Exact arithmetic evidence for hankel."""

from pathlib import Path
from tools import Checker


def check(outdir: Path) -> None:
    """Replay exact native arithmetic; finite tests do not prove a global floor."""
    checker = Checker(quiet=True)

    def _require(ok: bool, name: str) -> None:
        if not checker.check(name, ok):
            raise ValueError(name)

    from itertools import product
    from pathlib import Path
    from fractions import Fraction
    import json, math

    P, Q = (243, 128)
    OUT = outdir

    def det(A):
        A = [list(row) for row in A]
        n = len(A)
        if n == 0:
            return 1
        old = 1
        sign = 1
        for k in range(n - 1):
            if A[k][k] == 0:
                for j in range(k + 1, n):
                    if A[j][k]:
                        A[k], A[j] = (A[j], A[k])
                        sign = -sign
                        break
                else:
                    return 0
            pivot = A[k][k]
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    z = A[i][j] * pivot - A[i][k] * A[k][j]
                    _require(z % old == 0, 'z % old == 0')
                    A[i][j] = z // old
                A[i][k] = 0
            old = pivot
        return sign * A[-1][-1]

    def mul(x, y, k, poly):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x >> k:
                x ^= poly
        return z

    def trace(x, k, poly):
        z = 0
        for j in range(k):
            z ^= x
            x = mul(x, x, k, poly)
        _require(z in (0, 1), 'z in (0, 1)')
        return z

    def msequence(k, poly):
        x = 1
        seen = []
        for j in range(2**k - 1):
            _require(x not in seen, 'x not in seen')
            seen.append(x)
            x = mul(x, 2, k, poly)
        _require(
            x == 1 and set(seen) == set(range(1, 2**k)),
            'x == 1 and set(seen) == set(range(1, 2 ** k))',
        )
        eps = [trace(x, k, poly) for x in seen]
        return eps

    def literal(eps):
        ds = [9 - e for e in eps]
        C = 0
        den = power = 1
        for d in ds:
            C = P * C + d * den
            power *= P
            den *= Q
        root = C * pow(power, -1, den) % den
        _require(root > 0, 'root > 0')
        t = root
        ts = [t]
        Ms = []
        for d in ds:
            _require((P * t - d) % Q == 0, '(P * t - d) % Q == 0')
            nxt = (P * t - d) // Q
            M = (115 * t - d) // Q
            _require(Q * M == 115 * t - d, 'Q * M == 115 * t - d')
            Ms.append(M)
            ts.append(nxt)
            n = 36 * t - 5
            for b in '1101110' if d == 8 else '1110110':
                _require(n > 1 and n % 2 == int(b), 'n > 1 and n % 2 == int(b)')
                n = (3 * n + 1) // 2 if n % 2 else n // 2
            _require(n == 36 * nxt - 5, 'n == 36 * nxt - 5')
            t = nxt
        for j in range(len(Ms) - 1):
            _require(
                Q * Ms[j + 1] - P * Ms[j] == eps[j + 1] - eps[j],
                'Q * Ms[j + 1] - P * Ms[j] == eps[j + 1] - eps[j]',
            )
        return (root, ts, Ms)

    identities = []
    for n in range(2, 7):
        eps = tuple(((j * j + 3 * j + 5) // 3 % 2 for j in range(2 * n)))
        root, ts, ms = literal(eps)
        H = [[ms[i + j] for j in range(n)] for i in range(n)]
        delta = [eps[j + 1] - eps[j] for j in range(len(eps) - 1)]
        V = [[ms[i]] + [delta[i + j - 1] for j in range(1, n)] for i in range(n)]
        dh, dv = (det(H), det(V))
        _require(dv == Q ** (n - 1) * dh, 'dv == Q ** (n - 1) * dh')
        identities.append(
            {
                'size': n,
                'root_bits': root.bit_length(),
                'determinant': dh,
                'eliminated_determinant': dv,
            }
        )
    families = []
    for k, poly in [(2, 7), (3, 11), (4, 19), (5, 37), (7, 131)]:
        eps = msequence(k, poly)
        N = len(eps)
        _require(sum(eps) == (N + 1) // 2, 'sum(eps) == (N + 1) // 2')
        for s in range(1, N):
            _require(
                sum((eps[j] * eps[(j + s) % N] for j in range(N))) == (N + 1) // 4,
                'sum((eps[j] * eps[(j + s) % N] for j in range(N))) == (N + 1) // 4',
            )
        delta = [eps[(j + 1) % N] - eps[j] for j in range(N)]
        H = [[delta[(i + j) % N] for j in range(N - 1)] for i in range(N - 1)]
        actual = abs(det(H))
        expected = ((N + 1) // 4) ** ((N - 1) // 2)
        _require(actual == expected, 'actual == expected')
        word = tuple((eps[j % N] for j in range(2 * N)))
        root, _, _ = literal(word)
        families.append(
            {
                'degree': k,
                'period': N,
                'minor_size': N - 1,
                'minor_abs': actual,
                'minor_bits': actual.bit_length(),
                'literal_length': len(word),
                'literal_source': root,
                'source_bits': root.bit_length(),
            }
        )

    def factor_ratio_ge_one(m):
        return (m + 1) ** (m + 1) * P * P >= m**m * Q**4

    lo, hi = (1, 4096)
    _require(factor_ratio_ge_one(hi), 'factor_ratio_ge_one(hi)')
    while lo < hi:
        mid = (lo + hi) // 2
        if factor_ratio_ge_one(mid):
            hi = mid
        else:
            lo = mid + 1
    opt = lo
    _require(
        not factor_ratio_ge_one(opt - 1) and factor_ratio_ge_one(opt),
        'not factor_ratio_ge_one(opt - 1) and factor_ratio_ge_one(opt)',
    )
    num = opt**opt * P ** (2 * opt - 2)
    den = Q ** (4 * opt - 4)
    threshold = max(0, (den.bit_length() - num.bit_length()) // 2)
    while num << 2 * threshold < den:
        threshold += 1
    _require(
        threshold == 0 or num << 2 * threshold - 2 < den,
        'threshold == 0 or num << 2 * threshold - 2 < den',
    )
    res = {
        'column_identities': identities,
        'msequence_minors': families,
        'hadamard_factor_minimum_order': opt,
        'hadamard_cannot_force_zero_when_M0_at_least_power2': threshold,
        'analytic_bound': '|det H_m| <= sqrt(m) (M_0+1/115) lambda^(m-1) (sqrt(m)/128)^(m-1)',
        'failure': 'difference Hankel minors have size ((N+1)/4)^((N-1)/2) for arbitrarily large N=2^k-1',
    }
    (OUT / 'hankel.json').write_text(json.dumps(res, indent=2) + '\n')
    print(
        json.dumps(
            {
                'column_identity_sizes': [x['size'] for x in identities],
                'hadamard_min_order': opt,
                'hadamard_M0_limit_power2': threshold,
                'families': [
                    {
                        k: v
                        for k, v in x.items()
                        if k not in ('minor_abs', 'literal_source')
                    }
                    for x in families
                ],
            },
            indent=2,
        )
    )
    if checker.finish():
        raise ValueError('failed exact checks')
