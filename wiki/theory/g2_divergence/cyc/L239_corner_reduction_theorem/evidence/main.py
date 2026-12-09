#!/usr/bin/env python3
"""Evidence for L239 (corner reduction theorem).

What this checks
----------------
1. Machin-like enclosures, independent series path: ln 2 =
   4 atanh(1/7) + 2 atanh(1/17) and ln 3 = 2 atanh(1/7) +
   4 atanh(1/5), the underlying rational identities
   (4/3)^2 (9/8) = 2 and (4/3)(3/2)^2 = 3 verified exactly; the
   derived delta = log2 3 enclosure cross-checked against
   tools.log2_enclosure(3, .).
2. The cell constants: Lambda = p' ln 2 - q' ln 3 > 0 (the sign
   anchor, equivalently p' > q' delta by interval comparison),
   Lambda inside the display bracket [8.900755224e-23,
   8.900755225e-23], and the power-of-two bracket
   2^-73.2505 <= Lambda < 2^-73.2504 certified by exact integer
   powering of a decimal-scaled bracket (exponent 10^4).
3. x_c = 92/Lambda: floor(x_c) = 1033620155580557955671778 (both
   interval endpoints agree), and 2^79.773 <= x_c < 2^79.774 by
   exact powering.
4. Slack and threshold arithmetic: 6.523 < log2 92 < 6.524 by exact
   powering (92^1000 vs 2^6523, 2^6524); 92 < 2^7 and 2^7 = 128 > 91
   (the |j| <= 91 vs t >= 7 forcing).
5. Remark 2 fence: 107 < 2^80 Lambda < 108, display bracket
   [107.60, 107.61] -- the form-(c) bit-80 fence holds exactly for
   m <= 107.
6. The CF layer at the cell, fresh: certified partial quotients of
   delta from the enclosure (a quotient is emitted only while both
   endpoints agree), head [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...],
   q_43 = q', p_43 = p', q_42 and q_44 match the pinned values,
   a_44 = 37, a_45 = 4, gcd(p', q') = 1, the consecutive-convergent
   identity p_43 q_42 - p_42 q_43 = +-1, and side alternation at the
   odd index 43 (consistent with the sign anchor).
7. Word-engine battery, exhaustive over all 510 words of length
   1..8 (exact Fractions throughout): c(V) against the Lemma W2
   recursion, x_+(V) = c/Delta walks its own word and closes exactly
   (Lemma W3), integers n == x_+ (mod 2^A) follow V and satisfy the
   affine composition C^A(n) = (3^k n + c)/2^A (Lemma W2 +
   Corollary W6), the halo law v2(Delta n - c) = ell(W(n), V^inf) on
   integer samples (Lemma W4), and the near-return mechanics
   C^A(n) = n - j with j = (Delta n - c)/2^A, j = 0 iff n = x_+
   (Part II at toy cells).
8. Twin gate (the three realized 3n-1 cycles, walked exactly under
   the mirrored shortcut): words, (A, K, m) = (1, 1, 1)/(3, 2, 1)/
   (11, 7, 2), Delta = -1/-1/-139, c(V) = 1/5/2363, the branch fixed
   point x_d = -c/Delta FOUND equal to the cycle minimum, exact
   closure Delta x_d + c = 0 (j = 0, agreement infinite), the
   mirrored ledger product identity prod_i 1/G_i = 3^K/2^A with
   G_i = 1 - (1 - (2/3)^{k_i})/n_i exact per climb, and the mirrored
   Cor-5 window |Lambda'| < m/x_min with certified margin brackets
   2.47x / 1.70x / 1.79x.

Exact integer/Fraction arithmetic in every decided comparison; floats
never enter any decision. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s both modes (--quick: enclosure width ~1e-80, word
battery to length 7; full: width ~1e-150, >= 100 certified partial
quotients, word battery to length 8).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd
from typing import Any

from tools import Checker, evidence_parser, log2_enclosure

QP = 205632218873398596256  # q' = q_43
PP = 325919355854421968365  # p' = p_43
Q42 = 127940101513462006853
Q44 = 7736332199829210068325
XC_FLOOR = 1033620155580557955671778
DELTA_HEAD = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]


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
    # widths: 7^-(2T+1), 17^-(2T+1), 5^-(2T+1)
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


# ------------------------------------------- certified CF expansion


def certified_cf(lo: Any, hi: Any) -> Any:
    """Partial quotients certified by the enclosure: emit while both endpoints share the same integer part."""
    quotients = []
    while True:
        fl, fh = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fh:
            return quotients
        quotients.append(fl)
        lo, hi = 1 / (hi - fh), 1 / (lo - fl)


def convergents(quotients: Any) -> Any:
    """(p_n, q_n) lists from the quotient list."""
    ps, qs = [], []
    p_prev, q_prev, p_cur, q_cur = 1, 0, quotients[0], 1
    ps.append(p_cur)
    qs.append(q_cur)
    for a in quotients[1:]:
        p_prev, p_cur = p_cur, a * p_cur + p_prev
        q_prev, q_cur = q_cur, a * q_cur + q_prev
        ps.append(p_cur)
        qs.append(q_cur)
    return ps, qs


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


def v2(n: Any) -> Any:
    """2-adic valuation of a nonzero integer."""
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    return count


def check_word_engine(checker: Checker, max_len: Any) -> None:
    """Leg 7: exhaustive word-engine battery over all words of length 1..max_len."""
    fixed_ok = comp_ok = halo_ok = drift_ok = True
    words = 0
    for length in range(1, max_len + 1):
        for bits in range(2**length):
            word = [(bits >> i) & 1 for i in range(length)]
            words += 1
            c_val, ones = word_constant(word)
            delta_v = 2**length - 3**ones
            x_plus = Fraction(c_val, delta_v)
            # Lemma W3: x_+ follows its own word and closes exactly
            x = x_plus
            for letter in word:
                x, bit = shortcut_step(x)
                fixed_ok &= bit == letter
            fixed_ok &= x == x_plus
            # Lemma W2 + Corollary W6 + Part II mechanics on integers
            # n == x_+ (mod 2^A): residue r, then r + t 2^A
            residue = (c_val * pow(delta_v, -1, 2**length)) % 2**length
            for t in (0, 1, 5):
                n = residue + t * 2**length
                orbit = Fraction(n)
                for letter in word:
                    orbit, bit = shortcut_step(orbit)
                    comp_ok &= bit == letter
                comp_ok &= orbit == Fraction(3**ones * n + c_val, 2**length)
                # near-return: C^A(n) = n - j, j = (Delta n - c)/2^A
                j_num = delta_v * n - c_val
                drift_ok &= orbit == n - Fraction(j_num, 2**length)
                drift_ok &= (j_num == 0) == (Fraction(n) == x_plus)
            # Lemma W4 (halo law) on integer samples
            for n in (residue, residue + 2**length, 1, 2, 3, 7, 19):
                lhs = delta_v * n - c_val
                if lhs == 0:
                    halo_ok &= Fraction(n) == x_plus
                    continue
                depth = v2(lhs)
                target = word_of(x_plus, depth + 1)
                actual = word_of(Fraction(n), depth + 1)
                halo_ok &= actual[:depth] == target[:depth]
                halo_ok &= actual[depth] != target[depth]
    checker.check(
        f'word battery ({words} words, length <= {max_len}): x_+(V) '
        'follows V and closes exactly (Lemma W3)',
        fixed_ok,
    )
    checker.check(
        'word battery: integers in the residue class follow V with the '
        'affine composition (Lemma W2 + Corollary W6)',
        comp_ok,
    )
    checker.check(
        'word battery: halo law v2(Delta n - c) = ell(W(n), V^inf) on '
        'integer samples (Lemma W4)',
        halo_ok,
    )
    checker.check(
        'word battery: near-return mechanics C^A(n) = n - j, '
        'j = (Delta n - c)/2^A, j = 0 iff n = x_+ (Part II)',
        drift_ok,
    )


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


def cyclic_one_runs(word: Any) -> Any:
    """Maximal one-runs of a cyclic word: [(start, length)]."""
    length = len(word)
    if all(word):
        return [(0, length)]
    runs, i = [], 0
    # rotate so position 0 starts after a zero
    shift = next(k for k in range(length) if word[k] == 0)
    rotated = word[shift:] + word[:shift]
    while i < length:
        if rotated[i]:
            j = i
            while j < length and rotated[j]:
                j += 1
            runs.append(((i + shift) % length, j - i))
            i = j
        else:
            i += 1
    return runs


def check_twin_gate(checker: Checker, ln2: Any, ln3: Any) -> None:
    """Leg 8: the twin gate walked exactly."""
    expected = {
        1: (1, 1, 1, -1, 1, (Fraction(24, 10), Fraction(25, 10))),
        5: (3, 2, 1, -1, 5, (Fraction(169, 100), Fraction(171, 100))),
        17: (11, 7, 2, -139, 2363, (Fraction(178, 100), Fraction(180, 100))),
    }
    for seed, (big_a, big_k, m_runs, delta_v, c_val, margin_iv) in expected.items():
        word, values = twin_word(seed)
        got_c, got_k = word_constant(word)
        runs = cyclic_one_runs(word)
        checker.check(
            f'twin {seed}-cycle: (A, K, m) = ({big_a}, {big_k}, {m_runs}), '
            f'Delta = {delta_v}, c(V) = {c_val}',
            (len(word), got_k, len(runs)) == (big_a, big_k, m_runs)
            and 2 ** len(word) - 3**got_k == delta_v
            and got_c == c_val,
        )
        checker.check(
            f'twin {seed}-cycle: x_d = -c/Delta = {seed} FOUND, exact '
            f'closure Delta x_d + c = 0 (j = 0, agreement infinite)',
            Fraction(-c_val, delta_v) == seed
            and delta_v * seed + c_val == 0
            and min(values) == seed,
        )
        # mirrored ledger: prod 1/G_i = 3^K/2^A with
        # G_i = 1 - (1 - (2/3)^k_i)/n_i at the climb minima
        ledger = Fraction(1)
        for start, k_i in runs:
            n_i = values[start]
            g_i = 1 - (1 - Fraction(2, 3) ** k_i) / n_i
            ledger /= g_i
        checker.check(
            f'twin {seed}-cycle: mirrored ledger product = 3^K/2^A exactly',
            ledger == Fraction(3**big_k, 2**big_a),
        )
        # mirrored Cor-5 window: |Lambda'| < m/x_min, with margin bracket
        lam_mirror = iv_abs(
            (big_a * ln2[0] - big_k * ln3[1], big_a * ln2[1] - big_k * ln3[0])
        )
        ceiling = Fraction(m_runs, seed)
        checker.check(
            f'twin {seed}-cycle: inside the mirrored window '
            f"|Lambda'| < {m_runs}/{seed}",
            iv_lt(lam_mirror, ceiling),
        )
        margin = iv_div((ceiling, ceiling), lam_mirror)
        checker.check(
            f'twin {seed}-cycle: window margin inside '
            f'[{float(margin_iv[0])}, {float(margin_iv[1])}]',
            margin_iv[0] < margin[0] and margin[1] < margin_iv[1],
        )


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L239: Machin-like enclosures, the Lambda bracket and '
        'sign anchor, floor(x_c), the slack and fence brackets, the CF '
        'layer at the cell, the exhaustive word-engine battery, and the '
        'twin gate.'
    ).parse_args()
    quick = arguments.quick
    digits = 80 if quick else 150
    word_len = 7 if quick else 8

    checker = Checker()

    # --- leg 1: Machin-like enclosures and the identity checks
    checker.check(
        'Machin identities exact: (4/3)^2 (9/8) = 2 and (4/3)(3/2)^2 = 3',
        Fraction(4, 3) ** 2 * Fraction(9, 8) == 2
        and Fraction(4, 3) * Fraction(3, 2) ** 2 == 3,
    )
    ln2, ln3, delta = log_enclosures(digits)
    t_lo, t_hi = log2_enclosure(3, digits * 3)
    checker.check(
        'delta enclosure overlaps tools.log2_enclosure(3) (independent path)',
        not (delta[1] < t_lo or t_hi < delta[0]),
    )

    # --- leg 2: Lambda sign anchor and brackets
    lam = (PP * ln2[0] - QP * ln3[1], PP * ln2[1] - QP * ln3[0])
    checker.check(
        "sign anchor: Lambda = p' ln2 - q' ln3 > 0 (equivalently "
        "p' > q' delta: Delta = 2^p' - 3^q' > 0 at the cell)",
        lam[0] > 0 and iv_lt(delta, Fraction(PP, QP)),
    )
    checker.check(
        'Lambda inside the display bracket [8.900755224e-23, 8.900755225e-23]',
        Fraction(8900755224, 10**32) < lam[0] and lam[1] < Fraction(8900755225, 10**32),
    )
    log2_bracket(
        checker,
        '2^-73.2505 <= Lambda < 2^-73.2504 by exact powering',
        lam,
        -732505,
        -732504,
        10**4,
        33,
    )

    # --- leg 3: x_c = 92/Lambda
    x_c = iv_div((Fraction(92), Fraction(92)), lam)
    checker.check(
        f'floor(x_c) = {XC_FLOOR} (both endpoints agree)',
        x_c[0].numerator // x_c[0].denominator == XC_FLOOR
        and x_c[1].numerator // x_c[1].denominator == XC_FLOOR,
    )
    log2_bracket(
        checker,
        '2^79.773 <= x_c < 2^79.774 by exact powering',
        x_c,
        79773,
        79774,
        10**3,
        8,
    )

    # --- leg 4: slack and threshold arithmetic
    checker.check(
        '6.523 < log2 92 < 6.524 by exact powering (92^1000 vs 2^6523, 2^6524)',
        2**6523 < 92**1000 < 2**6524,
    )
    checker.check(
        '92 < 2^7 and 2^7 = 128 > 91 (t >= 7 forces j = 0)', 92 < 2**7 and 2**7 > 91
    )

    # --- leg 5: Remark 2 fence
    fence = (2**80 * lam[0], 2**80 * lam[1])
    checker.check(
        'Remark 2 fence: 107 < 2^80 Lambda < 108, display [107.60, 107.61]',
        fence[0] > 107
        and fence[1] < 108
        and Fraction(10760, 100) < fence[0]
        and fence[1] < Fraction(10761, 100),
    )

    # --- leg 6: the CF layer at the cell
    quotients = certified_cf(*delta)
    ps, qs = convergents(quotients)
    checker.check(
        f'certified quotient count {len(quotients)} sufficient',
        len(quotients) >= (47 if quick else 100),
    )
    checker.check(
        f'CF head is {DELTA_HEAD}', quotients[: len(DELTA_HEAD)] == DELTA_HEAD
    )
    checker.check("cell anchors: q_43 = q', p_43 = p'", qs[43] == QP and ps[43] == PP)
    checker.check(
        'neighbors: q_42 and q_44 match the pinned values',
        qs[42] == Q42 and qs[44] == Q44,
    )
    checker.check(
        'a_44 = 37 and a_45 = 4 (semiconvergent adjudication)',
        quotients[44] == 37 and quotients[45] == 4,
    )
    checker.check(
        "gcd(p', q') = 1 via the consecutive-convergent identity "
        'p_43 q_42 - p_42 q_43 = +-1',
        gcd(PP, QP) == 1 and abs(ps[43] * qs[42] - ps[42] * qs[43]) == 1,
    )
    residue_43 = (QP * delta[0] - PP, QP * delta[1] - PP)
    checker.check(
        "side alternation at 43 (odd index, upper side): p' - q' delta > 0",
        residue_43[1] < 0,
    )  # q' delta - p' < 0

    # --- leg 7: word-engine battery
    check_word_engine(checker, word_len)

    # --- leg 8: twin gate
    check_twin_gate(checker, ln2, ln3)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
