#!/usr/bin/env python3
"""Checks for L13541 (ramps with a phase of period at most three, and two families of words).

The tape has run lengths d_j = 4j + 5 + b_j with one even step after each
run, b_0 = 0 and bits b_j of period h on the indices j >= 1; p_s = d_1 + ...
+ d_s; f = sum_(a>=0) 2^a (2/3)^(p_a) in Q_2, and the 2-adic integer with the
word is -32 f/243 - 1. With q = 3/2,
W_s(X) = q^(p_s) X - sum_(a<=s) 2^a q^(p_s - p_a) and
Z_n(X) = det[W_(i+hj)(X)], 0 <= i, j < n. Everything is exact: rational
arithmetic, residues modulo a power of 2 for the 2-adic values, and integer
comparisons for the margins.

Checks:

1. The phase identity e(i + hj, r) = e(i, r) + 4 h r j, with
   e(s, r) = p_(s+r) - p_s - p_r, for every phase of period h = 1, 2, 3
   and i, j, r < 30; it fails for the phase 0010 read with h = 3.
2. The series. For each of the 14 phases, modulo 2^1400, the integer
   -32 f/243 - 1 follows the word through its first 15 runs.
3. The determinant, for h = 1, 2, 3, every phase and n = 1, ..., 5 (to 3
   with --quick): v_2(Z_n(f)) = (h+1) n (n-1)/2 + R_n;
   P_n = 2^(E_n) 3^(-Q_n) Z_n has integer coefficients and
   v_2(P_n(f)) = V_n; and V_n - log2 ||P_n||_1 >= delta_h n^3 - 13 n^2.
   On the phase 001 the values of V_n are 10, 115, 402, 950, 1845. The
   coefficients of P_n are coprime to 3 at n <= 2 and share a factor 3 at
   n >= 3: the power Q_n is not the whole common power. And the formulas
   give (R_n, Q_n, V_n) = (18060, 5010, 40860), (39944, 17072, 124820),
   (49100, 25278, 196668) on the phases 0, 10, 010 at n = 20, 24, 24.
4. The explicit bounds, for every phase with h <= 3 and n <= 300:
   R_n >= (2/3)(h+2) n^3 + 5 n^2; E_n <= (2/3)(h+1)^2 n^3 + (h+1)(3-h) n^2;
   Q_n >= (2/3) h n^3 - 8 n^2; and
   u + p_u + R_n - R_(n-1) <= 2 (h^2+3h+3) n^2 + 8 n with u = (h+1)(n-1).
   For 6 <= k <= 600 and n the largest integer with
   (h^2+3h+3) n^2 <= k^2: p_(k-1) + k > u + p_u + R_n - R_(n-1).
5. The constants, in ball arithmetic: delta_h for h = 1, ..., 6 (positive
   exactly at h <= 3), 3^13 < 2^21, delta_h/(h^2+3h+3) at h <= 3, and the
   coefficient of the family, 4096 delta_3/21 > 2 log2 3 + 1.
6. A finite prefix. For the phases 0, 01 and 001 and k = 12 runs: the least
   positive integer x with the first k runs is found from the series and
   confirmed by iteration; with n as in check 4,
   v_2(P_n(-243 (x+1)/32)) = V_n and 2^(V_n) <= (243 (x+1)/32)^n ||P_n||_1.
7. Period four, a control: for the phase 0001 and n <= 5 the valuation
   formula holds, P_n is integral, and the margin with Q_n is negative at
   n = 3, 4, 5.
8. The family. A word with the triple 011 on the indices 0, 1, 2 and 001
   after it, through 9 runs: its least positive start x, the state x_3 at
   the start of run 3, and the rational z = (2^(S'+3) x_3 - C')/3^(S')
   pulled back along the reference 001. Then z follows the reference
   through 9 runs and passes through x_3; 0 <= C' <= 2^3 3^(S');
   2^S (x_3 + 1) <= 3^S (x + 1); and the height of -243 (z+1)/32 is at
   most 2^(b(x) + 13) 3^(2 * 9 + 12).
9. A window in the middle of a word. For run lengths 4 (s + l) + 5 + b_l
   with alternating bits, at s = 3, 6, both phases and n <= 4: the
   valuation, the integrality with
   Q_n = sum (4 s m_j + 4 m_j (n-1+j) - 6 m_j^2 + 3 m_j), m_j = floor(2j/3),
   and the margin delta_2 n^3 + w s n^2 - 24 n^2 - 12 s n; the bounds of
   section 7 of the proof for s <= 196 and n <= 200; the sizes
   K = ceil(29 s/10), n = floor(7 s/9) for 128 <= s < 20000; and the
   constants of (22).
10. The class with switches, on four choices of e_3, ..., e_6: the only
    equal neighbouring bits are at the s_m; the ratios of the s_m; and at
    most 7 L + 67 factors of length L at four lengths.

The margin of check 3 is the integer inequality
2^(3 V_n - 2 (h^2+3h+3) n^3 + 39 n^2) 3^(2 (h^2+h+1) n^3) >= ||P_n||_1^3.

What the run cannot show: the claim is for every n and every k; the run
tests its formulas at small sizes and its bounds on a range. The program
reads no input and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13541_periodic_phase_ramp_exclusion/evidence/main.py

Runtime: about a minute; a few seconds with --quick.
"""

