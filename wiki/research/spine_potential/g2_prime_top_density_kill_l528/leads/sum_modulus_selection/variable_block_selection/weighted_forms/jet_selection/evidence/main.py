"""Exact short-frame, Hasse-jet, and primitive interpolation controls.

Domain: frame inequalities at 9<=r<=1024; extra numerator rows for
r=15,31,63 on three literal binary sources; one-event normal prefixes
with 1<=e<r/8; primitive-pivot controls h=8,16,32,64,128, r=2h+5.
Arithmetic: integers, Fractions, and exact FLINT polynomials, one thread.
Run from the repository root with uv run --no-sync python -O <this path>.
Expected runtime below a minute. --quick keeps the r=69 cost failure
and all wrong-relation types but reduces the other finite grids.
No files are written. Public helpers come from module_saturation and
root_division beside this topic. No private inputs or sources are read.
These are finite algebra and height controls, not a uniform selector.
The deliberately defective modules are not the actual all-bounded spans.
"""

from __future__ import annotations

from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, factorial, gcd
from pathlib import Path

from flint import ctx, fmpz, fmpz_poly

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'module_saturation' / 'evidence' / 'main.py'
SPEC = spec_from_file_location('weighted_module_saturation_evidence', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f'cannot load declared helper {SOURCE}')
mod = module_from_spec(SPEC)
SPEC.loader.exec_module(mod)
ev = mod.ev
ctx.threads = 1


def jet(poly, j, d):
    ev.require(len(poly) <= d + 1, 'jet polynomial exceeds degree budget')
    poly = [int(z) if isinstance(z, fmpz) else z for z in poly]
    ev.require(all(F(z).denominator == 1 for z in poly), 'nonintegral jet input')
    return sum(
        comb(k, j) * int(poly[k]) * 512 ** (k - j) * 729 ** (d - k)
        for k in range(j, len(poly))
    )


def scale_pair(pair, poly):
    return tuple(mod.multiply(p, poly) for p in pair)


def add_pair(pair, other, scalar=1):
    return tuple(mod.add(p, q, scalar) for p, q in zip(pair, other, strict=True))


def power(poly, exponent):
    result = [1]
    for _ in range(exponent):
        result = mod.multiply(result, poly)
    return result


def banded_once(v, lift):
    ev.require(v[-1] == 0, 'multiplication would exceed the degree budget')
    result = [-1024 * v[0]]
    for k in range(1, len(v)):
        multiplier = F(1458 * lift[k - 1], lift[k])
        ev.require(multiplier in (1458, 2187), 'wrong centered diagonal')
        result.append(int(multiplier) * v[k - 1] - 1024 * v[k])
    return result


