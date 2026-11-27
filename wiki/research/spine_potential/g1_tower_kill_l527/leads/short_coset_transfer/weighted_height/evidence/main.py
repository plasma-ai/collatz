"""Verify retained weighted families, original sources and sparse controls.

The default checks every one of eight exact normalized families, all four
original-source windows, four fixed sparse-control cuts, three cyclic series
and the original seed-seven determinant. It verifies the complete rational
kernel span by exact matrix rank and every used contact/evaluation equation.
Python integer/Fraction and python-flint rank are the only arithmetic tools;
no LLL, numerical optimization or private input is used. Runtime is ordinarily
under a minute. No last-minimum optimality or cofinal theorem is inferred.
Run from the repository root with uv run --no-sync python and this file path.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
from typing import TypedDict

from flint import fmpz_mat

from tools import Checker, evidence_parser


class FamilyAudit(TypedDict):
    """Exact arithmetic invariants of a complete retained family."""

    norm: int
    mapped: int
    S: int
    rank: int
    precision: int | None
    images: list[tuple[int, int]]
    rank_at_one: int


CHECKER = Checker(quiet=True)
CHECKS = 0
HERE = Path(__file__).resolve().parent
OUT = HERE / 'output' / 'results.json'
FAMILIES = json.loads((HERE / 'assets' / 'families.json').read_text())


def check(ok: bool, label: str) -> None:
    """Record an explicit check and stop at the first failure."""
    global CHECKS
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)
    CHECKS += 1


def v2(a: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    check(a != 0, 'nonzero valuation input')
    a = abs(a)
    return (a & -a).bit_length() - 1


def floorlog(q: int | F) -> int:
    """Compute the exact binary logarithm floor of a positive rational."""
    q = F(q)
    check(q > 0, 'positive logarithm input')
    k = q.numerator.bit_length() - q.denominator.bit_length()
    return k if q >= (F(2**k) if k >= 0 else F(1, 2**-k)) else k - 1


def rank2(rows: list[tuple[int, int]]) -> int:
    """Determine the rank of a two-column integer matrix."""
    p = next((r for r in rows if any(r)), None)
    if p is None:
        return 0
    return 2 if any(p[0] * r[1] != p[1] * r[0] for r in rows) else 1


def tape(n: int) -> tuple[list[int], list[int]]:
    """Construct the declared mixed proportional-gap word."""
    ds, gs = [], []
    for j in range(n):
        d = 3 + j // 4
        den = 2 if (j + 2).bit_length() % 2 == 0 else 4
        q, r = divmod(d, den)
        g = q + int(2 * r > den or (2 * r == den and q % 2 == 1))
        ds.append(d)
        gs.append(max(1, g))
    return ds, gs


def series(ds: list[int], gs: list[int], s: int, end: int) -> list[int]:
    """Expand the exact reset series after the selected bank."""
    cs, e, G = [0] * (end + 1), 0, 0
    for j in range(s, len(ds)):
        if j > s:
            e += ds[j]
        if e > end:
            return cs
        cs[e] = ((1 << gs[j]) - 1) << G
        G += gs[j]
    raise ArithmeticError('generated word does not cover series cutoff')


def normalized_family(
    cs: list[int], D: int, L: int, num: int, den: int, family_key: str
) -> tuple[list[list[int]], list[list[int]], int]:
    """Verify that retained normalized rows span the complete rational kernel."""
    w = lambda i: num * i // den
    first = next(i for i in range(L, len(cs)) if cs[i])
    K = max(0, max(w(min(i, L)) - v2(c) for i, c in enumerate(cs[: first + 1]) if c))
    check(
        all(v2(cs[i]) >= min(w(i), w(L)) - K for i in range(len(cs)) if cs[i]),
        'global weight condition on generated support',
    )
    record = FAMILIES[family_key]
    check(
        (record['D'], record['L'], record['num'], record['den'], record['K'])
        == (D, L, num, den, K),
        'retained family parameter domain',
    )
    rows = [[int(v, 16) for v in row] for row in record['rows_hex']]
    check(
        bool(rows) and all(len(row) == 2 * (D + 1) for row in rows),
        'retained full pair dimensions',
    )

    def entry(i: int, j: int) -> int:
        """Return a normalized integral convolution matrix entry."""
        c = cs[i - j] if i >= j else 0
        k = K + 1 + w(j) - w(i)
        if k >= 0:
            return c << k
        check(c % (1 << -k) == 0, 'normalized entry is integral')
        return c >> -k

    T = fmpz_mat([[entry(i, j) for i in range(D + 1, L)] for j in range(D + 1)])
    expected_dimension = D + 1 - T.rank()
    variables = []
    for row in rows:
        check(
            all(v % (1 << (K + 1)) == 0 for v in row[D + 1 :]),
            'actual normalized Q sublattice',
        )
        b = [v >> (K + 1) for v in row[D + 1 :]]
        variables.append(b)
        for i in range(L):
            actual = sum(entry(i, j) * b[j] for j in range(min(i, D) + 1))
            check(
                actual == (row[i] if i <= D else 0),
                'complete normalized P and contact equations',
            )
    check(
        len(rows) == expected_dimension
        and fmpz_mat(variables).rank() == expected_dimension,
        'retained family spans the complete rational kernel',
    )
    actual = [[v << w(i % (D + 1)) for i, v in enumerate(row)] for row in rows]
    return rows, actual, K


def audit_family(
    cs: list[int],
    rows: list[list[int]],
    actual: list[list[int]],
    D: int,
    L: int,
    num: int,
    den: int,
    beta: int = 3,
) -> FamilyAudit:
    """Check every row equation, evaluation and common precision."""
    w = lambda i: num * i // den
    norm = max(abs(a) for r in rows for a in r)
    mapped = max(abs(a) for r in actual for a in r)
    weights = [(1 << (i + w(i))) * beta ** (D - i) for i in range(D + 1)]
    S = sum(weights)
    images, precision = [], None
    support = [(i, c) for i, c in enumerate(cs) if c]
    end = len(cs) - D - 1
    for row, r in zip(rows, actual):
        p, q = r[: D + 1], r[D + 1 :]
        a = sum(p[i] * (1 << i) * beta ** (D - i) for i in range(D + 1))
        b = sum(q[i] * (1 << i) * beta ** (D - i) for i in range(D + 1))
        check(
            a == sum(row[i] * weights[i] for i in range(D + 1)), 'weighted P evaluation'
        )
        check(
            b == sum(row[D + 1 + i] * weights[i] for i in range(D + 1)),
            'weighted Q evaluation',
        )
        check(max(abs(a), abs(b)) <= norm * S, 'direct weighted image bound')
        images.append((a, b))
        err = [0] * end
        for j, qj in enumerate(q):
            for i, c in support:
                if i + j >= end:
                    break
                err[i + j] += qj * c
        for i, pi in enumerate(p):
            err[i] -= pi
        for i in range(L):
            check(err[i] == 0, 'full contact equation')
        vals = [i + v2(c) for i, c in enumerate(err[L:], L) if c]
        if vals:
            e = min(vals)
            check(
                e <= end, 'all ungenerated coefficients are too late to lower precision'
            )
            check(e >= L + w(L), 'proved common precision floor')
            precision = e if precision is None else min(precision, e)
    return {
        'norm': norm,
        'mapped': mapped,
        'S': S,
        'rank': rank2(images),
        'precision': precision,
        'images': images,
        'rank_at_one': rank2([(sum(r[: D + 1]), sum(r[D + 1 :])) for r in actual]),
    }


def run_window(s: int, D: int, L: int, num: int, den: int) -> dict[str, object]:
    """Pay the complete prefix and verify one compatible original source."""
    start = monotonic()
    ds, gs = tape(10 * L)
    cs = series(ds, gs, s, 4 * L)
    rows, actual, K = normalized_family(
        cs, D, L, num, den, f'window_{s}_{D}_{L}_{num}_{den}'
    )
    result = audit_family(cs, rows, actual, D, L, num, den)
    check(result['rank'] == 2, 'correct evaluation rank two at 2/3')
    S = T = E = 0
    for j in range(s):
        E = 3 ** ds[j] * E + ((1 << gs[j]) - 1) * (1 << T)
        S += ds[j]
        T += gs[j] + ds[j + 1]
    C = 1 + F(3 ** ds[s] * (3**S + E), 1 << T)
    e0 = L + num * L // den
    e = result['precision']
    if e is None:
        raise ArithmeticError('window requires a finite nonzero error coefficient')
    direct = F(1 << e0, 1) / (C * result['norm'] * result['S'])
    exact = F(1 << e, 1) / (C * result['norm'] * result['S'])
    old = F(1 << e0, 1) / (C * 3 ** (D + 1) * result['mapped'])
    old_diagonal = F(1 << e0, 1) / (
        C * 3 ** (D + 1) * result['norm'] * (1 << (num * D // den))
    )
    for M in (1, 7, 63728127):
        forms = [
            (1 << T) * a + 3 ** ds[s] * (E + 3**S * M) * b for a, b in result['images']
        ]
        check(any(forms), 'original bank functional not annihilating rank two')
        for W in forms:
            check(
                abs(W) <= (1 << T) * M * C * result['norm'] * result['S'],
                'complete original-source norm',
            )
    # A finite compatible residue is a control, never one infinite source.
    H = T + e
    mod = 1 << H
    total = 0
    exponent = G = 0
    used = 0
    for j in range(len(ds)):
        if j:
            exponent += ds[j]
        if exponent + G >= H:
            break
        total += (((1 << gs[j]) - 1) << (exponent + G)) * pow(3, -exponent, mod)
        G += gs[j]
        used = j + 1
    M = (-pow(3, -ds[0], mod) * total) % mod
    check(M > 0 and M % 2 == 1, 'positive odd finite source residue')
    bank = M
    clock = 0
    for j in range(used):
        if clock + gs[j] + ds[j + 1] >= H:
            break
        z = 3 ** ds[j] * bank + (1 << gs[j]) - 1
        shift = gs[j] + ds[j + 1]
        check(z % (1 << shift) == 0, 'finite source exact reset divisibility')
        bank = z >> shift
        check(bank % 2 == 1 and bank > 0, 'finite source next exact depth')
        clock += shift
    original_forms = [
        (1 << T) * a + 3 ** ds[s] * (E + 3**S * M) * b for a, b in result['images']
    ]
    check(all(W % mod == 0 for W in original_forms), 'full original-source precision')
    check(any(original_forms), 'finite source escaped by rank-two family')
    check(F(M) >= exact, 'finite compatible seed pays sharpened bound')
    check(direct >= old_diagonal, 'direct weighted bound improves diagonal conversion')
    return {
        's': s,
        'D': D,
        'L': L,
        'sigma': f'{num}/{den}',
        'K': K,
        'rows': len(rows),
        'rank': result['rank'],
        'rank_at_one': result['rank_at_one'],
        'normalized_bits': result['norm'].bit_length(),
        'mapped_bits': result['mapped'].bit_length(),
        'precision_floor': e0,
        'precision': e,
        'paid_floor_log2': floorlog(direct),
        'paid_exact_log2': floorlog(exact),
        'old_mapped_floor_log2': floorlog(old),
        'improvement_over_actual_mapped_log2': floorlog(direct / old),
        'improvement_over_diagonal_log2': floorlog(direct / old_diagonal),
        'finite_source_bits': M.bit_length(),
        'finite_source_precision': H,
        'exact_paid_floor': [hex(direct.numerator), hex(direct.denominator)],
        'seconds': round(monotonic() - start, 3),
    }


def weight_sums() -> list[dict[str, object]]:
    """Check exact block formulas for all declared weighted sums."""
    out = []
    for p, q in ((1, 4), (1, 2), (3, 4), (3, 2)):
        beta = 5 if (p, q) == (3, 2) else 3
        R = F(1 << (p + q), beta**q)
        U = sum(F(1 << (i + p * i // q), beta**i) for i in range(q))
        for D in (0, 1, 4, 17, 64, 239):
            exact = sum(F(1 << (i + p * i // q), beta**i) for i in range(D + 1))
            m, r = divmod(D + 1, q)
            partial = sum(F(1 << (i + p * i // q), beta**i) for i in range(r))
            block = U * (1 - R**m) / (1 - R) + R**m * partial
            check(block == exact, 'exact period-block weighted geometric sum')
            if R < 1:
                check(exact <= U / (1 - R), 'uniform weighted evaluation sum')
        out.append(
            {
                'sigma': f'{p}/{q}',
                'beta': beta,
                'ratio': str(R),
                'full_block': str(U),
                'infinite_bound': str(U / (1 - R)) if R < 1 else None,
            }
        )
    return out


def cycles() -> list[dict[str, object]]:
    """Retain cyclic roots for three maps and reconstruct the seed-seven root."""
    out = []
    for name, d, g, beta, bank_value in [
        ('plus', 1, 1, 3, -3),
        ('minus', 2, 1, 3, 9),
        ('five', 2, 3, 5, -25),
    ]:
        D, L = 12, 22
        cs = [
            ((1 << g) - 1) << (g * (i // d)) if i % d == 0 else 0
            for i in range(4 * L + 1)
        ]
        w = lambda i, g=g, d=d: g * i // d
        scale = 1 << (1 + w(D))
        actual = []
        for j in range(D - d + 1):
            p = [0] * (D + 1)
            q = [0] * (D + 1)
            p[j] = scale * ((1 << g) - 1)
            q[j] = scale
            q[j + d] = -scale * (1 << g)
            actual.append(p + q)
        rows = []
        for pair in actual:
            check(
                all(v % (1 << w(i % (D + 1))) == 0 for i, v in enumerate(pair)),
                'explicit cyclic family has integral normalized coefficients',
            )
            rows.append([v >> w(i % (D + 1)) for i, v in enumerate(pair)])
        K = 0
        a = audit_family(cs, rows, actual, D, L, g, d, beta)
        check(a['rank'] == 1, 'cyclic control has rank one at actual point')
        check(
            all(bank_value * B == A for A, B in a['images']),
            'cyclic control preserves actual bank root',
        )
        check(a['precision'] is None, 'cyclic pair is exact in generated error range')
        out.append(
            {
                'name': name,
                'rank': a['rank'],
                'value': bank_value,
                'rows': len(rows),
                'K': K,
            }
        )
    # Reconstruct the source-seven affine banks from the actual parity word.
    word = [int(v) for v in '111010010001010']
    powers, carries = [1], [0]
    x = 7
    for t, bit in enumerate(word):
        check(x % 2 == bit, 'source seven follows the exact parity prefix')
        x = (3 * x + 1) // 2 if bit else x // 2
        powers.append(powers[-1] * 3**bit)
        carries.append(3**bit * carries[-1] + bit * (1 << t))
    anchors = ((0, 3), (4, 1), (7, 1), (11, 1))
    banks = [
        (F(powers[t], 1 << (t + d)), F(carries[t] + (1 << t), 1 << (t + d)))
        for t, d in anchors
    ]
    vector = (629, -963, 295, 195)
    scales = (9, 1, 1, 1)
    tolls = (1, 3, 7, 1)
    check(
        sum(v * t for v, t in zip(vector, tolls)) == 0,
        'source-seven carry cancellation',
    )
    A, B = [
        sum(v * s * bank[i] for v, s, bank in zip(vector, scales, banks))
        for i in (0, 1)
    ]
    check(
        (F(9, 4096), F(-63, 4096)) == (A, B),
        'reconstructed original-source determinant coefficients',
    )
    check(
        7 * A + B == 0 and A != 0,
        'source-seven root and nonzero determinant polynomial',
    )
    return out


def sparse_rational_control() -> list[dict[str, object]]:
    """Check exact sparse rational values and their paid escaping directions."""
    """Increasing zero gaps and subexponential normalized digits still allow roots."""
    out = []
    for D in (16, 32, 64, 96):
        L = 19 * D // 10 + 1
        cs = [0] * (4 * L + 1)
        u = -7
        B = 0
        j = 0
        while len(cs) > 2 * B:
            gap = j + 1
            digit = u % (1 << (3 * gap))
            check(0 <= digit < (1 << (3 * gap)), 'bounded sparse block digit')
            cs[2 * B] = digit << B
            nxt = 9**gap * (u - digit) // (1 << (3 * gap))
            check(u == digit + F(8, 9) ** gap * nxt, 'exact rational block carry')
            check(nxt < 0, 'negative integer sparse carry')
            u = nxt
            B += gap
            j += 1
        check(
            cs[0] == 1 and cs[2] == 110,
            'sparse control differs from reset coefficient rule',
        )
        rows, actual, K = normalized_family(cs, D, L, 1, 2, f'sparse_{D}_{L}')
        check(K == 0, 'sparse control global valuation normalization')
        result = audit_family(cs, rows, actual, D, L, 1, 2)
        e = result['precision']
        if e is None:
            raise ArithmeticError(
                'sparse control requires a finite nonzero error coefficient'
            )
        threshold = F(1 << e, 8 * result['S'])
        outside = []
        roots = 0
        short_roots = 0
        for row, (a, b) in zip(rows, result['images']):
            z = a + 7 * b
            norm = max(abs(v) for v in row)
            check(z % (1 << e) == 0, 'sparse rational-bank common precision')
            check(
                abs(z) <= 8 * norm * result['S'], 'sparse rational-bank weighted height'
            )
            if z:
                check(F(norm) >= threshold, 'necessary large escaping direction')
                outside.append(norm)
            else:
                roots += 1
                short_roots += int(F(norm) < threshold)
            if F(norm) < threshold:
                check(z == 0, 'every sufficiently short vector retains actual root')
        if result['rank'] == 2:
            check(bool(outside), 'full rank supplies only a paid escaping vector')
        out.append(
            {
                'D': D,
                'L': L,
                'rank': result['rank'],
                'rows': len(rows),
                'normalized_bits': result['norm'].bit_length(),
                'precision': e,
                'necessary_escape_log2': floorlog(threshold),
                'root_rows': roots,
                'short_root_rows': short_roots,
                'minimum_returned_escape_bits': min(outside).bit_length()
                if outside
                else None,
            }
        )
    return out


def main() -> int:
    """Run every retained family and every declared arithmetic control."""
    evidence_parser('Verify direct weighted source height.', quick=False).parse_args()
    expected = {
        f'window_{s}_{D}_{L}_{p}_{q}'
        for s, D, L, p, q in (
            (14, 64, 122, 1, 4),
            (30, 48, 87, 1, 2),
            (30, 96, 173, 1, 2),
            (30, 239, 455, 1, 2),
        )
    }
    expected |= {f'sparse_{D}_{19 * D // 10 + 1}' for D in (16, 32, 64, 96)}
    check(set(FAMILIES) == expected, 'complete eight-family input domain')
    data = {
        'weight_sums': weight_sums(),
        'cycles': cycles(),
        'sparse_control': sparse_rational_control(),
        'windows': [],
    }
    print(json.dumps({'sparse_control': data['sparse_control']}), flush=True)
    for args in (
        (14, 64, 122, 1, 4),
        (30, 48, 87, 1, 2),
        (30, 96, 173, 1, 2),
        (30, 239, 455, 1, 2),
    ):
        result = run_window(*args)
        expected_table = {
            (14, 64): (16, 17, 1),
            (30, 48): (-32, -30, -54),
            (30, 96): (2, 4, -44),
            (30, 239): (127, 130, 10),
        }
        check(
            (
                result['paid_floor_log2'],
                result['paid_exact_log2'],
                result['old_mapped_floor_log2'],
            )
            == expected_table[(result['s'], result['D'])],
            'exact paid window table',
        )
        data['windows'].append(result)
        print(
            json.dumps({k: v for k, v in result.items() if not k.startswith('exact_')}),
            flush=True,
        )
    expected_sparse = {
        16: (2, 71, 15),
        32: (2, 137, 34),
        64: (2, 256, 75),
        96: (2, 276, 115),
    }
    for row in data['sparse_control']:
        check(
            (row['rank'], row['normalized_bits'], row['necessary_escape_log2'])
            == expected_sparse[row['D']],
            'exact sparse-control table',
        )
    data['checks'] = CHECKS
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2) + '\n')
    print(f'{CHECKS} explicit checks passed; {OUT.name}', flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
