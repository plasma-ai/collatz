"""Exact finite checks for integer selection and the evaluation alternative.

Run from the repository root using uv run --no-sync python with this path.
Default and --quick have the same full finite coverage. Python integers,
Fraction, python-flint and the repository Checker are used on one thread.
Runtime is about a minute, dominated by the inherited actual-depth sign
control. The retained full-span certificate avoids any lattice search.

Checks cover the parametric modular-lift obstruction at six lengths,
the exact nonunit top ideal and its replacement, constant-choice spans,
130 spanning vectors on the changing-bias 512-run word, the selected
row's actual error and height, and the earlier height/sign/contact controls.
Finite certificates do not prove uniform short spanning, arithmetic coverage,
the general module alternative, or L527. Those arguments and gaps are on
the owning research pages. Failed obligations remain failures under -O.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser

ctx.threads = 1
EVIDENCE = Path(__file__).resolve().parent
INHERITED = EVIDENCE.parents[1] / 'evidence'
SPEC = importlib.util.spec_from_file_location(
    'window_construction', EVIDENCE / 'produce.py'
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('cannot load the construction definitions')
construction = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(construction)
packet = construction.packet


def dot(a: list[int], b: list[int]) -> int:
    """Compute an exact coefficient dot product."""
    return sum(x * y for x, y in zip(a, b))


def order(p: list[int], q: list[int], c: list[int], length: int) -> bool:
    """Check every consumed coefficient of the formal contact equation."""
    rem = fmpz_poly(q) * fmpz_poly(c) - fmpz_poly(p)
    return all(rem[i] == 0 for i in range(length))


def lift_failure(checks: Checker) -> None:
    """Check the parametric failure and the tiny replacement on the same data."""
    p = [1, 1, 1, 1, 1, -2]
    q = [1, 0, 0, 0, 0, -4]
    dual = [-4, 8, -4, 2, -1]
    block = [
        [1, 1, 1, 1, 1],
        [1, 1, 1, 2, 2],
        [1, 1, 2, 4, 2],
        [1, 2, 4, 4, 2],
        [2, 4, 4, 4, 2],
    ]
    checks.check(
        'phase block has determinant 6 and a unit four-by-four minor',
        fmpz_mat(block).det() == 6
        and fmpz_mat([row[:4] for row in block[:4]]).det() == -1,
    )
    for m in (14, 15, 16, 32, 128, 512):
        bits = [0] + [int(i % 5 in (0, 4)) for i in range(1, m)]
        a, c, scales = construction.window(bits)
        ell = len(scales) - 1
        v = [0] * (ell + 1)
        for n in range(1, 6):
            v[ell + 1 - n] = 1 if n < 5 else -1
        f = [bits[ell - j] for j in range(ell + 1)]
        obstruction = [int((ell + 1 - j) % 5 == 0) for j in range(ell + 1)]
        dual_row = [sum(dual[h] * a[h][j] for h in range(5)) for j in range(ell + 1)]
        checks.check(
            f'length {m}: a passing modular residue has no integer lift',
            (
                fmpz_mat(a).rank() == 5
                and nmod_mat(a, 3).rank() == 4
                and all(dot(row, v) % 3 == 0 for row in a)
                and dot(f, v) == -1
                and dual_row == [6 * x for x in obstruction]
                and dot(obstruction, v) == -1
            ),
        )
        checks.check(
            f'length {m}: tiny replacement has full contact and unit leading term',
            (
                order(p, q, c[:m], m)
                and len(p) - 1 == len(q) - 1 == 5
                and max(abs(x) for x in p + q) == 4
                and p[-1] % 3 != 0
            ),
        )
    # The thirteen consumed bits of the first control are exactly the specified word.
    checks.check(
        'first lift-failure word is 0000110001100',
        ''.join(map(str, [0] + [int(i % 5 in (0, 4)) for i in range(1, 13)]))
        == '0000110001100',
    )


def nonunit_top(checks: Checker) -> None:
    """The full integer image can have ideal 3Z, rather than a unit image."""
    bits = list(map(int, '01110101110100'))
    a, c, scales = construction.window(bits)
    f = [bits[8 - j] for j in range(9)]
    dual = [1, -1, -1, -1, -1]
    w = [1, 1, -1, 2, -2, -2, 1, 0, 0]
    p, q = construction.reconstruct(w, c, scales)
    checks.check(
        'nonunit top ideal is exactly 3Z, despite nonzero top functional over Q',
        (
            all(
                (sum(dual[h] * a[h][j] for h in range(5)) - f[j]) % 3 == 0
                for j in range(9)
            )
            and all(dot(row, w) == 0 for row in a)
            and dot(f, w) == 3
            and fmpz_mat([*a, f]).rank() == fmpz_mat(a).rank() + 1
        ),
    )
    checks.check(
        'depth-valued replacement passes where the strict unit selector fails',
        (
            p == [1, 3, 0, 12, 0, -8, 0, 0, -96]
            and q == [1, 2, -4, 8, -16, -16, 16]
            and order(p, q, c[:14], 14)
            and packet.vprime(p[-1], 3) == 1
            and len(p) >= len(q)
        ),
    )
    pp = fmpz_poly([1, 1, 2, 4, 8, 8])
    pq = fmpz_poly([1, 0, 0, 0, 0, 0, -16])
    checks.check(
        'nonunit-top example has a two-row monomial determinant',
        pp * fmpz_poly(q) - fmpz_poly(p) * pq == fmpz_poly([0] * 14 + [-1536])
        and order(list(map(int, pp.coeffs())), list(map(int, pq.coeffs())), c[:14], 14),
    )
    for d in (6, 10, 16):
        den = 3**d
        x = 1 << (den.bit_length() - 3)
        ph = packet.homogeneous(p, x, den, 8)
        qh = packet.homogeneous(q, x, den, 8)
        checks.check(
            f'depth {d}: exact cleared terms have unequal 3-valuations',
            packet.vprime((den - 2**d) * ph, 3) == 1
            and packet.vprime(den * qh, 3) >= d,
        )


def periodic_controls(checks: Checker) -> None:
    """Constant choices force properness; a literal periodic row remains valid."""
    for bit in (0, 1):
        m = 32
        bits = [bit] * m
        c = packet.prefix(bits)
        rate = 1 << bit
        p, q = [1], [1, -rate]
        checks.check(
            f'constant choice {bit}: proper bounded row, positive rational function',
            order(p, q, c, m)
            and packet.at(p, Fraction(128, 729)) * packet.at(q, Fraction(128, 729)) > 0,
        )
        a, cc, scales = construction.window(bits)
        # An explicit full coefficient-kernel basis; no LLL is used here.
        rows = [
            [-int(j == 0) + int(j == i) for j in range(len(scales))]
            for i in range(1, len(scales))
        ]
        valid = True
        for w in rows:
            pp, qq = construction.reconstruct(w, cc, scales)
            valid &= fmpz_poly(qq) == fmpz_poly([1, -rate]) * fmpz_poly(pp)
            valid &= len(qq) == len(pp) + 1
        checks.check(
            f'constant choice {bit}: every displayed spanning row is structurally proper',
            valid and fmpz_mat(rows).rank() == len(scales) - fmpz_mat(a).rank(),
        )


def full_span_control(checks: Checker) -> None:
    """Check the retained graph output without rerunning its eight-minute search."""
    data = json.loads((EVIDENCE / 'assets/spanning_witness.json').read_text())
    inherited = json.loads((INHERITED / 'assets/witnesses.json').read_text())
    source = next(
        row for row in inherited['plateau_rows'] if row['label'] == 'changing_bias'
    )
    bits = list(map(int, data['bits']))
    a, c, scales = construction.window(bits)
    rows = data['spanning_rows']
    span, am = fmpz_mat(rows), fmpz_mat(a)
    checks.check(
        'retained 512-run witness has the exact inherited changing-bias word',
        data['bits'] == source['bits']
        and len(bits) == 512
        and data['degree_bound'] == 320
        and len(rows) == 130
        and all(len(w) == 321 for w in rows),
    )
    checks.check(
        '130 exact integer vectors span the whole rational kernel and its image at 3',
        (
            (am * span.transpose()).is_zero()
            and am.rank() == 191
            and span.rank() == 130
            and nmod_mat(rows, 3).rank() == 130
        ),
    )
    f = [bits[320 - j] for j in range(321)]
    checks.check(
        'spanning height and unit-selection counts are computed from actual vectors',
        max(abs(x).bit_length() for w in rows for x in w) == 70
        and sum(dot(f, w) % 3 != 0 for w in rows) == 83,
    )
    p, q = construction.reconstruct(data['W'], c, scales)
    checks.check(
        'selected row is a member of that span with the retained exact polynomials',
        data['W'] in rows
        and p == data['P']
        and q == data['Q']
        and gcd(*(p + q)) == 1
        and order(p, q, c[:512], 512)
        and len(p) == len(q) == 321
        and max(abs(x).bit_length() for x in p + q) == 189
        and packet.vprime(p[-1], 3) == 0,
    )
    measured = packet.metrics(p, q, bits, 16, 0)
    checks.check(
        'new row prices its actual errors, evaluated gcd and shifted prefix',
        (
            measured['remainder_v2'] == 11945
            and measured['tail_v2'] == 12057
            and measured['formal_margin_floor'] == 3608
            and measured['actual_margin_floor'] == 3777
            and measured['negative_approximant']
            and measured['three_adic_test']
            and packet.prefix_height_floor(1024) == 2606
        ),
    )
    # This mutation tests a load-bearing equation of the spanning certificate.
    changed = rows[0][:]
    changed[0] += 1
    checks.check(
        'altered spanning vector is rejected by the actual integer kernel equations',
        any(dot(row, changed) != 0 for row in a),
    )


def full_evaluation_control(checks: Checker) -> None:
    """A coefficient-full span resolves the inherited evaluated-determinant trap."""
    z = fmpz_poly([0, 1])
    h = fmpz_poly([1, 1, 2, 2])
    p0, q0 = 1 + z**2, 1 - z
    p1, q1 = z - z**2, z - 2 * z**2
    x, den = 1024, 6561
    p2, q2 = p0 + (den * z - x) * p1, q0 + (den * z - x) * q1
    bad_det = p0 * q2 - p2 * q0
    good_det = p0 * q1 - p1 * q0
    coefficient_rows = []
    for j in range(4):
        qj = z**j
        pj = fmpz_poly([int((qj * h)[n]) for n in range(4)])
        coefficient_rows.append((pj, qj))
    checks.check(
        'polynomial independence at a bad evaluation differs from a full coefficient span',
        (
            good_det == -2 * z**4
            and bad_det != 0
            and packet.at(list(map(int, bad_det.coeffs())), Fraction(x, den)) == 0
            and packet.at(list(map(int, good_det.coeffs())), Fraction(x, den)) != 0
            and all(
                all((qj * h - pj)[n] == 0 for n in range(4))
                for pj, qj in coefficient_rows
            )
        ),
    )


def main() -> int:
    """Run the new checks and every inherited control, propagating failure."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    lift_failure(checks)
    nonunit_top(checks)
    periodic_controls(checks)
    full_span_control(checks)
    full_evaluation_control(checks)
    data = json.loads((INHERITED / 'assets/witnesses.json').read_text())
    packet.literal_controls(checks)
    packet.check_plateaus(checks, data['plateau_rows'])
    packet.determinant_control(checks)
    packet.sign_controls(checks, data['sign_controls'])
    packet.delay_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
