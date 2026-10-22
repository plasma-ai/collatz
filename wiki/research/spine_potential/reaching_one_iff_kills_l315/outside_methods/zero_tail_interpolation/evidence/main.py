"""Exact completion, determinant, and auxiliary-value checks.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/\
reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence/main.py

Seeds 1..63, prefix times 0..48; all nonzero pair minors in this domain;
five explicit natural prefix controls; seventeen retained polynomial
certificates; nine companion pairs; two full-image determinant witnesses;
four affine quotient lifts; four same-orbit pd panels, two row-content
controls, five depth lifts and 38 ramp coefficients; small finite
lattice-saturation controls; the complete rational series of seed 3
and 64 coefficients of a two-place value control. Exact integers and
Fraction also check five common-orbit absolute bounds and nine pairs
for ternary matching, scalar and one-degree repairs, and the complete
content of their matched exact-error preimages. Two complete integer
defect spaces and sixteen blocks of a changed-carrier two-place model
check bounded-defect conditioning, both prefix valuations, positive
integral normalization and an exact real tail bound. Three actual-prefix
transports check full common content and the changed defect. Four signed
joint-tail combinations, nine three-coordinate trace determinants, and
38 literal ramp inverse rows check joint content, the determinant
factorization, exact real and integer norm weights, and a rank-dependent
residue comparison. Standard library
and tools, no files written, below 2 GiB and
normally a few seconds. Default and --quick have identical coverage.
No finite calculation decides eventual H1 or proves a uniform height bound.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from typing import NamedTuple

from util.companion_checks import check_companions
from util.controlled_matching_checks import check_controlled_matching
from util.depth_checks import check_depth_panels
from util.joint_tail_checks import check_joint_tail_norms
from util.matching_checks import check_matching
from util.relation_checks import check_relations

from tools import Checker, evidence_parser


def require(ok: bool, label: str) -> None:
    """Fail independently of Python assertion settings."""
    if not ok:
        raise ValueError(label)


def valuation(n: int, p: int) -> int:
    """Return the exact finite p-adic valuation."""
    require(n != 0, 'valuation of zero')
    n = abs(n)
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def core(n: int) -> int:
    """Remove all binary and ternary content."""
    return abs(n) // (2 ** valuation(n, 2) * 3 ** valuation(n, 3))


def step(x: int) -> int:
    """Apply the actual positive-integer shortcut map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


class State(NamedTuple):
    """Keep the endpoint, positive carry, and exact completion together."""

    t: int
    x: int
    carry: int
    ones: int
    depth: int
    contact: int
    z: Fraction
    scale: Fraction


def trajectory(n: int, length: int) -> list[State]:
    """Replay every actual state through the specified prefix length."""
    x, carry, ones = n, 0, 0
    result = []
    for t in range(length + 1):
        depth = valuation(x + 1, 2)
        result.append(
            State(
                t,
                x,
                carry,
                ones,
                depth,
                t + depth,
                -Fraction(carry + 2**t, 3**ones),
                Fraction(2**t, 3**ones),
            )
        )
        bit = x % 2
        carry = 3**bit * carry + bit * 2**t
        ones += bit
        x = step(x)
    return result


def determinant(rows: list[list[int]]) -> int:
    """Small exact determinant by permutation expansion."""
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        (-1) ** j * value * determinant([row[:j] + row[j + 1 :] for row in rows[1:]])
        for j, value in enumerate(rows[0])
    )


def minor(a: State, b: State) -> int:
    """Take the oriented minor of primitive completion pairs."""
    return b.z.numerator * a.z.denominator - a.z.numerator * b.z.denominator


def mixed(a: State, b: State, c: State) -> int:
    """Check the independent scale-coordinate determinant and its content."""
    rows = [[3**s.ones, -(s.carry + 2**s.t), 2**s.t] for s in (a, b, c)]
    value = determinant(rows)
    left, right = b.t - a.t - 1, c.t - b.t - 1
    expected = 2 ** (2 * b.t) * 3 ** (a.ones + right)
    expected -= 2 ** (a.t + c.t) * 3 ** (a.ones + left)
    require(value == expected, 'mixed determinant identity')
    if left == right:
        require(value == 0, 'equal-run zero determinant')
    else:
        require(valuation(value, 2) == min(2 * b.t, a.t + c.t), 'mixed v2')
        require(valuation(value, 3) == a.ones + min(left, right), 'mixed v3')
        require(
            core(value) == 3 ** abs(left - right) - 2 ** abs(left - right),
            'mixed stripped value',
        )
    return value


