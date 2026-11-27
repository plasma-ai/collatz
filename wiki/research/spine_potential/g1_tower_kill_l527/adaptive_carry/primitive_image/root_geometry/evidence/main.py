"""Check seven source-norm polygons, four full normal cuts and six strips.

Exact Python integer/Fraction arithmetic. Canonical row inputs remain with
normal_cut_selection/evidence/assets. Every used row and source is checked;
no cached success, optimizer or private file is read. The default covers all
declared cases, ordinarily in a few seconds. This finite replay proves no
cofinal arithmetic supplier. Run from the repository root with uv run --no-sync
python followed by this file's repository-relative path.
"""

from __future__ import annotations

import gzip
import json
from collections.abc import Callable
from fractions import Fraction as F
from functools import cmp_to_key
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

Vector = tuple[int | F, int | F]

ROOT = next(
    p
    for p in Path(__file__).resolve().parents
    if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir()
)
ASSETS = (
    ROOT
    / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence/assets'
)
OUT = Path(__file__).resolve().parent / 'output' / 'results.json'
CHECKER = Checker(quiet=True)
CHECKS = 0


def check(ok: bool, label: str) -> None:
    """Record an explicit check and stop at the first failed premise."""
    global CHECKS
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)
    CHECKS += 1


def det(a: Vector, b: Vector) -> int | F:
    """Return the oriented determinant of two planar vectors."""
    return a[0] * b[1] - a[1] * b[0]


def dot(a: Vector, b: Vector) -> int | F:
    """Return the exact dot product."""
    return a[0] * b[0] + a[1] * b[1]


def floorlog(q: int | F) -> int:
    """Compute the binary logarithm floor without floating arithmetic."""
    q = F(q)
    check(q > 0, 'positive logarithm input')
    k = q.numerator.bit_length() - q.denominator.bit_length()
    power = F(2**k) if k >= 0 else F(1, 2 ** (-k))
    return k if q >= power else k - 1


def serial(q: int | F) -> list[str]:
    """Encode an exact rational as two hexadecimal integers."""
    q = F(q)
    return [hex(q.numerator), hex(q.denominator)]


def polar(a: Vector, b: Vector) -> int:
    """Compare nonzero vectors in counterclockwise order."""
    ha = int(a[1] < 0 or (a[1] == 0 and a[0] < 0))
    hb = int(b[1] < 0 or (b[1] == 0 and b[0] < 0))
    if ha != hb:
        return 1 if ha > hb else -1
    d = det(a, b)
    return -1 if d > 0 else 1 if d < 0 else 0


