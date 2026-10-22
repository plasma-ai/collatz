"""Exact paired-conductor checks; no integer-transfer theorem is asserted.

Coverage: named literal rational/signed controls and every cut of their
periods; the complete finite remainder A < 512 for the conductor comparison;
one primitive two-period decoration at (20, 21), including its dual formula.
Arithmetic: Python integers and Fraction. Dependencies: repository tools.
Run from the repository root with:
uv run --no-sync python \
wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/\
paired_parity_conductors/evidence/main.py
Expected runtime: a few seconds. No quick mode. No output files are written.
The universal statements and analytic tail are proved in the owning prose.
"""

from __future__ import annotations

import json
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser


def word(text: str) -> tuple[int, ...]:
    """Parse an exact retained binary word."""
    if not text or any(c not in '01' for c in text):
        raise ValueError('expected a nonempty binary word')
    return tuple(map(int, text))


def data(w: tuple[int, ...]) -> tuple[int, int]:
    """Compute the complete affine conductor and carry."""
    carry = 0
    for i, bit in enumerate(w):
        carry = 3**bit * carry + bit * 2**i
    return 2 ** len(w) - 3 ** sum(w), carry


def complement(w: tuple[int, ...]) -> tuple[int, ...]:
    """Complement each chronological bit without reversing time."""
    return tuple(1 - bit for bit in w)


def cuts(w: tuple[int, ...]) -> tuple[int, list[int]]:
    """Propagate every integer rotated carry and check closure."""
    conductor, carry = data(w)
    first = carry
    values = []
    for bit in w:
        values.append(carry)
        doubled = 3**bit * carry + bit * conductor
        if doubled % 2:
            raise ValueError('rotated carry is not integral')
        carry = doubled // 2
    if carry != first:
        raise ValueError('rotated carry does not close')
    return conductor, values


def orbit(w: tuple[int, ...]) -> list[Fraction]:
    """Reconstruct the rational fixed itinerary from its affine map."""
    conductor, carry = data(w)
    x = Fraction(carry, conductor)
    values = []
    for bit in w:
        values.append(x)
        x = (3**bit * x + bit) / 2
    if x != values[0]:
        raise ValueError('affine orbit does not close')
    return values