def check_frame_bounds(checker, quick):
    count = 0
    for r in range(9, 129 if quick else 1025):
        good = True
        for h in range(1, (r - 1) // 8 + 1):
            columns, rows, surplus = 2 * r - h + 2, r + h - 1, r - 2 * h + 3
            sigma = r * r // 4 + (h - 1) * ((r + 1) // 2) + (h - 1) * (h - 2) // 2
            a, top = 2 * r + (r + 1) // 2, 2 * r - h + 1
            good = good and (
                columns - rows == surplus
                and 2 * sigma <= r * surplus
                and 2 * surplus > rows
                and h - 1 + (r + 1) // 2 <= r
                and sigma == sum(abs(j - a) for j in range(top + 1, 3 * r + 1))
            )
            count += 1
        checker.check(f'frame counts and budgets at r={r}', good)
    expected = sum((r - 1) // 8 for r in range(9, 129 if quick else 1025))
    checker.check('all declared frame parameters checked', count == expected)


def check_extra_rows(checker, quick):
    for r in (15, 31) if quick else (15, 31, 63):
        d, a = 2 * r, 2 * r + (r + 1) // 2
        sources = (
            tuple([0] * (3 * r)),
            tuple([1] * (3 * r)),
            tuple((k * k + k // 3) % 2 for k in range(3 * r)),
        )
        for bits in sources:
            counts, lift, b, _, _, minimum, _ = ev.centered_data(bits, r)
            checker.check(
                'centered shift ratios',
                all(F(lift[k - 1], lift[k]) in (1, F(3, 2)) for k in range(1, d + 1)),
            )
            for h in sorted({1, (r - 1) // 8}):
                top = d - h + 1
                for row_index in range(top + 1, 3 * r + 1):
                    offset = row_index - a
                    common = (
                        F(3 ** (minimum + offset), 2 ** counts[a])
                        if offset >= 0
                        else F(2) ** (-counts[a] - offset) * 3**minimum
                    )
                    good = True
                    for k in range(top + 1):
                        increment = counts[row_index - k] - counts[a - k]
                        normalized = (
                            2**increment * 3 ** (offset - increment)
                            if offset >= 0
                            else 2 ** (-offset + increment) * 3 ** (-increment)
                        )
                        good = good and (
                            common * lift[k] * b[row_index - k] == normalized
                            and isinstance(normalized, int)
                            and 0 < normalized <= 3 ** abs(offset)
                        )
                    checker.check(
                        'extra numerator row has exact integral normalization', good
                    )


def check_jets(checker, quick):
    for r in (15, 31) if quick else (15, 31, 63):
        j, d = (r - 1) // 2, 2 * r
        s = 3 * j + 2
        bits = tuple(int(i == s - 1) for i in range(3 * r))
        data = ev.centered_data(bits, r)
        _, lift, b, _, _, _, _ = data
        b1 = ([3, -3], [3] + [0] * (s - 1) + [-1])
        b2 = ([-3] + [0] * (s - 1) + [2], [-3] * s)
        base = mod.check_pair(checker, *b2, data)
        q0, p0 = (jet(p, 0, d) for p in b1)
        q2 = jet(b2[0], 0, d)
        for e in range(1, (r - 1) // 8 + 1):
            frame_jets = []
            for h in range(e):
                shifted = scale_pair(b1, [0] * h + [2**h])
                u = mod.check_pair(checker, *shifted, data)
                checker.check('short 2X frame', max(map(abs, u)) <= 3**h)
                frame_jets.append([jet(shifted[0], t, d) for t in range(e)])
            checker.check('frame jet rank equals e', mod.rank(frame_jets, e) == e)
            root = scale_pair(b2, power([-1024, 1458], e))
            u = mod.check_pair(checker, *root, data)
            banded = base
            for _ in range(e):
                banded = banded_once(banded, lift)
            checker.check('banded image equals literal multiplication', banded == u)
            checker.check(
                'banded operator height',
                max(map(abs, u)) <= 3211**e * max(map(abs, base)),
            )
            q, p = ev.pair(u, lift, b)
            checker.check(
                'all lower joint jets vanish',
                all(jet(q, t, d) == jet(p, t, d) == 0 for t in range(e)),
            )
            v = u
            for _ in range(e):
                v = ev.check_division(checker, v, data)
            checker.check(
                'factor two survives e divisions', v == [2**e * z for z in base]
            )
            qv, pv = ev.pair(v, lift, b)
            tau = p0 * jet(q, e, d) - q0 * jet(p, e, d)
            actual = p0 * jet(qv, 0, d) - q0 * jet(pv, 0, d)
            checker.check(
                'useful jet has exact quotient scale', tau == actual and tau != 0
            )
            checker.check('missing 729 power is rejected', tau * 729**e != actual)
            if e >= 2:
                checker.check(
                    'ordinary derivative is rejected', tau * factorial(e) != actual
                )
            checker.check(
                'iterated contraction', 217**e * max(map(abs, v)) <= max(map(abs, u))
            )
            failed = scale_pair(
                add_pair(scale_pair(b2, [q0]), b1, -q2), power([-1024, 1458], e)
            )
            uf = mod.check_pair(checker, *failed, data)
            qf, pf = ev.pair(uf, lift, b)
            checker.check(
                'one more denominator root does not force a numerator root',
                all(jet(qf, t, d) == 0 for t in range(e + 1)) and jet(pf, e, d) != 0,
            )


def polynomial_content(poly):
    return gcd(*(int(c) for c in poly))


def check_primitive_pivot(checker, h):
    r, d, s = 2 * h + 5, 4 * h + 10, 3 * h + 8
    xpoly = fmpz_poly([0, 1])
    c = 729 * xpoly - 512
    bq, bp = 3 * (1 - xpoly), 3 - xpoly**s
    tq = 2 * xpoly**s - 3
    tp = fmpz_poly([-3] * s)
    alpha = 1 + xpoly**h
    q0, p0 = alpha * bq + 4 * c**2 * tq, alpha * bp + 4 * c**2 * tp
    modulus = 729**h + 512**h
    denominator = modulus**2
    f0 = 729**h * (729**h + (h + 1) * 512**h)
    f1 = -h * 512 ** (h - 1) * 729 ** (h + 1)
    f = fmpz_poly([f0, f1])
    checker.check(
        'interpolation denominator is minimal', gcd(denominator, gcd(f0, f1)) == 1
    )
    checker.check(
        'omitting one inverse denominator is rejected', F(f1, modulus).denominator != 1
    )
    erem, rem = divmod(denominator - f * alpha, c**2)
    checker.check('exact two-jet interpolation', not rem)
    ev.require(not rem, 'interpolation division failed')
    qv, pv = erem * bq - 4 * f * tq, erem * bp - 4 * f * tp
    checker.check('cleared quotient Q', c**2 * qv == denominator * bq - f * q0)
    checker.check('cleared quotient P', c**2 * pv == denominator * bp - f * p0)
    checker.check('normal pair determinant', bq * tp - bp * tq == 2 * xpoly ** (2 * s))
    checker.check('pivot is polynomially coprime', q0.gcd(p0).degree() == 0)
    checker.check(
        'module defect is exactly C squared',
        bq * p0 - bp * q0 == 8 * c**2 * xpoly ** (2 * s),
    )
    bits = tuple(int(i == s - 1) for i in range(3 * r))
    counts = [0]
    for bit in bits:
        counts.append(counts[-1] + bit)
    a = d + (r + 1) // 2
    minimum = min(counts[a - k] - counts[d - k] for k in range(d + 1))
    lift = [
        2 ** (counts[a] - counts[a - k]) * 3 ** (counts[a - k] - minimum)
        for k in range(d + 1)
    ]
    checker.check(
        'literal source gives the stated centered factors',
        lift == [3 if k <= r else 2 for k in range(d + 1)],
    )
    checker.check('normal index aligns with r', 2 * s == 3 * r + 1)
    checker.check('module defect meets the stated range', 2 < F(r, 8))
    ev.require(
        all(int(qv[k]) % lift[k] == 0 for k in range(d + 1)),
        'nonintegral centered quotient',
    )
    u = [int(qv[k]) // lift[k] for k in range(d + 1)]
    coordinate_content = gcd(*u)
    v = [z // coordinate_content for z in u]
    content = gcd(polynomial_content(qv), polynomial_content(pv))
    checker.check(
        'scalar content cannot remove the cost',
        8 % content == 0 and content % coordinate_content == 0,
    )
    checker.check(
        'isolated quotient coordinate', v[s + 1] * coordinate_content == -4 * f1
    )
    checker.check('primitive height lower bound', 2 * max(map(abs, v)) >= abs(f1))
    input_q = c**2 * qv
    ev.require(
        all(int(input_q[k]) % lift[k] == 0 for k in range(d + 1)),
        'nonintegral cleared input',
    )
    input_u = [int(input_q[k]) // lift[k] for k in range(d + 1)]
    input_content = gcd(*input_u)
    input_primitive_norm = max(map(abs, input_u)) // input_content
    checker.check(
        'primitive input still pays both contractions',
        input_primitive_norm >= 217**2 * max(map(abs, v)),
    )
    h4 = (d + 1) ** 16 * 3 ** (4 * r)
    low = (d + 1) ** 2 * 3 ** ((r + 1) // 2)
    ev.require(
        all(int(q0[k]) % lift[k] == 0 for k in range(d + 1)), 'nonintegral pivot'
    )
    pivot = [int(q0[k]) // lift[k] for k in range(d + 1)]
    checker.check(
        'pivot lies in the short lower-degree box',
        max(map(abs, pivot)) <= 2 + 3211**2 <= low
        and max(q0.degree(), p0.degree()) <= d - 1,
    )
    checker.check(
        'all quotient degrees are admissible', max(qv.degree(), pv.degree()) <= d - 2
    )
    for q, p in ((q0, p0), (qv, pv), (bq, bp), (tq, tp)):
        residual_numerator = q * bp - p * bq
        checker.check(
            'rational source identity gives exact order',
            all(residual_numerator[k] == 0 for k in range(2 * s)),
        )
    repairq, repairp = q0 - alpha * bq, p0 - alpha * bp
    checker.check(
        'all-generator repair is cheap',
        repairq == 4 * c**2 * tq and repairp == 4 * c**2 * tp,
    )
    checker.check(
        'cheap repair escapes the evaluated line',
        jet(list(bq), 0, d) * jet(list(4 * tp), 0, d)
        - jet(list(bp), 0, d) * jet(list(4 * tq), 0, d)
        != 0,
    )
    if h == 8:
        data = ev.centered_data(bits, r)
        mod.check_pair(checker, list(map(int, q0)), list(map(int, p0)), data)
        mod.check_pair(checker, list(map(int, qv)), list(map(int, pv)), data)
        z0 = ev.positive_anchor(bits)
        ev.literal_end(checker, bits, z0)
    if h >= 32:
        checker.check('specified interpolation misses H4', max(map(abs, v)) > h4)
        checker.check(
            'primitive input misses the sufficient input budget',
            input_primitive_norm > 217**2 * h4,
        )
    if h == 32:
        checker.check(
            'literal cost witness',
            (
                r,
                s,
                max(map(abs, v)).bit_length(),
                h4.bit_length(),
                content,
                coordinate_content,
            )
            == (69, 104, 611, 552, 1, 1),
        )
        print(
            'r=69: primitive two-jet quotient has 611 bits; H4 has 552 bits; the shifted-generator repair has norm 4.'
        )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_frame_bounds(checker, args.quick)
    check_extra_rows(checker, args.quick)
    check_jets(checker, args.quick)
    for h in (8, 32) if args.quick else (8, 16, 32, 64, 128):
        check_primitive_pivot(checker, h)
    print(
        'The actual bounded spans are full on the cost controls. No uniform escaping representative is constructed.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