def coefficients(word: list[int]) -> list[int]:
    """Generate the exact zero-series coefficients for this finite prefix."""
    zeros = 0
    result = []
    for bit in word:
        result.append(0 if bit else 3**zeros)
        zeros += 1 - bit
    return result


def family(kind: str, length: int) -> list[int]:
    """Generate the specified control prefix without an H1 inference."""
    if kind == 'natural_27':
        return [s.x % 2 for s in trajectory(27, length - 1)]
    require(kind in ('ramp', 'odd_ramp', 'free_valley'), 'unknown word family')
    word: list[int] = []
    j = 0
    while len(word) < length:
        if kind == 'ramp':
            word += [1] * (5 + j) + [0]
        elif kind == 'odd_ramp':
            word += [1] * (5 + 2 * j) + [0]
        else:
            d = 20 + 2 * j
            interior = [int((k * k + 3 * k + j) % 7 < 4) for k in range(d // 2 - 2)]
            word += [1] * d + [0] + interior + [0]
        j += 1
    return word[:length]


def convolution(a: list[int], b: list[int], length: int) -> list[int]:
    """Multiply polynomials or series modulo the indicated power of X."""
    out = [0] * length
    for i, x in enumerate(a[:length]):
        if x:
            for j, y in enumerate(b[: length - i]):
                if y:
                    out[i + j] += x * y
    return out


def evaluate(p: list[int], degree: int) -> int:
    """Evaluate at 2/3 after clearing the common degree denominator."""
    require(len(p) <= degree + 1, 'polynomial exceeds degree bound')
    return sum(x * 2**j * 3 ** (degree - j) for j, x in enumerate(p))


def prefix_seed(word: list[int], extra: int = 0) -> int:
    """Solve the cylinder congruence, optionally prescribing endpoint zeros."""
    carry = ones = 0
    for t, bit in enumerate(word):
        carry = 3**bit * carry + bit * 2**t
        ones += bit
    modulus = 2 ** (len(word) + extra)
    residue = -carry * pow(3**ones, -1, modulus) % modulus
    return residue or modulus


def check_census(checks: Checker) -> None:
    """Check all declared pairs, mixed triples, and small Veronese rows."""
    pairs = zeros = triples = veronese = even_gaps = 0
    for n in range(1, 64):
        states = trajectory(n, 48)
        gaps = [Fraction(0)]
        c = coefficients([s.x % 2 for s in states])
        partial = Fraction(0)
        quotient = Fraction(0)
        for s in states:
            require(3**s.ones * n + s.carry == 2**s.t * s.x, 'positive carry')
            g = gcd(s.carry + 2**s.t, 3**s.ones)
            require(g == gcd(s.x + 1, 3**s.ones), 'primitive common content')
            h = (s.x + 1) // (2**s.depth * g)
            require(h > 0 and h % 2 == 1, 'positive odd quotient')
            require(
                n * s.z.denominator - s.z.numerator == 2**s.contact * h,
                'primitive natural contact',
            )
            require(s.z == -1 - partial, 'zero-series partial sum')
            if s.t < 48:
                quotient = (3 * quotient + c[s.t] + (n + 1 if s.t == 0 else 0)) / 2
                following = states[s.t + 1]
                require(
                    quotient.denominator == 1 and quotient > 0,
                    'integral positive quotient',
                )
                expected = Fraction(3) ** (following.t - following.ones - 1) * (
                    following.x + 1
                )
                require(quotient == expected, 'quotient endpoint normalization')
                require(
                    valuation(quotient.numerator, 2) == following.depth,
                    'quotient depth',
                )
            if s.x % 2 == 0:
                partial += s.scale
            gaps.append(partial)
        for i, j in combinations(range(49), 2):
            a, b = states[i], states[j]
            if a.contact == b.contact:
                require(a.z == b.z, 'constant odd-run completion')
                continue
            value = minor(a, b)
            require(a.contact < b.contact, 'increasing contacts')
            require(valuation(value, 2) == a.contact, 'pair v2')
            require(a.z - b.z == gaps[j] - gaps[i], 'real zero-gap sum')
            s, u = valuation(a.z.denominator, 3), valuation(b.z.denominator, 3)
            if s != u:
                require(valuation(value, 3) == min(s, u), 'unequal-denominator v3')
            bound = Fraction(
                a.z.denominator * b.z.denominator * (2 ** (b.t - a.contact) - 1),
                3 ** (a.ones + a.depth + valuation(value, 3)),
            )
            require(core(value) <= bound, 'pair real upper bound')
            pairs += 1
            if j == i + 1:
                require(core(value) == 1, 'single-zero saturation')
                zeros += 1
        zz = [s for s in states if s.x % 2 == 0]
        for a, b, cstate in zip(zz, zz[1:], zz[2:]):
            mixed(a, b, cstate)
            triples += 1
        distinct = [states[0]]
        for s in states[1:]:
            if s.contact != distinct[-1].contact:
                distinct.append(s)
        for degree in range(1, 5):
            chosen = distinct[: degree + 1]
            require(len(chosen) == degree + 1, 'Veronese row coverage')
            rows = [
                [
                    s.z.numerator**j * s.z.denominator ** (degree - j)
                    for j in range(degree + 1)
                ]
                for s in chosen
            ]
            expected = prod(minor(a, b) for a, b in combinations(chosen, 2))
            require(determinant(rows) == expected, 'Veronese factorization')
            veronese += 1
        for s in states:
            if s.x % 2 == 0:
                continue
            end = s.contact
            while end < 49 and states[end].x % 2 == 0:
                end += 1
            if end >= 49:
                continue
            e = end - s.contact
            require(e > 0, 'following even gap')
            require(
                core(minor(s, states[end]))
                == (2**e - 1) // 3 ** valuation(2**e - 1, 3),
                'entire even-gap saturation',
            )
            even_gaps += 1
    checks.check(
        'complete finite pair and mixed census',
        (pairs, zeros, triples, veronese) == (72119, 1512, 1417, 252),
        f'{pairs} pairs; {zeros} single zeros; {triples} triples; {even_gaps} even gaps',
    )


def check_prefix_controls(checks: Checker) -> None:
    """Replay five deep natural prefixes without asserting eventual H1."""
    for depths in ((4, 5, 6), (8, 9, 10), (20, 21, 22), (20, 22, 24), (20, 30, 40)):
        word: list[int] = []
        zero_times = []
        for d in depths:
            word += [1] * d
            zero_times.append(len(word))
            word.append(0)
        n = prefix_seed(word, 3 * sum(word))
        states = trajectory(n, len(word))
        require([s.x % 2 for s in states[:-1]] == word, 'actual natural prefix')
        a, b, c = (states[t] for t in zero_times)
        require(core(minor(a, b)) == core(minor(b, c)) == 1, 'deep pair saturation')
        require(
            core(mixed(a, b, c))
            == 3 ** abs(depths[1] - depths[2]) - 2 ** abs(depths[1] - depths[2]),
            'deep mixed saturation',
        )
    checks.check('five prescribed deep profiles are actual natural prefixes', True)


def majorant(a: list[int], n: int) -> int:
    """Bound the auxiliary value at the positive integer n+1."""
    return sum(abs(x) * (n + 1) ** j for j, x in enumerate(a))


def hankel_odd(c: list[int], order: int) -> bool:
    """Compute the leading Hankel determinant modulo two by exact row XOR."""
    rows = [sum((c[i + j] % 2) << j for j in range(order)) for i in range(order)]
    for j in range(order):
        pivot = next((i for i in range(j, order) if (rows[i] >> j) & 1), None)
        if pivot is None:
            return False
        rows[pivot], rows[j] = rows[j], rows[pivot]
        for i in range(j + 1, order):
            if (rows[i] >> j) & 1:
                rows[i] ^= rows[j]
    return True


def check_auxiliaries(checks: Checker) -> None:
    """Verify stored polynomial coefficients and their finite certificates."""
    path = Path(__file__).with_name('assets') / 'auxiliaries.json'
    witnesses = json.loads(path.read_text())['witnesses']
    require(len(witnesses) == 17, 'retained auxiliary coverage')
    for witness in witnesses:
        degree, contact = witness['degree'], witness['contact']
        ps = witness['polynomials']
        word = family(witness['family'], contact)
        c = coefficients(word)
        if witness['construction'] == 'odd_hankel_pade':
            require(contact == 2 * degree and hankel_odd(c, degree), 'odd Hankel index')
            require(
                len(ps) == 2 and len(ps[0]) <= degree and ps[1][0] % 2 == 1,
                'normal Pade degree and odd constant',
            )
        powers = [[1] + [0] * (contact - 1)]
        for _ in range(1, len(ps)):
            powers.append(convolution(powers[-1], c, contact))
        residual = [0] * contact
        for p, f in zip(ps, powers):
            require(
                all(isinstance(x, int) for x in p), 'integer auxiliary coefficients'
            )
            for k, value in enumerate(convolution(p, f, contact)):
                residual[k] += value
        require(not any(residual), 'formal auxiliary contact')
        values = [(-1) ** j * evaluate(p, degree) for j, p in enumerate(ps)]
        g = gcd(*values)
        require(
            g > 0 and g == witness['content'],
            'nonzero specialization and exact common content',
        )
        a = [x // g for x in values]
        exponent = contact - valuation(g, 2)
        if witness['construction'] == 'odd_hankel_pade':
            require(
                values[1] % 2 == 1 and exponent == contact,
                'normal Pade has no binary loss',
            )
        require(
            a == witness['primitive_values'] and exponent == witness['binary_exponent'],
            'primitive auxiliary',
        )
        require(gcd(*a) == 1, 'full primitive content removed')
        require(
            max(abs(x) for x in a).bit_length() == witness['height_bits'],
            'evaluated height',
        )
        require(
            max(abs(x) for p in ps for x in p).bit_length()
            == witness['coefficient_bits'],
            'coefficient height',
        )
        cert = witness['root_certificate']
        if cert == 'one_sign':
            require(
                all(x >= 0 for x in a) or all(x <= 0 for x in a),
                'one-sign nonvanishing',
            )
        elif cert == 'quadratic_nonsquare':
            require(len(a) == 3 and a[2] != 0, 'quadratic nonvanishing degree')
            discriminant = a[1] ** 2 - 4 * a[0] * a[2]
            require(
                discriminant < 0 or isqrt(discriminant) ** 2 != discriminant,
                'nonsquare discriminant',
            )
        else:
            require(cert == 'none', 'unknown root certificate')
        least = prefix_seed(word)
        require(
            least == witness['least_positive_prefix_seed'], 'independent prefix residue'
        )
        value = sum(x * (least + 1) ** j for j, x in enumerate(a))
        require(
            value % 2**exponent == 0, 'auxiliary divisibility on its actual prefix seed'
        )
        bound = witness['excluded_through_n']
        if cert != 'none':
            require(
                bound == 0 or majorant(a, bound) < 2**exponent,
                'strict finite exclusion bound',
            )
            require(
                majorant(a, bound + 1) >= 2**exponent, 'maximal bound for this majorant'
            )
            require(
                bound < least,
                'finite bound does not exclude a compatible natural prefix',
            )
        if witness['family'] == 'natural_27':
            require(
                least == 27 and bound == 26 and value != 0,
                'natural-27 boundary control',
            )
        checks.check(
            f'{witness["family"]} {witness["construction"]} D={degree} M={contact}',
            True,
            f'E={exponent}; height bits={witness["height_bits"]}; excludes through {bound}',
        )
    p, q = [0, 1], [1, 0, -3]
    require(
        convolution(p, [1, 0, -3], 5) == convolution(q, [0, 1], 5),
        'cycle formal identity',
    )
    aa, bb = evaluate(p, 2), evaluate(q, 2)
    common = gcd(aa, bb)
    require((aa // common, bb // common) == (2, -1), 'cycle primitive values')
    require(aa + 2 * bb == 0, 'infinite contact may vanish at a natural seed')
    checks.check('exact cycle rational-root control', True)
    c = coefficients(family('odd_ramp', 100))
    require(all(c[k] == 0 for k in range(0, 100, 2)), 'odd-run control support')
    require(
        all(not hankel_odd(c, r) for r in range(1, 50, 2)), 'odd-order Hankel control'
    )
    checks.check('finite check of the no-adjacent-odd-Hankel control', True)


def check_saturation(checks: Checker) -> None:
    """Construct the full projected image in the declared small cases."""
    count = 0
    for contact in (1, 2, 7):
        degree = contact
        modulus = 2**contact
        c = coefficients(family('natural_27', contact))
        alpha = (
            sum(x * 2**k * pow(3**k, -1, modulus) for k, x in enumerate(c)) % modulus
        )
        u = pow(3**degree, -1, 2**degree)
        v = (1 - u * 3**degree) // 2**degree
        for rank in (1, 2):
            powers = [[1] + [0] * (contact - 1)]
            for _ in range(rank):
                powers.append(convolution(powers[-1], c, contact))
            for values in product((-3, 0, 2), repeat=rank):
                target = [
                    -sum(b * alpha**j for j, b in enumerate(values, 1)) + 2 * modulus,
                    *values,
                ]
                ps = [[0] * (degree + 1)]
                for b in values:
                    ps.append([u * b] + [0] * (degree - 1) + [v * b])
                for j in range(1, rank + 1):
                    for k, x in enumerate(convolution(ps[j], powers[j], contact)):
                        ps[0][k] -= x
                error = target[0] - evaluate(ps[0], degree)
                require(error % modulus == 0, 'saturation correction divisibility')
                ps[0][contact] = error // modulus
                residual = [0] * contact
                for p, f in zip(ps, powers):
                    for k, x in enumerate(convolution(p, f, contact)):
                        residual[k] += x
                require(not any(residual), 'saturation formal coefficient contact')
                require(
                    [evaluate(p, degree) for p in ps] == target,
                    'full projected evaluation image',
                )
                count += 1
    checks.check('small exact projected-lattice saturation controls', count == 36)


def check_projection_bases(checks: Checker) -> None:
    """Check full odd-saturated images below half the contact degree."""
    path = Path(__file__).with_name('assets') / 'projection_bases.json'
    witnesses = json.loads(path.read_text())['witnesses']
    require(len(witnesses) == 2, 'projection basis coverage')
    for witness in witnesses:
        degree, contact = witness['degree'], witness['contact']
        require((degree, contact) == (48, 97), 'projection basis parameters')
        word = family(witness['family'], contact)
        c = coefficients(word)
        powers = [[1] + [0] * (contact - 1), c, convolution(c, c, contact)]
        rows = []
        for ps in witness['polynomial_tuples']:
            require(len(ps) == 3, 'quadratic basis degree')
            residual = [0] * contact
            for p, f in zip(ps, powers):
                require(all(isinstance(x, int) for x in p), 'integer basis polynomials')
                for k, x in enumerate(convolution(p, f, contact)):
                    residual[k] += x
            require(not any(residual), 'basis formal contact')
            rows.append([(-1) ** j * evaluate(p, degree) for j, p in enumerate(ps)])
        require(rows == witness['evaluated_rows'], 'basis exact evaluations')
        require(len(rows) == 3, 'projection rank witness count')
        value = determinant(rows)
        require(value == witness['determinant'], 'projection exact determinant')
        require(valuation(value, 2) == contact, 'full odd-saturated projection image')
        seed = prefix_seed(word)
        require(
            all(
                sum(a * (seed + 1) ** j for j, a in enumerate(row)) % 2**contact == 0
                for row in rows
            ),
            'basis congruence lattice inclusion',
        )
        checks.check(f'{witness["family"]} full primitive image at D=48, M=97', True)


def main() -> int:
    """Run every retained finite check and return the harness status."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_census(checks)
    check_prefix_controls(checks)
    check_auxiliaries(checks)
    check_saturation(checks)
    check_projection_bases(checks)
    check_companions(checks)
    check_depth_panels(checks)
    check_relations(checks)
    check_matching(checks)
    check_controlled_matching(checks)
    check_joint_tail_norms(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
