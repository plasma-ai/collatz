"""Exact evidence for L779, L780, and joint three-adic coefficient tests.

Domain: all binary macro words of lengths 1..6, the trapping family at
r=3,8,12,24, a literal 010 followed by 36 zeros, saturation/rounding
controls, and the retained 511-bit source at r=16 and r=128. The seed-Hankel
leg checks every word through size three and the retained sizes 32,128,256.
Arithmetic:
integers, Fraction, and FLINT integer matrices with checked LLL transforms.
The existing centered evidence supplies the explicitly named overlap
construction; direct rational convolution checks the resulting pairs.
Run from the repository root: uv run --no-sync python -O <this path>.
Expected full runtime: a few minutes. --quick omits r=128 and seed-Hankel
sizes 128,256, and reduces prefix lengths to 1..4. The driver writes no
files and uses no network, PDFs, or private inputs. Finite success does
not prove uniform bounded-span separation or the primitive-height premise.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd
from pathlib import Path
from types import ModuleType

from flint import fmpz_mat
from util.seed_hankel import check_seed_hankel

from tools import Checker, evidence_parser

X = F(512, 729)
WEIGHTED = Path(__file__).resolve().parents[2]


def centered_input() -> ModuleType:
    """Read the existing public construction, never its cached output."""
    path = WEIGHTED / 'centered_lift' / 'evidence' / 'main.py'
    spec = importlib.util.spec_from_file_location('centered_input', path)
    if spec is None or spec.loader is None:
        raise RuntimeError('The declared centered evidence input is missing')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def v3(value: int) -> int:
    """Finite valuation; callers handle zero separately."""
    if not value:
        raise ValueError('Zero has no finite valuation')
    result = 0
    while value % 3 == 0:
        value //= 3
        result += 1
    return result


def past(bits: tuple[int, ...] | list[int]) -> tuple[int, int, int]:
    """The explicit cleared preceding-source formula."""
    s = [0]
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError('Nonbinary source')
        s.append(s[-1] + bit)
    k = [6 * j + s[j] for j in range(len(s))]
    e = [9 * j + s[j] for j in range(len(s))]
    t = len(bits)
    beta = 217 * (
        2 ** e[t] - sum(3 ** (k[t] - k[j]) * 2 ** e[j] for j in range(1, t + 1))
    )
    return k[t], e[t], beta


def literal_anchor(bits: tuple[int, ...] | list[int]) -> int:
    """Invert the entire shortcut cylinder, then take a positive lift."""
    parity = [a for bit in bits for d in (2 + bit, 2, 2) for a in [1] * d + [0]]
    carry, odds = 0, 0
    for j, bit in enumerate(parity):
        carry = 3**bit * carry + bit * 2**j
        odds += bit
    modulus = 2 ** len(parity)
    return (-carry * pow(3**odds, -1, modulus)) % modulus + 1 + modulus


def literal_macro(z: int, bit: int) -> int:
    """Run individual shortcut steps, rejecting wrong depths or parity."""
    y = z - 1
    for d in (2 + bit, 2, 2):
        if z & -z != 2**d:
            raise ValueError('Incorrect literal depth')
        for _ in range(d):
            if y % 2 != 1:
                raise ValueError('Incorrect literal odd step')
            y = (3 * y + 1) // 2
        if y % 2:
            raise ValueError('Incorrect literal even step')
        y //= 2
        z = y + 1
    return z


def cleared(poly: list[int], degree: int) -> int:
    """Integer rational-point evaluation, including every denominator."""
    if len(poly) > degree + 1:
        raise ValueError('Degree exceeds clearing exponent')
    return sum(a * 512**j * 729 ** (degree - j) for j, a in enumerate(poly))


def check_past(checker: Checker, quick: bool) -> None:
    """Compare the cleared source formula with literal finite orbits."""
    count = 0
    limit = 4 if quick else 6
    for t in range(1, limit + 1):
        for bits in product((0, 1), repeat=t):
            z0 = literal_anchor(bits)
            z = z0
            for bit in bits:
                previous = z
                z = literal_macro(z, bit)
                checker.check(
                    'literal macro versus affine formula',
                    F(z) == F(3 ** (6 + bit), 2 ** (9 + bit)) * previous + F(217, 128),
                )
            k, e, beta = past(bits)
            checker.check(
                'full past clearing', 2**e * (217 - 128 * z) == beta - 128 * 3**k * z0
            )
            checker.check(
                'positive moving-anchor growth', F(z) < F(2187, 1024) ** t * (z0 + 2)
            )
            if t >= 2:
                checker.check('unique past least valuation', v3(beta) == 6 + bits[-1])
                checker.check(
                    'actual shifted seed valuation', v3(217 - 128 * z) == 6 + bits[-1]
                )
            count += 1
    checker.check('complete declared prefix coverage', count == 2 ** (limit + 1) - 2)
    checker.check('p=4 moving margin', 3**79 < 2**126)
    checker.check('p=3 moving margin', 3**24 < 2**39)
    checker.check('generic pair norm margin', 3**17 < 2**27)
    bits = (0, 1, 0)
    k, e, beta = past(bits)
    z0 = literal_anchor(bits)
    z = z0
    for bit in bits:
        z = literal_macro(z, bit)
    checker.check(
        'omitting the cumulative count fails',
        2 ** (9 * len(bits)) * (217 - 128 * z)
        != beta - 128 * 3 ** (6 * len(bits)) * z0,
    )
    checker.check(
        'omitting one power of two fails clearing',
        2 ** (e - 1) * (217 - 128 * z) != beta - 128 * 3**k * z0,
    )
    print(
        f'Checked {count} literal preceding-source identities and the uniform exponential margins.'
    )


def check_strict_test(checker: Checker, source: ModuleType) -> None:
    """Check a higher-digit escape that the valuation-only test misses."""
    r, t, d = 12, 3, 24
    history = (0, 1, 0)
    future = (0,) * (3 * r)
    k, e, beta = past(history)
    checker.check(
        'strict control exact higher-digit coefficient',
        beta - 729 * 2**28 == -1675 * 2**9 * 3**12,
    )
    q, p = [1, -1] + [0] * (d - 1), [1] + [0] * d
    s = source.counts(future)
    checker.check(
        'strict control direct formal order',
        all(
            source.coefficient(q, s, j) == (p[j] if j <= d else 0)
            for j in range(3 * r + 1)
        ),
    )
    rows, factors, _, _, _ = source.centered(s, r)
    checker.check(
        'strict control centered bounded vector',
        factors == [1] * (d + 1)
        and all(sum(a * b for a, b in zip(row, q, strict=True)) == 0 for row in rows),
    )
    qv, pv = cleared(q, d), cleared(p, d)
    jv = beta * qv - 217 * 2**e * pv
    checker.check('strict control eligible moving window', t <= r // 4 and t >= 2)
    checker.check('strict control valuation-only test fails', v3(pv) == 6 + v3(qv))
    checker.check(
        'strict control higher digits separate',
        (k, e, v3(qv), v3(pv), v3(jv)) == (19, 28, 138, 144, 150)
        and v3(jv) < k + v3(qv),
    )
    z0 = literal_anchor(history + future)
    z = z0
    for bit in history:
        z = literal_macro(z, bit)
    iv = (217 - 128 * z) * qv - 217 * pv
    checker.check(
        'strict control evaluated identity',
        iv != 0 and 2**e * iv == jv - 128 * 3**k * z0 * qv,
    )
    for bit in future:
        z = literal_macro(z, bit)
    checker.check('strict control full finite positive cylinder', z > 0)
    checker.check('incorrect lower precision does not separate', v3(jv) >= 12 + v3(qv))
    print(
        'The literal 010/zero-tail control separates by higher digits despite equal evaluation valuations.'
    )


def check_trapping(checker: Checker, source: ModuleType) -> None:
    """Check the all-r formulas on the declared trapping-family instances."""
    for r in (3, 8, 12, 24):
        d = 2 * r
        bits = (0,) * d + (1,) * (r - 1) + (0,)
        s = source.counts(bits)
        lead = 3 ** (r - 2)
        q = [0] * (d + 1)
        q[0], q[1] = 3 * lead, -2 * lead
        q[r - 1], q[r] = 2 ** (r - 1), -(2 ** (r - 1))
        p = [sum(q[: j + 1]) for j in range(d + 1)]
        checker.check(
            'trapping family direct numerator and order',
            all(
                source.coefficient(q, s, j) == (p[j] if j <= d else 0)
                for j in range(3 * r + 1)
            ),
        )
        rows, factors, a, m, _ = source.centered(s, r)
        ell = (r + 1) // 2
        u = [0] * (d + 1)
        u[0], u[1] = 3 ** (r - 1 - ell), -(3 ** (r - 1 - ell))
        u[r - 1], u[r] = 2 ** (r - 1 - ell), -(2 ** (r - 1 - ell))
        checker.check(
            'trapping family actual integer lift',
            m == 0
            and s[a] == ell
            and [v * w for v, w in zip(u, factors, strict=True)] == q
            and all(
                sum(v * w for v, w in zip(row, u, strict=True)) == 0 for row in rows
            ),
        )
        checker.check(
            'trapping family paid height',
            max(map(abs, u)) == 3 ** (r - 1 - ell)
            and max(map(abs, u)) < (d + 1) ** 12 * 3 ** (3 * r),
        )
        qv, pv = cleared(q, d), cleared(p, d)
        checker.check(
            'trapping family cleared evaluations',
            F(qv, 729**d) == sum((F(c) * X**j for j, c in enumerate(q)), F(0))
            and F(pv, 729**d) == sum((F(c) * X**j for j, c in enumerate(p)), F(0)),
        )
        checker.check(
            'trapping family unique valuations', (v3(pv), v3(qv)) == (r - 2, 6 * r)
        )
        checker.check(
            'trapping family leading obstruction', (p[-1] % 729 == 0) == (r >= 8)
        )
        checker.check(
            'trapping family missing clearing factor fails',
            F(2 ** (r - 1), 3 ** (r - 2)).denominator > 1,
        )
    print(
        'Checked the leading-image trapping family and its bounded full-valuation separators.'
    )


def check_saturation_control(checker: Checker, source: ModuleType) -> None:
    """Distinguish coefficientwise division from a leading-only check."""
    s, r = source.counts((0, 0, 1)), 1
    rows = []
    for u in ([729, -728, -1], [0, 1, -1]):
        q, p = source.lift_pair(u, s, r)
        rows.append(q + p)
    combined = [a - b for a, b in zip(*rows, strict=True)]
    checker.check(
        'joint saturation control is coordinatewise integral',
        all(a % 729 == 0 for a in combined),
    )
    result = [a // 729 for a in combined]
    expected = source.lift_pair([1, -1, 0], s, r)
    checker.check(
        'joint saturation control actual pair',
        result == expected[0] + expected[1] and result[-1] == 1,
    )
    checker.check(
        'fake leading-only certificate fails',
        rows[0][-1] == 729 and any(a % 729 for a in rows[0]),
    )
    coefficients = [730, -730]
    centered = [(a + 364) % 729 - 364 for a in coefficients]
    before = [
        sum(c * row[j] for c, row in zip(coefficients, rows, strict=True)) // 729
        for j in range(6)
    ]
    after = [
        sum(c * row[j] for c, row in zip(centered, rows, strict=True)) // 729
        for j in range(6)
    ]
    checker.check(
        'centered certificate retains leading residue',
        centered == [1, -1] and (before[-1] - after[-1]) % 729 == 0 and after == result,
    )
    checker.check(
        'centered certificate actual norm bound',
        2 * sum(map(abs, after)) <= len(rows) * max(sum(map(abs, row)) for row in rows),
    )


def checked_lll(rows: list[list[int]], checker: Checker) -> list[list[int]]:
    """Verify the exact integer change of basis used for size reduction."""
    matrix = fmpz_mat(rows)
    reduced, transform = matrix.lll(transform=True)
    ok = transform * matrix == reduced and abs(int(transform.det())) == 1
    checker.check('LLL is an exact unimodular basis change', ok)
    if not ok:
        raise RuntimeError('Invalid lattice reduction transform')
    return [[int(x) for x in row] for row in reduced.tolist()]


def three_step(rows: list[list[int]], checker: Checker) -> tuple[list[list[int]], int]:
    """Unimodular modular elimination followed by exact row divisions."""
    rows = [list(row) for row in rows]
    height, width = len(rows), len(rows[0])
    pivot = 0
    for col in range(width):
        candidates = [i for i in range(pivot, height) if rows[i][col] % 3]
        if not candidates:
            continue
        best = min(candidates, key=lambda i: max(map(abs, rows[i])))
        rows[pivot], rows[best] = rows[best], rows[pivot]
        if rows[pivot][col] % 3 == 2:
            rows[pivot] = [-x for x in rows[pivot]]
        for i in range(pivot + 1, height):
            scale = (rows[i][col] + 1) % 3 - 1
            if scale:
                rows[i] = [
                    x - scale * y for x, y in zip(rows[i], rows[pivot], strict=True)
                ]
        pivot += 1
        if pivot == height:
            break
    for i in range(pivot, height):
        integral = all(x % 3 == 0 for x in rows[i])
        checker.check('saturation divides every joint coefficient', integral)
        if not integral:
            raise RuntimeError('Nonintegral saturation division')
        rows[i] = [x // 3 for x in rows[i]]
    return rows, height - pivot


def check_construction(checker: Checker, source: ModuleType, r: int) -> None:
    """Complete the specified local saturation and check the emitted basis."""
    asset = WEIGHTED / 'evidence' / 'assets' / 'normal_plane_obstruction.json'
    bits = tuple(map(int, json.loads(asset.read_text())['eta_prefix']))
    checker.check(
        'retained source domain',
        len(bits) == 511 and set(bits) <= {0, 1} and 3 * r <= len(bits),
    )
    s = source.counts(bits[: 3 * r])
    equations, _, _, _, _ = source.centered(s, r)
    pairs = []
    for u in source.overlap_kernel(equations):
        q, p = source.lift_pair(u, s, r)
        content = reduce(gcd, q + p)
        if not content:
            raise RuntimeError('Zero starting pair')
        pairs.append([v // content for v in q + p])
    checker.check('starting family cardinality', len(pairs) == r + 1)
    pairs = checked_lll(pairs, checker)
    total = 0
    for stage in range(128):
        pairs, divided = three_step(pairs, checker)
        if not divided:
            pairs = checked_lll(pairs, checker)
            break
        total += divided
        if stage % 8 == 7:
            pairs = checked_lll(pairs, checker)
            print(
                f'r={r}: completed {stage + 1} coefficient-saturation stages.',
                flush=True,
            )
    else:
        raise RuntimeError('Saturation cap exhausted; no completion certificate')
    _, final_defect = three_step(pairs, checker)
    checker.check('complete three-primary saturation', final_defect == 0)
    checker.check(
        'exact saturation index and layers',
        (stage, total) == ((6, 53) if r == 16 else (38, 2311)),
    )
    d = 2 * r
    norms = [sum(map(abs, pair)) for pair in pairs]
    budget = (d + 2) * (d + 1) ** 17 * 3 ** (5 * r)
    evaluations = []
    for pair in pairs:
        q, p = pair[: d + 1], pair[d + 1 :]
        checker.check(
            'saturated pair direct rational numerator',
            all(source.coefficient(q, s, j) == p[j] for j in range(d + 1)),
        )
        checker.check(
            'saturated pair exact order',
            all(source.coefficient(q, s, j) == 0 for j in range(d + 1, 3 * r + 1)),
        )
        evaluations.append((cleared(q, d), cleared(p, d)))
    checker.check(
        'saturated evaluation image has rank two',
        any(q * v != p * u for q, p in evaluations for u, v in evaluations),
    )
    if r == 128:
        checker.check(
            'every emitted basis vector misses the generic box', min(norms) > budget
        )
        checker.check(
            'retained size endpoints',
            (min(norms).bit_length(), max(norms).bit_length(), budget.bit_length())
            == (1162, 1732, 1159),
        )
    else:
        checker.check('small construction fits the same envelope', max(norms) < budget)
    print(
        f'r={r}: complete three-saturation; index valuation {total}; norm bits {min(norms).bit_length()}..{max(norms).bit_length()}, budget bits {budget.bit_length()}.',
        flush=True,
    )


def check_transport(checker: Checker, source: ModuleType) -> None:
    """Check integral adjacent-tail transport and all stated losses."""
    for bit in (0, 1):
        bits = (bit, 0, 1, 1, 0, 1, 0)
        s = source.counts(bits)
        r, d = 2, 4
        rows, _, _, _, _ = source.centered(s, r)
        z0 = literal_anchor(bits)
        z1 = literal_macro(z0, bit)
        for u in source.overlap_kernel(rows):
            q, p = source.lift_pair(u, s, r)
            qn = [2**bit * c for c in q]
            pn = [3**bit * (p[j] - q[j]) for j in range(1, d + 1)] + [0]
            shifted = source.counts(bits[1:])
            checker.check('transport constant cancellation', p[0] == q[0])
            checker.check(
                'transport exact order loss',
                all(
                    source.coefficient(qn, shifted, j) == (pn[j] if j <= d else 0)
                    for j in range(3 * r)
                ),
            )
            checker.check(
                'transport actual height',
                sum(map(abs, qn + pn)) <= (5 if bit else 2) * sum(map(abs, q + p)),
            )
            old_i = (217 - 128 * z0) * cleared(q, d) - 217 * cleared(p, d)
            new_i = (217 - 128 * z1) * cleared(qn, d) - 217 * cleared(pn, d)
            checker.check(
                'transport functional covariance', X * new_i == 3**bit * old_i
            )
    print(
        'Checked adjacent-tail transport, its order and height losses, and its nonvanishing covariance.'
    )


def main() -> int:
    """Run the declared coverage and propagate every failed obligation."""
    args = evidence_parser(
        'Check moving-tail identities and joint coefficient saturation.'
    ).parse_args()
    checker = Checker(quiet=True)
    source = centered_input()
    check_past(checker, args.quick)
    check_strict_test(checker, source)
    check_trapping(checker, source)
    check_saturation_control(checker, source)
    check_transport(checker, source)
    check_seed_hankel(checker, args.quick, literal_anchor, literal_macro)
    check_construction(checker, source, 16)
    if not args.quick:
        check_construction(checker, source, 128)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