from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

Q = Fraction(3, 2)
PERIODS = (1, 2, 3)


def bit(pattern: tuple[int, ...], a: int) -> int:
    """Return b_a: 0 at a = 0, and the pattern repeated on a >= 1."""
    return 0 if a == 0 else pattern[(a - 1) % len(pattern)]


def phases(bits: list[int], count: int) -> list[int]:
    """Return p_0, ..., p_count for run lengths 4a + 5 + bits[a]."""
    out = [0]
    for a in range(1, count + 1):
        out.append(out[-1] + 4 * a + 5 + bits[a])
    return out


def periodic(pattern: tuple[int, ...], count: int) -> list[int]:
    """Return the bits b_0, ..., b_count of a periodic phase."""
    return [bit(pattern, a) for a in range(count + 1)]


def name(pattern: tuple[int, ...]) -> str:
    """Return the phase as a string of digits."""
    return ''.join(map(str, pattern))


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Return the determinant of a square rational matrix."""
    size = len(matrix)
    rows = [row[:] for row in matrix]
    det = Fraction(1)
    for col in range(size):
        pivot = next((r for r in range(col, size) if rows[r][col] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            det = -det
        det *= rows[col][col]
        for r in range(col + 1, size):
            if rows[r][col] != 0:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return det


def interpolate(values: list[Fraction]) -> list[Fraction]:
    """Return the coefficients of the polynomial of degree below len(values) with P(k) = values[k]."""
    size = len(values)
    coeffs = [Fraction(0)] * size
    for k, value in enumerate(values):
        basis = [Fraction(1)]
        denom = Fraction(1)
        for other in range(size):
            if other != k:
                basis = [(basis[i - 1] if i else 0) - other * (basis[i] if i < len(basis) else 0)
                         for i in range(len(basis) + 1)]
                denom *= k - other
        for i, c in enumerate(basis):
            coeffs[i] += value * c / denom
    return coeffs


def grid_polynomial(p: list[int], n: int, h: int) -> list[Fraction]:
    """Return the coefficients in X of Z_n(3/2, X)."""
    top = (h + 1) * n
    slopes = {s: Q ** p[s] for s in range(top)}
    consts = {s: -sum(2**a * Q ** (p[s] - p[a]) for a in range(s + 1)) for s in range(top)}
    values = []
    for x in range(n + 1):
        matrix = [[slopes[i + h * j] * x + consts[i + h * j] for j in range(n)] for i in range(n)]
        values.append(determinant(matrix))
    return interpolate(values)


def source(p: list[int], bits: int) -> int:
    """Return f modulo 2^bits."""
    modulus = 1 << bits
    inverse3 = pow(3, -1, modulus)
    total, a = 0, 0
    while a + p[a] < bits:
        total = (total + pow(2, a + p[a], modulus) * pow(inverse3, p[a], modulus)) % modulus
        a += 1
    return total


def valuation(number: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (abs(number) & -abs(number)).bit_length() - 1


def valuation_at(coeffs: list[int], point: int, bits: int) -> int:
    """Return the 2-adic valuation of an integer polynomial at a point known modulo 2^bits, or -1."""
    modulus = 1 << bits
    value = 0
    for c in reversed(coeffs):
        value = (value * point + c) % modulus
    return valuation(value) if value else -1


def formula_r(bits: list[int], p: list[int], n: int, h: int) -> int:
    """Return R_n = sum_(r<=n) [r + p_r + 4 (h+1) (n-r) r + c(n-r, r)]."""
    prefix = [0]
    for a in range(1, n + 1):
        prefix.append(prefix[-1] + bits[a])
    return sum(r + p[r] + 4 * (h + 1) * (n - r) * r + prefix[n] - prefix[n - r] - prefix[r]
               for r in range(1, n + 1))


def formula_e(p: list[int], n: int, h: int) -> int:
    """Return E_n = sum_(i<n) p_((h+1) i)."""
    return sum(p[(h + 1) * i] for i in range(n))


def formula_q(n: int, h: int) -> int:
    """Return Q_n."""
    total = 0
    for j in range(n):
        m = (h * j) // (h + 1)
        total += 4 * m * (n - 1 + (h - 1) * j) - 2 * (h + 1) * m * m + (7 - 2 * h) * m
    return total


def integer_form(p: list[int], n: int, h: int) -> list[int] | None:
    """Return the coefficients of P_n, or None when they are not integers."""
    scale = Fraction(2 ** formula_e(p, n, h), 3 ** formula_q(n, h))
    scaled = [c * scale for c in grid_polynomial(p, n, h)]
    return [int(c) for c in scaled] if all(c.denominator == 1 for c in scaled) else None


def dominates(two: int, three: int, norm: int, power: int) -> bool:
    """Return whether 2^two 3^three >= norm^power, in integers."""
    left, right = 3**three, norm**power
    if two >= 0:
        left *= 2**two
    else:
        right *= 2 ** (-two)
    return left >= right


def size_for(k: int, h: int) -> int:
    """Return the largest n with (h^2 + 3h + 3) n^2 <= k^2."""
    return math.isqrt(k * k // (h * h + 3 * h + 3))


def follows(start: int, bits: list[int], runs: int) -> bool:
    """Return whether the positive integer start has the first runs of the word, each with its even step."""
    value = start
    for j in range(runs):
        for _ in range(4 * j + 5 + bits[j]):
            if value % 2 == 0:
                return False
            value = (3 * value + 1) // 2
        if value % 2:
            return False
        value //= 2
    return True


def least_start(bits: list[int], p: list[int], runs: int) -> int:
    """Return the least positive integer with the first runs of the word."""
    steps = 5 + p[runs - 1] + runs
    modulus = 1 << steps
    return (-32 * source(p, steps) * pow(243, -1, modulus) - 1) % modulus


def check_identity(checker: Checker) -> None:
    """Check the phase identity for every periodic phase, and its failure off the period."""
    good = True
    for h in PERIODS:
        for pattern in itertools.product((0, 1), repeat=h):
            p = phases(periodic(pattern, 200), 200)
            good = good and all(
                p[i + h * j + r] - p[i + h * j] == p[i + r] - p[i] + 4 * h * r * j
                for i in range(30) for j in range(30 // h) for r in range(1, 30))
    checker.check('e(i + hj, r) = e(i, r) + 4 h r j for all 14 phases of period 1, 2, 3', good)
    p = phases(periodic((0, 0, 1, 0), 200), 200)
    bad = any(p[i + 3 * j + r] - p[i + 3 * j] != p[i + r] - p[i] + 12 * r * j
              for i in range(8) for j in range(8) for r in range(1, 8))
    checker.check('the identity with h = 3 fails for the phase 0010', bad)


def check_series(checker: Checker) -> None:
    """Check that -32 f/243 - 1 has the word, for every phase."""
    size = 1400
    modulus = 1 << size
    good, used = True, 0
    for h in PERIODS:
        for pattern in itertools.product((0, 1), repeat=h):
            bits = periodic(pattern, 400)
            p = phases(bits, 400)
            value = (-32 * source(p, size) * pow(243, -1, modulus) - 1) % modulus
            steps = 0
            for j in range(15):
                for _ in range(4 * j + 5 + bits[j]):
                    good = good and value % 2 == 1
                    value = (3 * value + 1) // 2
                    steps += 1
                good = good and value % 2 == 0
                value //= 2
                steps += 1
            used = max(used, steps)
    checker.check(f'-32 f/243 - 1 follows the word through 15 runs, all 14 phases (at most {used} steps, modulo 2^1400)',
                  good and used <= size - 40)


def determinant_data(bits: list[int], p: list[int], n: int, h: int) -> tuple[bool, bool, int, int, int]:
    """Return (valuation ok, integral, V_n, norm of P_n, power of 3 left in P_n) for one size."""
    r_n = formula_r(bits, p, n, h)
    v_n = formula_e(p, n, h) + (h + 1) * n * (n - 1) // 2 + r_n
    form = integer_form(p, n, h)
    if form is None:
        return False, False, v_n, 0, 0
    size = v_n + 400
    exact = valuation_at(form, source(p, size), size) == v_n and form[-1] != 0
    common, left = math.gcd(*form), 0
    while common % 3 == 0:
        common //= 3
        left += 1
    return exact, True, v_n, sum(abs(c) for c in form), left


def check_determinant(checker: Checker, top: int) -> None:
    """Check the valuation, the integrality and the margin for n up to top."""
    good_value, good_form, good_margin, good_left = True, True, True, True
    pinned = []
    for h in PERIODS:
        cubic, norm_cubic = 2 * (h * h + 3 * h + 3), 2 * (h * h + h + 1)
        for pattern in itertools.product((0, 1), repeat=h):
            bits = periodic(pattern, (h + 1) * top + 800)
            p = phases(bits, (h + 1) * top + 800)
            for n in range(1, top + 1):
                exact, integral, v_n, norm, left = determinant_data(bits, p, n, h)
                good_value = good_value and exact
                good_form = good_form and integral
                good_left = good_left and (left > 0 if n >= 3 else left == 0)
                if integral:
                    good_margin = good_margin and dominates(
                        3 * v_n - cubic * n**3 + 39 * n * n, norm_cubic * n**3, norm, 3)
                if pattern == (0, 0, 1):
                    pinned.append(v_n)
    checker.check(f'h <= 3, all 14 phases, n <= {top}: v_2(Z_n(f)) = (h+1) n (n-1)/2 + R_n and v_2(P_n(f)) = V_n',
                  good_value)
    checker.check(f'h <= 3, all 14 phases, n <= {top}: P_n has integer coefficients', good_form)
    checker.check(f'h <= 3, all 14 phases, n <= {top}: V_n - log2 ||P_n||_1 >= delta_h n^3 - 13 n^2', good_margin)
    checker.check(f'h <= 3, all 14 phases, n <= {top}: the coefficients of P_n are coprime to 3 at n <= 2'
                  ' and have a common factor 3 at n >= 3', good_left)
    expected = [10, 115, 402, 950, 1845][:top]
    checker.check(f'on the phase 001 the values of V_n = v_2(P_n(f)) are {pinned}', pinned == expected)
    triples = []
    for pattern, n in (((0,), 20), ((1, 0), 24), ((0, 1, 0), 24)):
        h = len(pattern)
        bits = periodic(pattern, (h + 1) * n + 10)
        p = phases(bits, (h + 1) * n + 10)
        r_n = formula_r(bits, p, n, h)
        triples.append((r_n, formula_q(n, h), formula_e(p, n, h) + (h + 1) * n * (n - 1) // 2 + r_n))
    checker.check(f'the formulas give (R_n, Q_n, V_n) = {triples} on the phases 0, 10, 010 at n = 20, 24, 24',
                  triples == [(18060, 5010, 40860), (39944, 17072, 124820), (49100, 25278, 196668)])


def check_bounds(checker: Checker) -> None:
    """Check the explicit bounds of the proof on a range."""
    good, good_threshold = True, True
    for h in PERIODS:
        quad = h * h + 3 * h + 3
        for pattern in itertools.product((0, 1), repeat=h):
            bits = periodic(pattern, 1300)
            p = phases(bits, 1300)
            steps = [0]
            for n in range(1, 301):
                r_n = formula_r(bits, p, n, h)
                e_n = formula_e(p, n, h)
                q_n = formula_q(n, h)
                u = (h + 1) * (n - 1)
                steps.append(u + p[u] + r_n - formula_r(bits, p, n - 1, h))
                good = (good
                        and 3 * r_n >= 2 * (h + 2) * n**3 + 15 * n * n
                        and 3 * e_n <= 2 * (h + 1) ** 2 * n**3 + 3 * (h + 1) * (3 - h) * n * n
                        and 3 * q_n >= 2 * h * n**3 - 24 * n * n
                        and steps[n] <= 2 * quad * n * n + 8 * n)
            for k in range(6, 601):
                n = size_for(k, h)
                good_threshold = good_threshold and n >= 1 and p[k - 1] + k > steps[n]
    checker.check('h <= 3, all phases, n <= 300: the four explicit bounds for R_n, E_n, Q_n and the threshold', good)
    checker.check('h <= 3, all phases, 6 <= k <= 600: p_(k-1) + k exceeds the threshold at the size n(k)',
                  good_threshold)


def check_constants(checker: Checker) -> None:
    """Check the constants in ball arithmetic."""
    ctx.prec = 200
    alpha = arb(3).log() / arb(2).log()
    delta = {h: arb(2) / 3 * (h * h + 3 * h + 3 - alpha * (h * h + h + 1)) for h in range(1, 7)}
    checker.check('3^13 < 2^21 and 2^31 < 3^21', 3**13 < 2**21 and 2**31 < 3**21)
    checker.check('delta_1 = 1.4967..., delta_2 = 1.2701..., delta_3 = 0.2636...',
                  bool(abs(delta[1] - arb('1.4967')) < arb('1e-4'))
                  and bool(abs(delta[2] - arb('1.2701')) < arb('1e-4'))
                  and bool(abs(delta[3] - arb('0.2636')) < arb('1e-4')))
    checker.check('delta_h < 0 for h = 4, 5, 6', all(bool(delta[h] < 0) for h in (4, 5, 6)))
    checker.check('delta_h/(h^2+3h+3) = 0.2138..., 0.0976..., 0.01255... at h = 1, 2, 3',
                  bool(abs(delta[1] / 7 - arb('0.2138')) < arb('1e-4'))
                  and bool(abs(delta[2] / 13 - arb('0.0977')) < arb('1e-4'))
                  and bool(abs(delta[3] / 21 - arb('0.01255')) < arb('1e-5')))
    checker.check('4096 delta_3/21 > 2 log2 3 + 1', bool(4096 * delta[3] / 21 > 2 * alpha + 1))


def check_prefix(checker: Checker) -> None:
    """Check the finite clause on the least starts with 12 runs."""
    k = 12
    for pattern in ((0,), (0, 1), (0, 0, 1)):
        h = len(pattern)
        bits = periodic(pattern, 900)
        p = phases(bits, 900)
        n = size_for(k, h)
        start = least_start(bits, p, k)
        good = start > 0 and follows(start, bits, k) and (start + 1) % 32 == 0
        bank = 243 * ((start + 1) // 32)
        form = integer_form(p, n, h)
        v_n = formula_e(p, n, h) + (h + 1) * n * (n - 1) // 2 + formula_r(bits, p, n, h)
        number = sum(c * (-bank) ** i for i, c in enumerate(form))
        exact = number != 0 and valuation(number) == v_n
        size = 2**v_n <= bank**n * sum(abs(c) for c in form)
        checker.check(
            f'phase {name(pattern)}, k = {k}, n = {n}: the least start has {start.bit_length()} bits;'
            f' v_2(P_n(X)) = V_n = {v_n}; 2^V <= H(X)^n ||P_n||_1',
            good and exact and size,
        )


def check_period_four(checker: Checker, top: int) -> None:
    """Check the control at period four."""
    h, pattern = 4, (0, 0, 0, 1)
    bits = periodic(pattern, 5 * top + 800)
    p = phases(bits, 5 * top + 800)
    good, margins = True, []
    for n in range(1, top + 1):
        exact, integral, v_n, norm, _ = determinant_data(bits, p, n, h)
        good = good and exact and integral
        margins.append(v_n - norm.bit_length())
    checker.check(f'period 4, phase 0001, n <= {top}: the valuation formula and the integrality hold', good)
    checker.check(f'period 4, phase 0001: V_n minus the bit length of the norm is {margins}; negative from n = 3',
                  all(m < 0 for m in margins[2:]) and all(m > 0 for m in margins[:2]))


def check_family(checker: Checker) -> None:
    """Check the pull-back of a member of the family along the reference."""
    runs, cut = 9, 3
    member = [0, 1, 1] + [0, 0, 1] * 400
    reference = [0, 0, 1] * 401
    p = phases(member, 900)
    start = least_start(member, p, runs)
    good = start > 0 and follows(start, member, runs)
    value = start
    for j in range(cut):
        for _ in range(4 * j + 5 + member[j]):
            value = (3 * value + 1) // 2
        value //= 2
    odd = sum(4 * j + 5 + member[j] for j in range(cut))
    odd_ref = sum(4 * j + 5 + reference[j] for j in range(cut))
    slope, const, denom = 1, 0, 1
    for j in range(cut):
        for _ in range(4 * j + 5 + reference[j]):
            slope, const, denom = 3 * slope, 3 * const + denom, 2 * denom
        denom *= 2
    good = good and slope == 3**odd_ref and denom == 2 ** (odd_ref + cut)
    good = good and 0 <= const <= 2**cut * 3**odd_ref
    good = good and 2**odd * (value + 1) <= 3**odd * (start + 1)
    z = Fraction(denom * value - const, slope)
    walk, passes = z, True
    for j in range(runs):
        if j == cut:
            passes = passes and walk == value
        for _ in range(4 * j + 5 + reference[j]):
            passes = passes and walk.numerator % 2 == 1
            walk = (3 * walk + 1) / 2
        passes = passes and walk.numerator % 2 == 0
        walk = walk / 2
    bank = Fraction(-243, 32) * (z + 1)
    height = max(abs(bank.numerator), bank.denominator)
    bound = 2 ** (start.bit_length() + cut + 10) * 3 ** (2 * cut * cut + 4 * cut)
    checker.check(
        f'the family: a start of {start.bit_length()} bits with 011 then 001 through {runs} runs pulls back'
        f' along the reference to a rational that follows the reference through {runs} runs',
        good and passes and z.denominator % 2 == 1,
    )
    checker.check('the family: the height of the pulled-back bank is at most 2^(b(x) + s + 10) 3^(2 s^2 + 4 s), s = 3',
                  height <= bound)


def local_phases(first: int, shift: int, count: int) -> tuple[list[int], list[int]]:
    """Return the bits and p_0, ..., p_count of the window that starts at run shift with the bit first."""
    bits = [(first + a) % 2 for a in range(count + 1)]
    p = [0]
    for a in range(1, count + 1):
        p.append(p[-1] + 4 * (shift + a) + 5 + bits[a])
    return bits, p


def window_r(bits: list[int], p: list[int], n: int) -> int:
    """Return R_n of the window."""
    prefix = [0]
    for a in range(1, n + 1):
        prefix.append(prefix[-1] + bits[a])
    return sum(r + p[r] + 12 * (n - r) * r + prefix[n] - prefix[n - r] - prefix[r] for r in range(1, n + 1))


def window_q(n: int, shift: int) -> int:
    """Return Q_n of the window."""
    total = 0
    for j in range(n):
        m = (2 * j) // 3
        total += 4 * shift * m + 4 * m * (n - 1 + j) - 6 * m * m + 3 * m
    return total


def check_window(checker: Checker, top: int) -> None:
    """Check the determinant of a window that starts at run s, and its bounds.

    The margin V_n - log2 ||P_n||_1 >= delta_2 n^3 + w s n^2 - 24 n^2 - 12 s n,
    with w = 8 - (14/3) log2 3, is the integer inequality
    2^(3V - 26 n^3 - 24 s n^2 + 72 n^2 + 36 s n) 3^(14 (n^3 + s n^2)) >= ||P_n||_1^3.
    """
    good, pinned = True, []
    for shift in (3, 6):
        for first in (0, 1):
            bits, p = local_phases(first, shift, 3 * top + 900)
            for n in range(1, top + 1):
                e_n = sum(p[3 * i] for i in range(n))
                q_n = window_q(n, shift)
                v_n = e_n + 3 * n * (n - 1) // 2 + window_r(bits, p, n)
                scaled = [c * Fraction(2**e_n, 3**q_n) for c in grid_polynomial(p, n, 2)]
                if any(c.denominator != 1 for c in scaled):
                    good = False
                    continue
                form = [int(c) for c in scaled]
                size = v_n + 400
                good = good and valuation_at(form, source(p, size), size) == v_n
                good = good and dominates(
                    3 * v_n - 26 * n**3 - 24 * shift * n * n + 72 * n * n + 36 * shift * n,
                    14 * (n**3 + shift * n * n), sum(abs(c) for c in form), 3)
                if (shift, first) == (6, 0):
                    pinned.append(v_n)
    checker.check(f'a window at run s = 3, 6, both phases, n <= {top}: the valuation, the integrality with Q_n'
                  ' and the margin with the intercept', good)
    checker.check(f'at s = 6 and the phase starting with 0 the values of V_n are {pinned}',
                  pinned == [35, 235, 655, 1342][:top])
    bounds = True
    for shift in range(0, 201, 7):
        for first in (0, 1):
            bits, p = local_phases(first, shift, 700)
            previous = 0
            for n in range(1, 201):
                r_n = window_r(bits, p, n)
                e_n = sum(p[3 * i] for i in range(n))
                q_n = window_q(n, shift)
                u = 3 * (n - 1)
                bounds = (bounds
                          and 3 * r_n >= 8 * n**3 + 6 * shift * n * n
                          and e_n <= 6 * n**3 + 6 * shift * n * n + 3 * n * n
                          and 3 * q_n >= 4 * n**3 + 4 * shift * n * n - 27 * n * n - 18 * shift * n
                          and u + p[u] + r_n - previous <= 26 * n * n + 16 * shift * n + 4 * n)
                previous = r_n
    checker.check('windows at s <= 196, n <= 200: the bounds for R_n, E_n, Q_n and the threshold', bounds)
    sizes = True
    for shift in range(128, 20000, 61):
        k, n = -(-29 * shift // 10), 7 * shift // 9
        sizes = sizes and 2 * k * k + 4 * shift * k - 26 * n * n - 16 * shift * n > 4 * n
    checker.check('128 <= s < 20000: 2 K^2 + 4 s K - 26 n^2 - 16 s n > 4 n at K = ceil(29 s/10), n = floor(7 s/9)',
                  sizes)
    checker.check('3^17 < 2^27; 166 s^2/4131 - 49 s - 7 >= s^2/50 at s = 4096; 16640^2 < 2^29; 50 * 17^2 = 14450',
                  3**17 < 2**27 and 50 * (166 * 4096**2 - 4131 * (49 * 4096 + 7)) >= 4131 * 4096**2
                  and 16640**2 < 2**29 and 50 * 17 * 17 == 14450)


def switch_bits(directive: list[int], count: int) -> list[int]:
    """Return b_0, ..., b_(count-1) for the choices e_3, e_4, ..."""
    starts = [4**m + directive[m - 3] * 4 ** (m - 3) for m in range(3, 3 + len(directive))]
    bits = []
    for i in range(count):
        phase = sum(1 for start in starts if start <= i)
        bits.append(i % 2 if phase == 0 else (i % 2) ^ ((2 + phase) % 2))
    return bits


def check_switches(checker: Checker) -> None:
    """Check the shape of the class on four choices: the equal neighbours and the count of factors."""
    good_doubles, good_count, good_ratio = True, True, True
    for directive in ([0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 0, 1], [1, 0, 0, 1]):
        starts = [4**m + directive[m - 3] * 4 ** (m - 3) for m in range(3, 7)]
        bits = switch_bits(directive, starts[-1] + 50)
        doubles = [i for i in range(1, len(bits)) if bits[i] == bits[i - 1]]
        good_doubles = good_doubles and doubles == starts
        good_ratio = good_ratio and all(256 * a <= 65 * b and 16 * b <= 65 * a for a, b in zip(starts, starts[1:]))
        for length in (4, 9, 20, 45):
            factors = {tuple(bits[i:i + length]) for i in range(len(bits) - length)}
            good_count = good_count and len(factors) <= 7 * length + 67
    checker.check('four choices of the e_m: the only equal neighbours are at the s_m,'
                  ' and 256/65 <= s_(m+1)/s_m <= 65/16', good_doubles and good_ratio)
    checker.check('four choices of the e_m: at most 7 L + 67 factors of length L = 4, 9, 20, 45'
                  ' in the first s_6 + 50 bits', good_count)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    top = 3 if args.quick else 5
    check_identity(checker)
    check_series(checker)
    check_determinant(checker, top)
    check_bounds(checker)
    check_constants(checker)
    check_prefix(checker)
    check_period_four(checker, top)
    check_family(checker)
    check_window(checker, min(top, 4))
    check_switches(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