def primitive(w: tuple[int, ...]) -> bool:
    """Test all possible proper divisors of the literal period."""
    size = len(w)
    return all(w != w[:r] * (size // r) for r in range(1, size) if size % r == 0)


def paired_check(ck: Checker, w: tuple[int, ...]) -> None:
    """Check all cuts, parities and paired identities on one small word."""
    dual = complement(w)
    d, cs = cuts(w)
    e, fs = cuts(dual)
    x, y = orbit(w), orbit(dual)
    a, k = len(w), sum(w)
    label = ''.join(map(str, w))
    exact = all(
        cs[i] == data(w[i:] + w[:i])[1]
        and fs[i] == data(dual[i:] + dual[:i])[1]
        and x[i] == Fraction(cs[i], d)
        and y[i] == Fraction(fs[i], e)
        for i in range(a)
    )
    ck.check(
        'literal cuts and rational parity ' + label,
        exact
        and all(
            z.denominator % 2 == 1 and z.numerator % 2 == bit
            for states, bits in ((x, w), (y, dual))
            for z, bit in zip(states, bits, strict=True)
        ),
    )
    ck.check(
        'complete content ' + label,
        reduce(gcd, cs) == gcd(d, cs[0]) and reduce(gcd, fs) == gcd(e, fs[0]),
    )
    product_rows = all(
        4 * x[(i + 1) % a] * y[(i + 1) % a]
        == 3 * x[i] * y[i] + (1 - bit) * x[i] + bit * y[i]
        for i, bit in enumerate(w)
    )
    b = 4**a - 3**a
    cleared = sum(
        3 ** (a - 1 - i) * 4**i * ((1 - bit) * cs[i] * e + bit * fs[i] * d)
        for i, bit in enumerate(w)
    )
    ck.check(
        'paired closure ' + label,
        product_rows
        and cleared == b * cs[0] * fs[0]
        and b - 3 ** (a - k) * d == 2**a * e,
    )
    shifted = all(
        2 * (2 * x[(i + 1) % a] + 1) - 3**bit * (2 * x[i] + 1) == 1
        and 2 * (2 * y[(i + 1) % a] + 1) - 3 ** (1 - bit) * (2 * y[i] + 1) == 1
        for i, bit in enumerate(w)
    )
    ck.check('constant shifted forcing ' + label, shifted)


def check_controls(ck: Checker, fixture: dict) -> None:
    """Rebuild the controls and distinguish each failed hypothesis."""
    tests = [word(s) for s in ('10', '11010', '110', '1100')]
    ck.check(
        'trivial paired cycles',
        orbit(tests[0]) == [1, 2] and orbit(complement(tests[0])) == [2, 1],
    )
    ck.check(
        'positive rational control',
        orbit(tests[1])[0] == Fraction(23, 5)
        and orbit(complement(tests[1]))[0] == Fraction(28, 23),
    )
    ck.check(
        'signed integer control',
        orbit(tests[2]) == [-5, -7, -10]
        and orbit(complement(tests[2]))
        == [Fraction(4, 5), Fraction(2, 5), Fraction(1, 5)],
    )
    dual_at_four = (2 * Fraction(1) - 1) / 3
    ck.check(
        'nonperiodic integer lift fails at four',
        4 // 2 == 2
        and dual_at_four == Fraction(1, 3)
        and (3 * dual_at_four + 1) / 2 == 1,
    )
    for record in fixture['rational_words']:
        w = word(record['word'])
        tests.append(w)
        d, c = data(w)
        e, f = data(complement(w))
        observed = {'D': d, 'C': c, 'g': gcd(d, c), 'E': e, 'F': f, 'h': gcd(e, f)}
        expected = {key: record[key] for key in observed}
        ck.check(
            'retained rational control ' + record['word'],
            observed == expected
            and primitive(w)
            and sum(w) < len(w) < 2 * sum(w)
            and min(orbit(w)) > 1
            and d // gcd(d, c) == 59
            and e % gcd(d, c) != 0,
        )
    for w in tests:
        paired_check(ck, w)
    w = word(fixture['rational_words'][0]['word'])
    e, fs = cuts(complement(w))
    ck.check(
        'complementary even edge is insufficient',
        w[0] == 1
        and fs[:3] == [130, 65, 569]
        and fs[0] % 5 == fs[1] % 5 == 0
        and fs[2] % 5 != 0,
    )
    n = fixture['modular_representatives']
    errors = [2 * n[(i + 1) % len(w)] - 3**bit * n[i] - bit for i, bit in enumerate(w)]
    ck.check(
        'positive parity representatives are only congruence rows',
        len(n) == len(w)
        and min(n) > 2
        and all(value % 2 == bit for value, bit in zip(n, w, strict=True))
        and all(error % 10 == 0 for error in errors)
        and any(error != 0 for error in errors)
        and e % 5 != 0,
    )
    h = reduce(gcd, fs)
    q = e // h
    zs = [f // h for f in fs]
    reciprocal_rows = all(
        Fraction(q, zs[(i + 1) % len(w)])
        == 2 * Fraction(q, zs[i]) / ((1 - bit) * Fraction(q, zs[i]) + 3 ** (1 - bit))
        for i, bit in enumerate(w)
    )
    ck.check(
        'reciprocal global denominator does not decrease',
        q == 943
        and min(zs) == 65
        and max(zs) == 4160
        and all(gcd(z, q) == 1 for z in zs)
        and lcm(*zs) > max(q, *zs)
        and reciprocal_rows,
    )


def check_small_cells(ck: Checker) -> None:
    """Check the complete finite remainder using proved monotonicity."""
    eligible = []
    failures = []
    covered = 0
    for k in range(2, 512):
        power = 3**k
        a = power.bit_length()
        end = min(2 * k, 512)
        if a >= end:
            continue
        eligible.append(k)
        covered += end - a
        if not 2**a - power > 3 ** (2 * k - a) - 1:
            failures.append((a, k))
    ck.check(
        'complete finite conductor remainder',
        eligible == list(range(3, 323)) and covered == 17000 and not failures,
        repr(failures),
    )
    ck.check(
        'finite endpoints and analytic induction base',
        3**322 < 2**511 < 3**323
        and (3**2).bit_length() == 4
        and 512 > 3 * (10 + 14 * 10),
    )
    print(
        f'Finite remainder: {len(eligible)} minimal-height checks cover '
        f'{covered} positive corridor cells below A=512.'
    )


def check_two_period(ck: Checker, parameters: list[int]) -> None:
    """Rebuild the long literal control independently of its two formulas."""
    p, q = parameters
    if min(p, q) < 8 or gcd(p, q) != 1:
        raise ValueError('two-period parameters outside the proved domain')
    size = 2 * p * q
    decoration = tuple(
        int(
            (j % 2 == 0 and (j // 2) % p == 0)
            or (j % 2 == 1 and ((j - 1) // 2) % q == 0)
        )
        for j in range(size)
    )
    exponents = tuple(
        exponent
        for j in range(size)
        for exponent in (2, 1, 2 + decoration[(j + 1) % size] - decoration[j])
    )
    w = tuple(bit for exponent in exponents for bit in (1,) + (0,) * (exponent - 1))
    d, cs = cuts(w)
    e, fs = cuts(complement(w))
    a, k = len(w), sum(w)
    g, h = gcd(d, cs[0]), gcd(e, fs[0])
    loss = g // gcd(g, h)
    ck.check(
        'literal primitive two-period input',
        parameters == [20, 21]
        and (a, k) == (4200, 2520)
        and primitive(w)
        and d > 0
        and min(cs) > d
        and 10 * cs[0] > 29 * d
        and cs[0] < 3 * d,
    )
    source_formula = Fraction(29, 2) * (
        Fraction(1, 5)
        + Fraction(27 ** (2 * p - 1), 32 ** (2 * p) - 27 ** (2 * p))
        + Fraction(32 * 27 ** (2 * q - 2), 32 ** (2 * q) - 27 ** (2 * q))
    )
    dual_formula = Fraction(89, 46) - Fraction(45, 2) * (
        Fraction(9 ** (2 * p - 1), 32 ** (2 * p) - 9 ** (2 * p))
        + Fraction(32 * 9 ** (2 * q - 2), 32 ** (2 * q) - 9 ** (2 * q))
    )
    ck.check(
        'two geometric formulas against literal carries',
        Fraction(cs[0], d) == source_formula and Fraction(fs[0], e) == dual_formula,
    )
    dual_lcm = lcm(32 ** (2 * p) - 9 ** (2 * p), 32 ** (2 * q) - 9 ** (2 * q))
    ck.check(
        'paired denominator and complete contents',
        reduce(gcd, cs) == g
        and reduce(gcd, fs) == h
        and dual_lcm
        == (32 ** (2 * p) - 9 ** (2 * p)) * (32 ** (2 * q) - 9 ** (2 * q)) // 943
        and dual_lcm % (e // h) == 0
        and d // g > 1
        and min(g, h) > 2 ** (a - 10 * (p + q) - 1),
    )
    ck.check(
        'full original content loss exceeds the allowed repair',
        gcd(d, e) == gcd(d, 3 ** (2 * k - a) - 1)
        and gcd(g, h) <= gcd(d, e)
        and loss**2 > 2**a
        and (d // g).bit_length() == 397
        and g.bit_length() == 3804
        and h.bit_length() == 3803
        and loss.bit_length() == 3711,
    )


def main() -> int:
    """Run every named obligation and return the accumulated failure status."""
    evidence_parser(__doc__, quick=False).parse_args()
    fixture = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )
    ck = Checker()
    check_controls(ck, fixture)
    check_small_cells(ck)
    check_two_period(ck, fixture['two_period_parameters'])
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
