#!/usr/bin/env python3
"""Evidence for L240 (one-bit window form).

What this checks
----------------
1. Machin-like enclosures, independent series path: ln 2 =
   4 atanh(1/7) + 2 atanh(1/17) and ln 3 = 2 atanh(1/7) +
   4 atanh(1/5), the underlying rational identities
   (4/3)^2 (9/8) = 2 and (4/3)(3/2)^2 = 3 verified exactly; the
   derived delta = log2 3 enclosure cross-checked against
   tools.log2_enclosure(3, .).
2. Lambda = p' ln 2 - q' ln 3: the sign anchor, the display bracket
   [8.900755224e-23, 8.900755225e-23], and the certified
   significant-digit agreement of the enclosure endpoints (>= 164
   digits in full mode -- the "164 certified digits" of the claim;
   >= 40 in --quick).
3. THE PRODUCT: Lambda * X* with the exact price integer X* =
   17233559145553948757361 -- certified inside (1, 2), inside the
   record bracket [1.533916, 1.533917], >= 164 agreed digits in full
   mode, and the log2 bracket 0.6172 <= log2(Lambda * X*) < 0.6173 by
   exact integer powering: ceil = 1, ONE bit of analytic slack.
4. The window's lower end X_0* = 1/(3 Lambda) - 1: certified integer
   part 3745000563697673752432 (both endpoints agree), X_0* > X_0 =
   2^71 - 1 with margin factor > 1.586, and the errata comparison --
   the certified value lies strictly BELOW the printed 3.745001e21
   (the print rounds a lower bound up) and strictly above the safe
   display 3.745000563e21.
5. The width form: the exact identity Lambda (X* - X_0*) =
   Lambda (X* + 1) - 1/3 (verified as exact Fraction algebra at both
   enclosure endpoints), and the width enclosure
   Lambda (X* - X_0*) in (1.200583, 1.200584) subset (1, 2).
6. Trichotomy arithmetic: width < 2 gives |j| <= 1 for integer j;
   width > 1 blocks the size-only improvement to j = 0; the coarse
   product bound Lambda * X* < 2 is already decisive; parity at
   t = 1 (2 | j and |j| <= 1) forces j = 0; and the transport
   fences X* < 2^74 with p' > 74.
7. Toy near-return battery (exact Fractions, plus-sign cells
   Delta(V) > 0, all words of length <= 8 full / <= 6 quick): for
   integers n == x_+(V) (mod 2^A), the drift j = (Delta n - c)/2^A is
   an integer with C^A(n) = n - j walked exactly, j = 0 iff
   n = x_+(V), odd j forces word agreement EXACTLY A (letter A
   differs), even nonzero j forces agreement >= A + 1 -- the
   v2(Delta n - c) = A + v2(j) mechanism behind part (3).
8. Twin gate re-verification (find-never-exclude): the three realized
   3n-1 cycles walked exactly under the mirrored shortcut -- exact
   closure Delta x_d + c = 0 (j = 0), minimum found, and membership
   inside the mirrored Cor-5 window |Lambda'| < m/x_min.

Exact integer/Fraction arithmetic in every decided comparison; floats
never enter any decision. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s both modes (quick: enclosure width ~1e-80, toy
battery to length 6; full: width ~1e-230 for the 164-digit
agreements, battery to length 8).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser, log2_enclosure

QP = 205632218873398596256  # q' = q_43
PP = 325919355854421968365  # p' = p_43
X0 = 2**71 - 1  # verified floor (C2)
XSTAR = 17233559145553948757361  # price integer ceil(1/(Lambda - wsum))
X0STAR_INT = 3745000563697673752432  # certified integer part of 1/(3 Lambda) - 1


# ------------------------------------------------- interval primitives


class Undecided(Exception):
    """An interval comparison that cannot be decided at this width."""


def iv_lt(a: Any, b: Any) -> Any:
    """Decide a < b for intervals/exact values (exact = (x, x))."""
    alo, ahi = a if isinstance(a, tuple) else (a, a)
    blo, bhi = b if isinstance(b, tuple) else (b, b)
    if ahi < blo:
        return True
    if alo > bhi:
        return False
    raise Undecided(f'iv_lt undecided: {float(ahi)} vs {float(blo)}')


def iv_div(a: Any, b: Any) -> Any:
    """Quotient of positive intervals."""
    return (a[0] / b[1], a[1] / b[0])


def iv_abs(a: Any) -> Any:
    """Absolute value of an interval with decided sign."""
    if a[0] > 0:
        return a
    if a[1] < 0:
        return (-a[1], -a[0])
    raise Undecided('iv_abs: interval contains 0')


def agreed_digits(interval: Any, scale: Any) -> Any:
    """Number of leading decimal digits on which floor(lo * 10^scale) and floor(hi * 10^scale) agree (0 if the digit counts differ)."""
    lo_digits = str((interval[0].numerator * 10**scale) // interval[0].denominator)
    hi_digits = str((interval[1].numerator * 10**scale) // interval[1].denominator)
    if len(lo_digits) != len(hi_digits):
        return 0
    count = 0
    for a, b in zip(lo_digits, hi_digits):
        if a != b:
            break
        count += 1
    return count


# ------------------------------------------ certified log enclosures


def atanh_enclosure(inv: Any, terms: Any) -> Any:
    """Certified (lo, hi) for atanh(1/inv), inv >= 2: exact partial sum of sum z^(2k+1)/(2k+1) plus the geometric tail bound z^(2T+1) / ((2T+1)(1 - z^2))."""
    z = Fraction(1, inv)
    z2 = z * z
    total, zpow = Fraction(0), z
    for k in range(terms):
        total += zpow / (2 * k + 1)
        zpow *= z2
    tail = zpow / ((2 * terms + 1) * (1 - z2))
    return (total, total + tail)


def log_enclosures(digits: Any) -> Any:
    """(ln2, ln3, delta) certified to ~1e-digits via the Machin-like decomposition ln 2 = 4 atanh(1/7) + 2 atanh(1/17), ln 3 = 2 atanh(1/7) + 4 atanh(1/5) -- a series path independent of the 2 atanh(1/3) / 2 atanh(1/2) route."""
    a7 = atanh_enclosure(7, digits * 6 // 10 + 2)
    a17 = atanh_enclosure(17, digits * 5 // 12 + 2)
    a5 = atanh_enclosure(5, digits * 8 // 10 + 2)
    ln2 = (4 * a7[0] + 2 * a17[0], 4 * a7[1] + 2 * a17[1])
    ln3 = (2 * a7[0] + 4 * a5[0], 2 * a7[1] + 4 * a5[1])
    return ln2, ln3, iv_div(ln3, ln2)


def log2_bracket(
    checker: Checker,
    label: Any,
    x_iv: Any,
    lo_num: Any,
    hi_num: Any,
    den: Any,
    scale: Any,
) -> None:
    """Certify lo_num/den <= log2(x) < hi_num/den by exact integer powering of the decimal-scaled bracket A/10^scale <= x <= B/10^scale (A, B integers from the interval endpoints)."""
    s_pow = 10**scale
    a_int = (x_iv[0] * s_pow).numerator // (x_iv[0] * s_pow).denominator
    b_frac = x_iv[1] * s_pow
    b_int = -((-b_frac).numerator // b_frac.denominator)
    if not (0 < a_int <= b_int):
        raise AssertionError('check failed: 0 < a_int <= b_int')

    def side(bound_num: Any, base_int: Any, is_lower: Any) -> Any:
        lhs, rhs = base_int**den, s_pow**den
        if bound_num >= 0:
            rhs *= 2**bound_num
        else:
            lhs *= 2 ** (-bound_num)
        return lhs >= rhs if is_lower else lhs < rhs

    checker.check(label, side(lo_num, a_int, True) and side(hi_num, b_int, False))


# ------------------------------------------------- the word engine


def word_constant(word: Any) -> Any:
    """c(V) = sum v_i 3^(ones after i) 2^i, plus the ones count."""
    ones = sum(word)
    total, later = 0, ones
    for i, letter in enumerate(word):
        if letter:
            later -= 1
            total += 3**later * 2**i
    return total, ones


def shortcut_step(x: Any) -> Any:
    """One step of the shortcut map on Q with odd denominator; the parity of num/den (den odd) is the parity of the numerator."""
    if x.numerator % 2 == 0:
        return x / 2, 0
    return (3 * x + 1) / 2, 1


def word_of(x: Any, length: Any) -> Any:
    """First letters of W(x) for x in Q with odd denominator."""
    letters = []
    for _ in range(length):
        x, bit = shortcut_step(x)
        letters.append(bit)
    return letters


def check_trichotomy_battery(checker: Checker, max_len: Any) -> None:
    """Leg 7: the near-return trichotomy mechanism on toy plus-sign cells -- v2(Delta n - c) = A + v2(j), so odd j pins agreement EXACTLY at A and even nonzero j pushes it past A."""
    walk_ok = zero_ok = odd_ok = even_ok = True
    cells = 0
    for length in range(1, max_len + 1):
        for bits in range(2**length):
            word = [(bits >> i) & 1 for i in range(length)]
            c_val, ones = word_constant(word)
            delta_v = 2**length - 3**ones
            if delta_v <= 0:
                continue
            cells += 1
            x_plus = Fraction(c_val, delta_v)
            residue = (c_val * pow(delta_v, -1, 2**length)) % 2**length
            target = word_of(x_plus, length + 1)
            for t in (0, 1, 2, 3):
                n = residue + t * 2**length
                j_num = delta_v * n - c_val
                if not (j_num % 2**length == 0):
                    raise AssertionError('check failed: j_num % 2 ** length == 0')
                j = j_num // 2**length
                # C^A(n) = n - j, walked exactly
                orbit = Fraction(n)
                for _ in range(length):
                    orbit, _ = shortcut_step(orbit)
                walk_ok &= orbit == n - j
                # j = 0 iff n = x_+(V)
                zero_ok &= (j == 0) == (Fraction(n) == x_plus)
                if j == 0:
                    continue
                actual = word_of(Fraction(n), length + 1)
                if j % 2:
                    # odd drift: agreement exactly A
                    odd_ok &= (
                        actual[:length] == target[:length]
                        and actual[length] != target[length]
                    )
                else:
                    # even nonzero drift: agreement >= A + 1
                    even_ok &= actual == target
    checker.check(
        f'toy battery ({cells} plus-sign cells, length <= {max_len}): '
        'C^A(n) = n - j walked exactly with j = (Delta n - c)/2^A',
        walk_ok,
    )
    checker.check('toy battery: j = 0 iff n = x_+(V) (exact cycle element)', zero_ok)
    checker.check(
        'toy battery: odd j forces agreement EXACTLY A (letter A differs)', odd_ok
    )
    checker.check('toy battery: even nonzero j forces agreement >= A + 1', even_ok)


# ------------------------------------------------------- twin walk


def twin_word(seed: Any) -> Any:
    """Walk the mirrored shortcut (odd -> (3n-1)/2, even -> n/2) from an odd seed to exact closure; returns (word, orbit values)."""
    word, values, n = [], [], seed
    while True:
        values.append(n)
        if n % 2:
            word.append(1)
            n = (3 * n - 1) // 2
        else:
            word.append(0)
            n //= 2
        if n == seed:
            return word, values


def check_twin_gate(checker: Checker, ln2: Any, ln3: Any) -> None:
    """Leg 8: the twin gate re-verified -- exact closure and mirrored window membership for the three realized 3n-1 cycles."""
    expected = {1: (1, 1, 1), 5: (3, 2, 1), 17: (11, 7, 2)}
    for seed, (big_a, big_k, m_runs) in expected.items():
        word, values = twin_word(seed)
        c_val, got_k = word_constant(word)
        delta_v = 2 ** len(word) - 3**got_k
        checker.check(
            f'twin {seed}-cycle: exact closure Delta x_d + c = 0 at '
            f'(A, K) = ({big_a}, {big_k}) -- j = 0, FOUND',
            (len(word), got_k) == (big_a, big_k)
            and delta_v * seed + c_val == 0
            and min(values) == seed,
        )
        lam_mirror = iv_abs(
            (big_a * ln2[0] - big_k * ln3[1], big_a * ln2[1] - big_k * ln3[0])
        )
        checker.check(
            f'twin {seed}-cycle: inside the mirrored window '
            f"|Lambda'| < {m_runs}/{seed}",
            iv_lt(lam_mirror, Fraction(m_runs, seed)),
        )


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L240: the Machin-like enclosures, the certified product '
        'Lambda * X* in (1, 2) with its log2 bracket, the X_0* integer '
        'part and errata comparison, the width enclosure, the trichotomy '
        'arithmetic, a toy near-return battery, and the twin gate.'
    ).parse_args()
    quick = arguments.quick
    digits = 80 if quick else 230
    battery_len = 6 if quick else 8
    agree_floor = 40 if quick else 164

    checker = Checker()

    # --- leg 1: Machin-like enclosures and the identity checks
    checker.check(
        'Machin identities exact: (4/3)^2 (9/8) = 2 and (4/3)(3/2)^2 = 3',
        Fraction(4, 3) ** 2 * Fraction(9, 8) == 2
        and Fraction(4, 3) * Fraction(3, 2) ** 2 == 3,
    )
    ln2, ln3, delta = log_enclosures(digits)
    t_lo, t_hi = log2_enclosure(3, min(digits * 3, 300))
    checker.check(
        'delta enclosure overlaps tools.log2_enclosure(3) (independent path)',
        not (delta[1] < t_lo or t_hi < delta[0]),
    )

    # --- leg 2: Lambda sign anchor, display bracket, certified digits
    lam = (PP * ln2[0] - QP * ln3[1], PP * ln2[1] - QP * ln3[0])
    checker.check(
        "sign anchor: Lambda = p' ln2 - q' ln3 > 0 (C1 entailed, "
        "Delta = 2^p' - 3^q' > 0 at the cell)",
        lam[0] > 0 and iv_lt(delta, Fraction(PP, QP)),
    )
    checker.check(
        'Lambda inside the display bracket [8.900755224e-23, 8.900755225e-23]',
        Fraction(8900755224, 10**32) < lam[0] and lam[1] < Fraction(8900755225, 10**32),
    )
    lam_agree = agreed_digits(lam, 222)
    checker.check(
        f'Lambda enclosure: {lam_agree} agreed significant digits '
        f">= {agree_floor} ('164 certified digits' in full mode)",
        lam_agree >= agree_floor,
    )

    # --- leg 3: the product Lambda * X*
    prod = (lam[0] * XSTAR, lam[1] * XSTAR)
    checker.check(
        f'THE PRODUCT: 1 < Lambda * X* < 2 with X* = {XSTAR} '
        '(one bit of analytic slack)',
        prod[0] > 1 and prod[1] < 2,
    )
    checker.check(
        'product inside the record bracket [1.533916, 1.533917]',
        Fraction(1533916, 10**6) <= prod[0] and prod[1] <= Fraction(1533917, 10**6),
    )
    prod_agree = agreed_digits(prod, 200)
    checker.check(
        f'product enclosure: {prod_agree} agreed significant digits >= {agree_floor}',
        prod_agree >= agree_floor,
    )
    log2_bracket(
        checker,
        '0.6172 <= log2(Lambda * X*) < 0.6173 by exact powering (ceil = 1)',
        prod,
        6172,
        6173,
        10**4,
        20,
    )

    # --- leg 4: the window's lower end X_0* = 1/(3 Lambda) - 1
    x0s = (1 / (3 * lam[1]) - 1, 1 / (3 * lam[0]) - 1)
    checker.check(
        f'X_0* integer part = {X0STAR_INT} (both endpoints agree)',
        x0s[0].numerator // x0s[0].denominator == X0STAR_INT
        and x0s[1].numerator // x0s[1].denominator == X0STAR_INT,
    )
    checker.check(
        'X_0* > X_0 = 2^71 - 1 with margin factor > 1.586',
        x0s[0] > Fraction(1586, 1000) * X0,
    )
    checker.check(
        'errata: certified X_0* < printed 3.745001e21 (the print rounds '
        'a lower bound UP) and > safe display 3.745000563e21',
        x0s[1] < 3745001 * 10**15 and x0s[0] > 3745000563 * 10**12,
    )

    # --- leg 5: the width form
    for endpoint in lam:
        x0s_of = Fraction(1, 3) / endpoint - 1
        if not (endpoint * (XSTAR - x0s_of) == endpoint * (XSTAR + 1) - Fraction(1, 3)):
            raise AssertionError(
                'check failed: endpoint * (XSTAR - x0s_of) == endpoint * (XSTAR + 1) - Fraction(1, 3)'
            )
    checker.check(
        'exact identity Lambda (X* - X_0*) = Lambda (X* + 1) - 1/3 '
        '(Fraction algebra at both endpoints)',
        True,
    )
    width = (
        lam[0] * (XSTAR + 1) - Fraction(1, 3),
        lam[1] * (XSTAR + 1) - Fraction(1, 3),
    )
    checker.check(
        'width enclosure: Lambda (X* - X_0*) in (1.200583, 1.200584) subset (1, 2)',
        Fraction(1200583, 10**6) < width[0] and width[1] < Fraction(1200584, 10**6),
    )

    # --- leg 6: trichotomy arithmetic and transport fences
    checker.check(
        'trichotomy: width < 2 gives |j| <= 1; width > 1 blocks the '
        'size-only improvement; coarse product < 2 already decisive',
        width[1] < 2 and width[0] > 1 and prod[1] < 2,
    )
    checker.check(
        'parity at t = 1: the only j with 2 | j and |j| <= 1 is j = 0',
        [j for j in (-1, 0, 1) if j % 2 == 0] == [0],
    )
    checker.check(
        "transport fences: X* < 2^74 and p' > 74 (so X* < 2^p' and X* < 2^{p'+1})",
        XSTAR < 2**74 and PP > 74,
    )

    # --- leg 7: toy near-return battery
    check_trichotomy_battery(checker, battery_len)

    # --- leg 8: twin gate
    check_twin_gate(checker, ln2, ln3)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