def polygon(
    T: list[tuple[int, int]], den: int
) -> tuple[Callable[[Vector], F], list[Vector], F]:
    """Construct the complete unit polygon of a sum of absolute linear forms."""
    directions = set()
    for a, b in T:
        g = gcd(a, b)
        if not g:
            continue
        u = (b // g, -a // g)
        directions.add(u)
        directions.add((-u[0], -u[1]))
    directions = sorted(directions, key=cmp_to_key(polar))

    def h(z: Vector) -> F:
        """Evaluate the exact source norm."""
        return sum((abs(dot(t, z)) for t in T), F(0)) / den

    vertices = []
    for u in directions:
        norm = F(sum(abs(dot(t, u)) for t in T), den)
        check(norm > 0, 'rank two norm')
        v = (F(u[0]) / norm, F(u[1]) / norm)
        check(h(v) == 1, 'exact norm vertex')
        vertices.append(v)
    area = sum(det(a, b) for a, b in zip(vertices, vertices[1:] + vertices[:1])) / 2
    check(area > 0, 'positive polygon area')
    return h, vertices, area


def letters_and_source(
    kind: str, N: int, H: int
) -> tuple[dict[int, int], int, int, int]:
    """Reconstruct the parity word and its original or finite compatible seed."""
    controls = {
        'seed63728127': (63728127, 3, 1),
        'seed7': (7, 3, 1),
        'minus5': (5, 3, -1),
        'five13': (13, 5, 1),
    }
    multiplier, eta = 3, 1
    if kind in controls:
        source, multiplier, eta = controls[kind]
        x = source
        bits = []
        odd = 0
        while odd <= N + 1 or len(bits) <= H + 2:
            bit = x & 1
            bits.append(bit)
            odd += bit
            x = (multiplier * x + eta) // 2 if bit else x // 2
    else:
        bits = []
        depth = 4
        i = 0
        while sum(bits) <= N + 1 or len(bits) <= H + 2:
            if kind == 'tm':
                d = depth
                depth += 1 + (i.bit_count() & 1)
                bits.extend([1] * d + [0])
            elif kind == 'quadratic':
                bits.extend([1] * (4 + i * i) + [0])
            elif kind == 'burst':
                from math import isqrt

                d = 16 + i
                b = (3 * (d + 1) - (isqrt(d - 1) + 1) - 2) // 4
                bits.extend([1] * d + [0] + [1, 0] * b)
            else:
                raise ValueError(kind)
            i += 1
        A, C = 1, 0
        for t, bit in enumerate(bits[:H]):
            if bit:
                A *= 3
                C = 3 * C + 2**t
        source = -C * pow(A, -1, 2**H) % 2**H
        check(source > 0, 'positive finite realizer')
    x = source
    for bit in bits[:H]:
        check(x & 1 == bit, 'same finite seed realizes complete horizon')
        x = (multiplier * x + eta) // 2 if bit else x // 2
    f = {}
    odd = even = 0
    for bit in bits:
        if bit:
            odd += 1
        else:
            f[odd] = f.get(odd, 0) + 2**even
            even += 1
    return f, source, multiplier, eta


def case(kind: str, N: int) -> dict[str, object]:
    """Verify one complete source polygon and its retained selected vector."""
    name = f'carry_span_{kind}_{N}.json.gz'
    data = json.loads(gzip.decompress((ASSETS / name).read_bytes()))
    n, H = data['n'], data['H']
    f, M, multiplier, eta = letters_and_source(kind, N, H)
    w = [2**i * multiplier ** (n - i) for i in range(n + 1)]
    pp, bb, images = [], [], []
    for row in data['rows']:
        P = [int(c, 16) for c in row['P_hex']]
        B = [int(c, 16) for c in row['B_hex']]
        check(len(P) == len(B) == n + 1, 'complete row dimensions')
        pp.append(P)
        bb.append(B)
        for k in range(N):
            check(
                sum(P[i] * f.get(k - i, 0) for i in range(min(k, n) + 1))
                == (B[k] if k <= n else 0),
                'complete kernel equation',
            )
        A = sum(wi * pi for wi, pi in zip(w, P))
        images.append(
            ((multiplier - 2) * A, eta * (A + sum(wi * bi for wi, bi in zip(w, B))))
        )
    expected_normal = kind in ('tm', 'quadratic', 'burst', 'seed63728127')
    check(
        data['normal_cut'] == expected_normal, 'declared normal versus subspace domain'
    )
    if expected_normal:
        check(2 * n == N, 'normal degree cutoff')
        determinant = [0] * (2 * n + 1)
        for i in range(n + 1):
            for j in range(n + 1):
                determinant[i + j] += pp[0][i] * bb[1][j] - pp[1][i] * bb[0][j]
        check(
            determinant[N] != 0 and all(c == 0 for c in determinant[:N]),
            'complete normal basis determinant is a nonzero multiple of X^N',
        )
    delta = det(*images)
    check(delta != 0, 'injective two-row image')
    T = [
        (
            wi * (images[1][1] * pp[0][i] - images[0][1] * pp[1][i]),
            wi * (-images[1][0] * pp[0][i] + images[0][0] * pp[1][i]),
        )
        for i, wi in enumerate(w)
    ]
    den = abs(delta)
    h, vertices, area = polygon(T, den)
    # General geometric identity: 2 b <= area(B) h(1,-M) <= 4 b.
    r = (F(1), F(-M))
    h0 = h(r)
    width = max(abs(M * v[0] + v[1]) for v in vertices)
    check(2 * width <= area * h0 <= 4 * width, 'central section versus width')
    # Direct finite convolution ceiling, keeping the original source.
    ceiling = max(
        abs(
            F((multiplier - 2) * M + eta)
            + eta
            * sum((F(c * 2**j, multiplier**j) for j, c in f.items() if j <= k), F(0))
        )
        for k in range(n + 1)
    )
    check(width <= ceiling, 'full norm has finite convolution ceiling')
    z = tuple(int(c, 16) for c in data['pair_hex'])
    cost = F(*(int(c, 16) for c in data['cost_num_den_hex']))
    check(h(tuple(F(c) for c in z)) == cost, 'selected row full quotient cost')
    check(
        (M * z[0] + z[1]) % 2**H == 0 and M * z[0] + z[1] != 0,
        'selected row is nonzero at this finite source',
    )
    check(F(2**H, 1) / cost <= width, 'gain below exact width')
    # The real strip must use a finite f only; no infinite sum is inferred.
    geometric_root_test = area * h0 * h0 > 4 * 2**H
    summary = {
        'kind': kind,
        'n': n,
        'N': N,
        'H': H,
        'normal': data['normal_cut'],
        'vertices': len(vertices),
        'source_hex': hex(M),
        'source_is_original_control': kind.startswith('seed')
        or kind in ('minus5', 'five13'),
        'area': serial(area),
        'root_norm': serial(h0),
        'width': serial(width),
        'ceiling': serial(ceiling),
        'area_log2_floor': floorlog(area),
        'volume_margin_floor': floorlog(area * 2**H),
        'root_norm_log2_floor': floorlog(h0),
        'root_relative_square_log2_floor': floorlog(area * h0 * h0 / F(4 * 2**H)),
        'width_log2_floor': floorlog(width),
        'area_root_width_ratio': serial(area * h0 / width),
        'minkowski_root_exclusion': geometric_root_test,
        'selected_gain_log2_floor': floorlog(F(2**H) / cost),
    }
    print(
        json.dumps(
            {
                k: summary[k]
                for k in (
                    'kind',
                    'N',
                    'normal',
                    'vertices',
                    'volume_margin_floor',
                    'root_relative_square_log2_floor',
                    'width_log2_floor',
                    'minkowski_root_exclusion',
                    'selected_gain_log2_floor',
                )
            }
        ),
        flush=True,
    )
    return summary


def strip_control(n: int, M: int = 7, C: int = 2) -> dict[str, object]:
    """Check an abstract strip with large volume and bounded escaping gain."""
    tau = F(2, 3) ** n
    H = 2 * n
    T = [(2**n, 0), (-C * 3**n, 3**n)]
    h, vertices, area = polygon(T, 2**n)
    check(area == 2 * tau, 'strip exact area')
    h0 = h((F(1), F(-M)))
    check(h0 == 1 + F(M + C) / tau, 'strip exact root norm')
    width = max(abs(M * v[0] + v[1]) for v in vertices)
    check(width == max(F(M + C), tau), 'strip exact width')
    check(2 * width <= area * h0 <= 4 * width, 'strip section-width identity')
    for a in range(-15, 16):
        for k in range(-4, 5):
            b = 2**H * k - M * a
            if not k:
                continue
            check(F(2**H) / h((F(a), F(b))) <= M + C, 'strip root-free gain bound')
    return {
        'n': n,
        'H': H,
        'area': serial(area),
        'root_norm': serial(h0),
        'width': serial(width),
        'volume_margin_floor': floorlog(area * 2**H),
        'root_norm_log2_floor': floorlog(h0),
        'relative_root_square_floor': floorlog(area * h0 * h0 / F(4 * 2**H)),
    }


def main() -> int:
    """Run all declared source polygons and strip controls."""
    evidence_parser('Check exact normal-cut source geometry.', quick=False).parse_args()
    cases = [
        case(kind, N)
        for kind, N in [
            ('tm', 200),
            ('quadratic', 200),
            ('burst', 200),
            ('seed63728127', 152),
            ('seed7', 40),
            ('minus5', 40),
            ('five13', 40),
        ]
    ]
    strips = [strip_control(n) for n in (4, 8, 16, 32, 64, 128)]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(
            {'checks': CHECKS, 'cases': cases, 'strip_controls': strips}, indent=2
        )
        + '\n'
    )
    print(
        json.dumps(
            {
                'checks': CHECKS,
                'cases': len(cases),
                'strip_controls': len(strips),
                'output': str(OUT),
            }
        ),
        flush=True,
    )

    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
